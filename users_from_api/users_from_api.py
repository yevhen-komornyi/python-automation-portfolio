import requests

URL = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(URL, timeout=10)
    response.raise_for_status()
except requests.RequestException as e:
    print(f"Request failed: {e}")
    exit()

users = response.json()

for user in users:
    print(f"Name: {user['name']}")
    print(f"Email: {user['email']}")
    print(f"City: {user['address']['city']}")
    print("-" * 20)