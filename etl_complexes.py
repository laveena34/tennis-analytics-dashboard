import requests
import os
from dotenv import load_dotenv
from db_connection import get_connection

load_dotenv()

API_KEY = os.getenv("API_KEY")
BASE_URL = "https://api.sportradar.com/tennis/trial/v3/en"


def fetch_complexes():
    print("Fetching complexes from API...")
    url = f"{BASE_URL}/complexes.json"
    params = {"api_key": API_KEY}

    response = requests.get(url, params=params)
    response.raise_for_status()
    data = response.json()

    print("Total complexes from API:",
          len(data.get("complexes", [])))
    return data


def insert_data(data):
    conn = get_connection()
    cursor = conn.cursor()

    complexes = data.get("complexes", [])

    print("Disabling foreign key checks...")
    cursor.execute("SET FOREIGN_KEY_CHECKS = 0")

    for comp in complexes:
        complex_id = comp.get("id")
        complex_name = comp.get("name")

        # Insert Complex
        cursor.execute("""
            INSERT IGNORE INTO Complexes (complex_id, complex_name)
            VALUES (%s, %s)
        """, (complex_id, complex_name))

        venues = comp.get("venues", [])

        for venue in venues:
            cursor.execute("""
                INSERT IGNORE INTO Venues
                (venue_id, venue_name, city_name, country_name, country_code, timezone, complex_id)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, (
                venue.get("id"),
                venue.get("name"),
                venue.get("city_name"),
                venue.get("country_name"),
                venue.get("country_code"),
                venue.get("timezone"),
                complex_id
            ))

    conn.commit()

    print("Re-enabling foreign key checks...")
    cursor.execute("SET FOREIGN_KEY_CHECKS = 1")

    cursor.close()
    conn.close()

    print("Complexes & Venues inserted successfully.")


if __name__ == "__main__":
    print("Starting Complexes ETL...")
    data = fetch_complexes()
    insert_data(data)
    print("ETL finished.")