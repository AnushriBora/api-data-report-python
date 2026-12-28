import csv
import requests

API_URL = "https://jsonplaceholder.typicode.com/users"
OUTPUT_FILE = "users_report.csv"


def fetch_users(url: str) -> list[dict]:
    response = requests.get(url, timeout=15)
    response.raise_for_status()
    return response.json()


def save_to_csv(users: list[dict], filename: str) -> None:
    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Name", "Username", "Email", "City", "Company"])
        for user in users:
            writer.writerow([
                user["id"],
                user["name"],
                user["username"],
                user["email"],
                user["address"]["city"],
                user["company"]["name"],
            ])


def main() -> None:
    users = fetch_users(API_URL)
    save_to_csv(users, OUTPUT_FILE)
    print(f"Done! Saved {len(users)} users to {OUTPUT_FILE}.")


if __name__ == "__main__":
    main()
