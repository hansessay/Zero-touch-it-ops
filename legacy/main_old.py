from fastapi import FastAPI
from fastapi import Depends
from fastapi.responses import Response

from app.workflows.ai_troubleshooting import analyze_device

from sqlalchemy.orm import Session

from prometheus_client import generate_latest, CONTENT_TYPE_LATEST

from app.database import engine, get_db
from app.db_models import Base, WorkflowRun

from app.models.user import UserRequest
from app.models.device import Device
from app.models.saas import SaaSApp

from app.workflows.onboarding import run_onboarding
from app.workflows.offboarding import run_offboarding

from app.workflows.saas_discovery import (
    add_saas_app,
    run_saas_discovery
)

from app.workflows.fleet_health import (
    calculate_fleet_health
)

from app.workflows.escalation import (
    check_user_access,
    collect_device_diagnostics,
    safe_remediation
)

from app.telemetry.metrics import (
    onboarding_total,
    offboarding_total,
    devices_total
)

app = FastAPI(title="Zero-Touch IT Operations Platform")

Base.metadata.create_all(bind=engine)

devices = []


@app.get("/")
def root():
    return {
        "message": "Zero-Touch IT Operations Platform is running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.post("/onboarding/start")
def start_onboarding(user: UserRequest, db: Session = Depends(get_db)):
    result = run_onboarding(user)

    workflow = WorkflowRun(
        workflow="onboarding",
        user_email=user.email,
        status=result["status"]
    )

    db.add(workflow)
    db.commit()
    db.refresh(workflow)

    result["workflow_id"] = workflow.id

    onboarding_total.inc()

    return result


@app.post("/offboarding/start")
def start_offboarding(user: UserRequest, db: Session = Depends(get_db)):
    result = run_offboarding(user)

    workflow = WorkflowRun(
        workflow="offboarding",
        user_email=user.email,
        status=result["status"]
    )

    db.add(workflow)
    db.commit()
    db.refresh(workflow)

    result["workflow_id"] = workflow.id

    offboarding_total.inc()

    return result


@app.get("/workflows/history")
def workflow_history(db: Session = Depends(get_db)):
    return db.query(WorkflowRun).all()


@app.post("/devices")
def add_device(device: Device):
    devices.append(device)

    devices_total.set(len(devices))

    return {
        "status": "device added",
        "device": device
    }


@app.get("/devices")
def get_devices():
    return devices


@app.get("/audit")
def get_audit_log():
    try:
        with open("audit.log", "r") as log:
            return {
                "audit_log": log.readlines()
            }

    except FileNotFoundError:
        return {
            "audit_log": []
        }


@app.post("/saas/apps")
def add_app(app: SaaSApp):
    return add_saas_app(app)


@app.get("/saas/discovery")
def saas_discovery():
    return run_saas_discovery()


@app.get("/telemetry/fleet-health")
def fleet_health():
    return calculate_fleet_health(devices)


@app.get("/tier3/check-user-access/{email}")
def tier3_check_user_access(email: str):
    return check_user_access(email)


@app.get("/tier3/device-diagnostics/{hostname}")
def tier3_device_diagnostics(hostname: str):
    return collect_device_diagnostics(hostname)


@app.post("/tier3/remediate-device/{hostname}")
def tier3_remediate_device(hostname: str):
    return safe_remediation(hostname)


@app.get("/metrics")
def metrics():
    return Response(
        generate_latest(),
        media_type=CONTENT_TYPE_LATEST
    )

@app.get("/ai/troubleshoot/{hostname}")
def ai_troubleshoot(hostname: str):

    for device in devices:

        if device.hostname == hostname:
            return analyze_device(device)

    return {
        "error": "device not found"
    }