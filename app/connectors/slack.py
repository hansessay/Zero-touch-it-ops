def invite_user(email: str):
    return {
        "tool": "Slack",
        "action": "invite_user",
        "status": "success",
        "email": email
    }

def deactivate_user(email: str):
    return {
        "tool": "Slack",
        "action": "deactivate_user",
        "status": "success",
        "email": email
    }