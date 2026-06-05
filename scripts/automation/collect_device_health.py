import requests

API_URL = "http://127.0.0.1:8002"

devices = [
    {
        "hostname": "laptop-001",
        "os": "Windows 11",
        "current_version": "23H2",
        "security_agent_installed": True,
        "uptime_hours": 120
    },
    {
        "hostname": "server-001",
        "os": "Ubuntu 22.04",
        "current_version": "22.04",
        "security_agent_installed": False,
        "uptime_hours": 900
    }
]

for device in devices:
    response = requests.post(
        f"{API_URL}/devices",
        json=device
    )
    print(response.json())

health = requests.get(f"{API_URL}/telemetry/fleet-health")

print("Fleet Health Result:")
print(health.json())