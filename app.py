import streamlit as st
import pandas as pd
from db_connection import get_connection


# ---------- PAGE CONFIG ----------
st.set_page_config(page_title="Tennis Analytics Dashboard",
                   layout="wide")


# ---------- DATABASE QUERY FUNCTION ----------
def run_query(query):
    conn = get_connection()
    df = pd.read_sql(query, conn)
    conn.close()
    return df


# ---------- SIDEBAR ----------
st.sidebar.title("Navigation")
section = st.sidebar.radio(
    "Go to",
    ["Competitions", "Infrastructure", "Rankings", "Analytics"]
)


# ---------- HEADER ----------
st.title("🎾 Tennis Analytics Dashboard")


# ---------- SECTION ROUTING ----------
if section == "Competitions":
    st.subheader("Competitions Overview")

    # Fetch categories for filter dropdown
    category_query = "SELECT DISTINCT category_name FROM Categories ORDER BY category_name"
    categories = run_query(category_query)["category_name"].tolist()

    selected_category = st.selectbox("Select Category", ["All"] + categories)

    type_query = "SELECT DISTINCT type FROM Competitions WHERE type IS NOT NULL"
    types = run_query(type_query)["type"].dropna().tolist()

    selected_type = st.selectbox("Select Type", ["All"] + types)

    # Build dynamic query
    query = """
        SELECT co.competition_name, co.type, co.gender, ca.category_name
        FROM Competitions co
        JOIN Categories ca
            ON co.category_id = ca.category_id
    """

    conditions = []

    if selected_category != "All":
        conditions.append(f"ca.category_name = '{selected_category}'")

    if selected_type != "All":
        conditions.append(f"co.type = '{selected_type}'")

    if conditions:
        query += " WHERE " + " AND ".join(conditions)

    query += " ORDER BY co.competition_name"

    df = run_query(query)

    st.dataframe(df, use_container_width=True)

elif section == "Infrastructure":
    st.subheader("Infrastructure Overview")

    # -------- COUNTRY FILTER --------
    country_query = "SELECT DISTINCT country_name FROM Venues ORDER BY country_name"
    countries = run_query(country_query)["country_name"].tolist()

    selected_country = st.selectbox("Select Country", ["All"] + countries)

    venue_query = """
        SELECT v.venue_name, v.city_name, v.country_name, c.complex_name
        FROM Venues v
        JOIN Complexes c
            ON v.complex_id = c.complex_id
    """

    if selected_country != "All":
        venue_query += f" WHERE v.country_name = '{selected_country}'"

    venue_query += " ORDER BY v.venue_name"

    venue_df = run_query(venue_query)

    st.markdown("### Venues")
    st.dataframe(venue_df, use_container_width=True)

    # -------- VENUE COUNT PER COMPLEX --------
    st.markdown("### Number of Venues per Complex")

    complex_query = """
        SELECT c.complex_name,
               COUNT(v.venue_id) AS total_venues
        FROM Complexes c
        LEFT JOIN Venues v
            ON c.complex_id = v.complex_id
        GROUP BY c.complex_name
        ORDER BY total_venues DESC
        LIMIT 20
    """

    complex_df = run_query(complex_query)

    import plotly.express as px

    fig = px.bar(
        complex_df,
        x="complex_name",
        y="total_venues",
        title="Top Complexes by Number of Venues",
    )

    fig.update_layout(xaxis_tickangle=-45)

    st.plotly_chart(fig, use_container_width=True)

elif section == "Rankings":
    st.subheader("Rankings Dashboard")

    # -------- FILTERS --------
    ranking_query = "SELECT DISTINCT ranking_name FROM Competitor_Rankings"
    ranking_types = run_query(ranking_query)["ranking_name"].tolist()

    selected_ranking = st.selectbox("Select Ranking Type", ranking_types)

    country_query = "SELECT DISTINCT country FROM Competitors ORDER BY country"
    countries = run_query(country_query)["country"].tolist()

    selected_country = st.selectbox("Filter by Country (Optional)", ["All"] + countries)

    top_n = st.slider("Select Top N Players", min_value=5, max_value=50, value=10)

    # -------- BASE QUERY --------
    query = f"""
        SELECT c.name,
               c.country,
               cr.rank_position,
               cr.points,
               cr.movement
        FROM Competitors c
        JOIN Competitor_Rankings cr
            ON c.competitor_id = cr.competitor_id
        WHERE cr.ranking_name = '{selected_ranking}'
    """

    if selected_country != "All":
        query += f" AND c.country = '{selected_country}'"

    query += f" ORDER BY cr.rank_position ASC LIMIT {top_n}"

    df = run_query(query)

    st.markdown("### Leaderboard")
    st.dataframe(df, use_container_width=True)

    # -------- STABLE PLAYERS --------
    st.markdown("### Players With No Rank Movement")

    stable_query = f"""
        SELECT c.name,
               cr.rank_position,
               cr.points
        FROM Competitors c
        JOIN Competitor_Rankings cr
            ON c.competitor_id = cr.competitor_id
        WHERE cr.ranking_name = '{selected_ranking}'
          AND cr.movement = 0
        ORDER BY cr.rank_position ASC
    """

    stable_df = run_query(stable_query)

    st.dataframe(stable_df.head(20), use_container_width=True)

elif section == "Analytics":
    st.subheader("Advanced Analytics")

    # -------- HIGHEST POINTS CURRENT WEEK --------
    st.markdown("### Highest Points in Current Week")

    highest_query = """
        SELECT c.name,
               cr.points,
               cr.rank_position,
               cr.week
        FROM Competitors c
        JOIN Competitor_Rankings cr
            ON c.competitor_id = cr.competitor_id
        WHERE cr.week = (SELECT MAX(week) FROM Competitor_Rankings)
        AND cr.points = (
            SELECT MAX(points)
            FROM Competitor_Rankings
            WHERE week = (SELECT MAX(week) FROM Competitor_Rankings)
        )
    """

    highest_df = run_query(highest_query)
    st.dataframe(highest_df, use_container_width=True)

    # -------- COMPETITOR DISTRIBUTION BY COUNTRY --------
    st.markdown("### Competitor Distribution by Country")

    country_dist_query = """
        SELECT country,
               COUNT(*) AS total_competitors
        FROM Competitors
        GROUP BY country
        ORDER BY total_competitors DESC
        LIMIT 15
    """

    country_dist_df = run_query(country_dist_query)

    import plotly.express as px

    fig1 = px.bar(
        country_dist_df,
        x="country",
        y="total_competitors",
        title="Top 15 Countries by Number of Competitors"
    )

    fig1.update_layout(xaxis_tickangle=-45)
    st.plotly_chart(fig1, use_container_width=True)

    # -------- TOTAL POINTS BY COUNTRY --------
    st.markdown("### Total Ranking Points by Country")

    total_points_query = """
        SELECT c.country,
               SUM(cr.points) AS total_points
        FROM Competitors c
        JOIN Competitor_Rankings cr
            ON c.competitor_id = cr.competitor_id
        GROUP BY c.country
        ORDER BY total_points DESC
        LIMIT 15
    """

    total_points_df = run_query(total_points_query)

    fig2 = px.bar(
        total_points_df,
        x="country",
        y="total_points",
        title="Top 15 Countries by Total Ranking Points"
    )

    fig2.update_layout(xaxis_tickangle=-45)
    st.plotly_chart(fig2, use_container_width=True)