import requests

API_URL = "http://127.0.0.1:8002"

saas_apps = [
    {
        "name": "Notion",
        "owner": "IT",
        "monthly_cost": 10,
        "active_users": 5,
        "license_count": 20
    },
    {
        "name": "Dropbox",
        "owner": "Marketing",
        "monthly_cost": 15,
        "active_users": 2,
        "license_count": 10
    },
    {
        "name": "Slack",
        "owner": "IT",
        "monthly_cost": 12,
        "active_users": 100,
        "license_count": 100
    }
]

for app in saas_apps:
    response = requests.post(
        f"{API_URL}/saas/apps",
        json=app
    )

    print(response.json())

discovery = requests.get(f"{API_URL}/saas/discovery")

print("SaaS Discovery Result:")
print(discovery.json())