from datetime import datetime

def write_audit_log(action: str):
    with open("audit.log", "a") as log:
        log.write(f"{datetime.now()} - {action}\n")