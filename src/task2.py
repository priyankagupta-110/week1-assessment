import csv
import json
import os
import requests
import urllib3
from dotenv import load_dotenv

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# 1. Load environment variables from .env
load_dotenv()
api_key = os.getenv("API_KEY")

# 2. Read data/employees.csv with csv.DictReader
employees = []
high_earners = []

with open("data/employees.csv", mode="r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        row["id"] = int(row["id"])
        row["salary"] = int(row["salary"])
        employees.append(row)
        if row["salary"] > 50000:
            high_earners.append(row)

print(f"Rows read: {len(employees)} | High earners: {len(high_earners)}")

# Write data/employees.json
with open("data/employees.json", mode="w", encoding="utf-8") as f:
    json.dump(employees, f, indent=4)

# Write data/high_earners.csv
with open("data/high_earners.csv", mode="w", newline="", encoding="utf-8") as f:
    fieldnames = ["id", "name", "department", "salary", "city"]
    writer = csv.DictWriter(f, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(high_earners)

# 3. GET /users with timeout=5 and error handling
base_url = "https://jsonplaceholder.typicode.com/users"
headers = {"Authorization": f"Bearer {api_key}"} if api_key else {}

try:
    response = requests.get(base_url, headers=headers, timeout=5, verify=False)
    response.raise_for_status()
    users = response.json()

    # Print id, name, and email of the first 3 users
    for user in users[:3]:
        print(f"{user['id']} - {user['name']} - {user['email']}")

    # 4. Parse nested JSON fields safely with .get() and save to data/users.json
    parsed_users = []
    for user in users:
        parsed_users.append({
            "id": user.get("id"),
            "name": user.get("name"),
            "email": user.get("email"),
            "city": user.get("address", {}).get("city"),
            "company": user.get("company", {}).get("name")
        })

    with open("data/users.json", mode="w", encoding="utf-8") as f:
        json.dump(parsed_users, f, indent=4)

except requests.exceptions.Timeout:
    print("Error: Request timed out")
except requests.exceptions.ConnectionError:
    print("Error: Connection failed")
except requests.exceptions.HTTPError as e:
    print(f"HTTP Error: {e}")

# 5. Handle 404 on /users/9999
try:
    res_404 = requests.get(f"{base_url}/9999", timeout=5, verify=False)
    if res_404.status_code == 404:
        print("/users/9999 -> 404 Not found")
except requests.exceptions.Timeout:
    print("Error: Request timed out on /users/9999")
except requests.exceptions.ConnectionError:
    print("Error: Connection failed on /users/9999")
