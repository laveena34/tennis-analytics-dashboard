import requests
import os
from dotenv import load_dotenv
from db_connection import get_connection

load_dotenv()

API_KEY = os.getenv("API_KEY")
BASE_URL = "https://api.sportradar.com/tennis/trial/v3/en"


def fetch_rankings():
    print("Fetching rankings from API...")
    url = f"{BASE_URL}/rankings.json"
    params = {"api_key": API_KEY}

    response = requests.get(url, params=params)
    response.raise_for_status()
    data = response.json()

    print("Ranking groups found:",
          len(data.get("rankings", [])))
    return data


def insert_data(data):
    conn = get_connection()
    cursor = conn.cursor()

    ranking_groups = data.get("rankings", [])

    for group in ranking_groups:
        ranking_name = group.get("name")
        year = group.get("year")
        week = group.get("week")
        gender = group.get("gender")

        competitor_rankings = group.get("competitor_rankings", [])

        for record in competitor_rankings:
            competitor = record.get("competitor")

            if not competitor:
                continue

            competitor_id = competitor.get("id")

            # -------- Insert Competitor --------
            cursor.execute("""
                INSERT IGNORE INTO Competitors
                (competitor_id, name, country, country_code, abbreviation)
                VALUES (%s, %s, %s, %s, %s)
            """, (
                competitor_id,
                competitor.get("name"),
                competitor.get("country"),
                competitor.get("country_code"),
                competitor.get("abbreviation")
            ))

            # -------- Insert Ranking --------
            cursor.execute("""
                INSERT INTO Competitor_Rankings
                (rank_position, movement, points, competitions_played,
                 year, week, ranking_name, gender, competitor_id)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                record.get("rank"),
                record.get("movement"),
                record.get("points"),
                record.get("competitions_played"),
                year,
                week,
                ranking_name,
                gender,
                competitor_id
            ))

    conn.commit()
    cursor.close()
    conn.close()

    print("Rankings inserted successfully.")


if __name__ == "__main__":
    print("Starting Rankings ETL...")
    data = fetch_rankings()
    insert_data(data)
    print("ETL finished.")