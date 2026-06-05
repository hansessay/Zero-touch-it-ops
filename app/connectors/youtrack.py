def create_onboarding_ticket(email: str):
    return {
        "tool": "YouTrack",
        "action": "create_onboarding_ticket",
        "status": "success",
        "email": email
    }

def create_offboarding_ticket(email: str):
    return {
        "tool": "YouTrack",
        "action": "create_offboarding_ticket",
        "status": "success",
        "email": email
    }