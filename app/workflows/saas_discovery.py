from app.telemetry.metrics import unauthorized_saas_apps
from app.connectors.slack_alerts import send_alert

APPROVED_APPS = [
    "Google Workspace",
    "Slack",
    "JumpCloud",
    "YouTrack",
    "GitHub",
    "Azure"
]

discovered_apps = []


def add_saas_app(app):
    discovered_apps.append(app)

    return {
        "status": "app added",
        "app": app
    }


def run_saas_discovery():

    unauthorized = []
    license_waste = []
    alerts = []

    for app in discovered_apps:

        if app.name not in APPROVED_APPS:
            unauthorized.append(app)

        unused_licenses = app.license_count - app.active_users

        if unused_licenses > 0:
            license_waste.append({
                "app": app.name,
                "unused_licenses": unused_licenses,
                "estimated_waste": unused_licenses * app.monthly_cost
            })

    unauthorized_saas_apps.set(len(unauthorized))

    for app in unauthorized:
        alert = send_alert(
            f"Shadow IT detected: {app.name}, owner: {app.owner}"
        )
        alerts.append(alert)

    return {
        "approved_apps": APPROVED_APPS,
        "unauthorized_apps": unauthorized,
        "license_waste": license_waste,
        "alerts": alerts
    }