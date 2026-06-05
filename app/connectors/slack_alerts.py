from app.audit.logger import write_audit_log


def send_alert(message: str):
    write_audit_log(f"Slack alert sent: {message}")

    return {
        "tool": "Slack",
        "action": "send_alert",
        "status": "success",
        "message": message
    }