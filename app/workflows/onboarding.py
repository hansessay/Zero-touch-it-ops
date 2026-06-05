from app.audit.logger import write_audit_log
from app.connectors import jumpcloud
from app.connectors import google_workspace
from app.connectors import slack
from app.connectors import youtrack

def run_onboarding(user):
    write_audit_log(f"Started onboarding for {user.email}")

    results = []

    results.append(jumpcloud.create_user(user.email))
    results.append(google_workspace.create_account(user.email))
    results.append(slack.invite_user(user.email))
    results.append(youtrack.create_onboarding_ticket(user.email))

    for result in results:
        write_audit_log(
            f"{result['tool']} - {result['action']} - {result['status']} - {result['email']}"
        )

    write_audit_log(f"Completed onboarding for {user.email}")

    return {
        "workflow": "onboarding",
        "status": "completed",
        "user": user.email,
        "results": results
    }