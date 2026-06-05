def calculate_fleet_health(devices):
    total = len(devices)

    if total == 0:
        return {
            "total_devices": 0,
            "healthy_devices": 0,
            "security_agent_coverage": "0%",
            "average_uptime_hours": 0
        }

    healthy = 0
    security_agent_count = 0
    total_uptime = 0

    for device in devices:
        if device.security_agent_installed:
            security_agent_count += 1

        if device.security_agent_installed and device.uptime_hours < 720:
            healthy += 1

        total_uptime += device.uptime_hours

    return {
        "total_devices": total,
        "healthy_devices": healthy,
        "security_agent_coverage": f"{round((security_agent_count / total) * 100, 2)}%",
        "average_uptime_hours": round(total_uptime / total, 2)
    }