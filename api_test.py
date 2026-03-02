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
    data = get_data("doubles-competitor-rankings.json")

    if data:
        print("Top level keys:", data.keys())