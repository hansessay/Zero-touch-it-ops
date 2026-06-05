
import requests

API_URL = "http://127.0.0.1:8002"

user = {
    "first_name": "Maya",
    "last_name": "Andersson",
    "email": "maya.andersson@company.com",
    "department": "Finance",
    "manager": "Cheikh Fall"
}

print("Starting onboarding workflow...")

onboarding = requests.post(
    f"{API_URL}/onboarding/start",
    json=user
)

print(onboarding.json())

print("\nFetching workflow history...")

history = requests.get(
    f"{API_URL}/workflows/history"
)

print(history.json())