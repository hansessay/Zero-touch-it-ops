from app.audit.logger import write_audit_log
from app.connectors import jumpcloud, google_workspace, slack, youtrack

def run_offboarding(user):
    write_audit_log(f"Started offboarding for {user.email}")

    results = [
        jumpcloud.disable_user(user.email),
        google_workspace.suspend_account(user.email),
        slack.deactivate_user(user.email),
        youtrack.create_offboarding_ticket(user.email)
    ]

    for result in results:
        write_audit_log(
            f"{result['tool']} - {result['action']} - {result['status']} - {result['email']}"
        )

    write_audit_log(f"Completed offboarding for {user.email}")

    return {
        "workflow": "offboarding",
        "status": "completed",
        "user": user.email,
        "results": results
    }