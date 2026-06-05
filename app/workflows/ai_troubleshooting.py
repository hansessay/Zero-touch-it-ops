def analyze_device(device):

    findings = []
    risk = "low"

    if hasattr(device, "security_agent_installed"):
        if not device.security_agent_installed:
            findings.append(
                "Security agent not installed"
            )
            risk = "high"

    if hasattr(device, "uptime_hours"):
        if device.uptime_hours > 720:
            findings.append(
                "Device uptime exceeds 30 days"
            )

    if len(findings) == 0:
        findings.append(
            "No issues detected"
        )

    return {
        "risk": risk,
        "findings": findings,
        "recommendation":
            "Review findings and remediate issues"
    }