import requests 

response = requests.get("https://api.github.com/users/octocat")
data = response.json()
print(data["name"])
print(data["public_repos"])
import csv

with open("result.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "public_repos"])
    writer.writerow([data["name"], data["public_repos"]])