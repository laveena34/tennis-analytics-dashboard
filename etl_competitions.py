import requests
import os
from dotenv import load_dotenv
from db_connection import get_connection

load_dotenv()

API_KEY = os.getenv("API_KEY")
BASE_URL = "https://api.sportradar.com/tennis/trial/v3/en"


def fetch_competitions():
    print("Fetching competitions from API...")
    url = f"{BASE_URL}/competitions.json"
    params = {"api_key": API_KEY}

    response = requests.get(url, params=params)
    response.raise_for_status()
    data = response.json()

    print("Total competitions from API:",
          len(data.get("competitions", [])))
    return data


def insert_data(data):
    conn = get_connection()
    cursor = conn.cursor()

    competitions = data.get("competitions", [])

    print("Disabling foreign key checks...")
    cursor.execute("SET FOREIGN_KEY_CHECKS = 0")

    for comp in competitions:
        category = comp.get("category")
        if not category:
            continue

        competition_id = comp.get("id")
        competition_name = comp.get("name")
        type_value = comp.get("type")
        gender = comp.get("gender")
        parent_id = comp.get("parent_id")

        category_id = category.get("id")
        category_name = category.get("name")

        # Insert category
        cursor.execute("""
            INSERT IGNORE INTO Categories (category_id, category_name)
            VALUES (%s, %s)
        """, (category_id, category_name))

        # Insert competition
        cursor.execute("""
            INSERT IGNORE INTO Competitions
            (competition_id, competition_name, type, gender, parent_id, category_id)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (
            competition_id,
            competition_name,
            type_value,
            gender,
            parent_id,
            category_id
        ))

    conn.commit()

    print("Re-enabling foreign key checks...")
    cursor.execute("SET FOREIGN_KEY_CHECKS = 1")

    cursor.close()
    conn.close()

    print("Insertion completed.")


# -------- MAIN EXECUTION BLOCK --------
if __name__ == "__main__":
    print("Starting ETL process...")
    data = fetch_competitions()
    insert_data(data)
    print("ETL finished successfully.")