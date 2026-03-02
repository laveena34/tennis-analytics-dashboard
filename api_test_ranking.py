import requests
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path=".env")

API_KEY = os.getenv("API_KEY")
BASE_URL = "https://api.sportradar.com/tennis/trial/v3/en"

def get_data(endpoint):
    url = f"{BASE_URL}/{endpoint}"
    params = {"api_key": API_KEY}

    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as e:
        print("API Error:", e)
        return None

if __name__ == "__main__":
    data = get_data("double_competitors_rankings.json")

    if data:
        print("Top level keys:", data.keys())

    if data:
        rankings = data.get("rankings", [])

        '''print("Number of ranking groups:", len(rankings))
        print("\nSample ranking group:\n")
        print(rankings[0])
    for group in rankings:
        if "competitor_rankings" not in group:
            print("Missing competitor_rankings")
    for group in rankings:
        for record in group.get("competitor_rankings", []):
            if "competitor" not in record:
                print("Missing competitor:", record)'''
    for group in rankings:
        for record in group.get("competitor_rankings", []):
            if "movement" not in record:
                print("Missing movement")