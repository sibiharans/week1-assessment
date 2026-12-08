import csv
import json
import os

import requests
from dotenv import load_dotenv
from requests.exceptions import ConnectionError, HTTPError, Timeout

load_dotenv()
API_KEY = os.getenv("API_KEY")

USERS_URL = "https://jsonplaceholder.typicode.com/users"


def read_employees(path="employees.csv"):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        row["id"] = int(row["id"])
        row["salary"] = int(row["salary"])
    return rows


def save_employees(rows):
    with open("employees.json", "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=2)

    high = [r for r in rows if r["salary"] > 50000]
    with open("high_earners.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(high)
    return high


def fetch_users():
    try:
        response = requests.get(USERS_URL, timeout=5)
        response.raise_for_status()
        return response.json()
    except Timeout:
        print("Request timed out")
    except ConnectionError:
        print("Could not connect to the API")
    except HTTPError as err:
        print(f"HTTP error: {err}")
    return []


def check_missing_user():
    try:
        response = requests.get(f"{USERS_URL}/9999", timeout=5)
        if response.status_code == 404:
            print("/users/9999 -> 404 Not found")
        else:
            print(f"/users/9999 -> {response.status_code}")
    except Timeout:
        print("Request timed out")
    except ConnectionError:
        print("Could not connect to the API")


def parse_users(users):
    return [
        {
            "id": u.get("id"),
            "name": u.get("name"),
            "email": u.get("email"),
            "city": u.get("address", {}).get("city"),
        }
        for u in users
    ]


if __name__ == "__main__":
    employees = read_employees()
    high = save_employees(employees)
    print(f"Rows read: {len(employees)} | High earners: {len(high)}")

    users = fetch_users()
    for u in users[:3]:
        print(f"{u.get('id')} - {u.get('name')} - {u.get('email')}")

    check_missing_user()

    with open("users.json", "w", encoding="utf-8") as f:
        json.dump(parse_users(users), f, indent=2)