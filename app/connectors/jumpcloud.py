def create_user(email: str):
    return {
        "tool": "JumpCloud",
        "action": "create_user",
        "status": "success",
        "email": email
    }

def disable_user(email: str):
    return {
        "tool": "JumpCloud",
        "action": "disable_user",
        "status": "success",
        "email": email
    }
