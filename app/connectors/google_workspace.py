def create_account(email: str):
    return {
        "tool": "Google Workspace",
        "action": "create_account",
        "status": "success",
        "email": email
    }

def suspend_account(email: str):
    return {
        "tool": "Google Workspace",
        "action": "suspend_account",
        "status": "success",
        "email": email
    }