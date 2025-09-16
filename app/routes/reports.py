from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()

# Mock storage
reports = []

class Report(BaseModel):
    user: str
    issue: str
    location: str

@router.post("/submit")
def submit_report(report: Report):
    reports.append(report.dict())
    return {"status": "ok", "message": "Report submitted", "report": report}

@router.get("/list")
def list_reports():
    return {"status": "ok", "reports": reports}
