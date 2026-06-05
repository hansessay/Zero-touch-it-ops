import subprocess


def run_gam_command(command: list[str]):
    try:
        result = subprocess.run(
            ["gam"] + command,
            capture_output=True,
            text=True,
            timeout=60
        )

        return {
            "system": "GAM",
            "command": "gam " + " ".join(command),
            "status_code": result.returncode,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "status": "completed" if result.returncode == 0 else "failed"
        }

    except FileNotFoundError:
        return {
            "system": "GAM",
            "command": "gam " + " ".join(command),
            "status": "not_installed",
            "error": "GAM is not installed or not available in PATH"
        }


def gam_info_user(email: str):
    return run_gam_command(["info", "user", email])


def gam_suspend_user(email: str):
    return run_gam_command(["update", "user", email, "suspended", "on"])


def gam_unsuspend_user(email: str):
    return run_gam_command(["update", "user", email, "suspended", "off"])


def gam_add_user_to_group(user_email: str, group_email: str):
    return run_gam_command(["update", "group", group_email, "add", "member", user_email])