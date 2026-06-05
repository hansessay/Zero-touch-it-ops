from prometheus_client import Counter, Gauge

onboarding_total = Counter(
    "onboarding_total",
    "Total number of onboarding workflows"
)

offboarding_total = Counter(
    "offboarding_total",
    "Total number of offboarding workflows"
)

devices_total = Gauge(
    "devices_total",
    "Total number of devices"
)

security_agent_coverage = Gauge(
    "security_agent_coverage_percent",
    "Percentage of devices with security agent installed"
)

unauthorized_saas_apps = Gauge(
    "unauthorized_saas_apps",
    "Number of unauthorized SaaS applications"
)