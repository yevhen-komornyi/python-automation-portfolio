import csv

import requests


def fetch_json(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Request to {url} failed: {e}")
        exit()
    return response.json()


def save_to_file(rows):
    try:
        with open("posts_report.csv", mode="w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=["name", "email", "posts_count"])
            writer.writeheader()
            writer.writerows(rows)
    except OSError as e:
        print(f"Could not save the file: {e}")


posts = fetch_json("https://jsonplaceholder.typicode.com/posts")
users = fetch_json("https://jsonplaceholder.typicode.com/users")

number_of_posts = {}

for post in posts:
    user_id = post["userId"]
    if user_id in number_of_posts:
        number_of_posts[user_id] += 1
    else:
        number_of_posts[user_id] = 1

rows = []

for user in users:
    row = {
        "name": user["name"],
        "email": user["email"],
        "posts_count": number_of_posts.get(user["id"], 0),
    }
    rows.append(row)

save_to_file(rows)
print("Report saved to posts_report.csv")