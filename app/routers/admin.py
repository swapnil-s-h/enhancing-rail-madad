from fastapi import APIRouter, Query, HTTPException
from typing import Optional, Dict, Any
from app.services.complaint_handler import get_all_complaints
from pydantic import BaseModel
from app.services.admin_auth import authenticate_admin
from app.services.complaint_handler import update_complaint_status

router = APIRouter()

@router.get("/complaints", response_model=Dict[str, Any], summary="List and filter all complaints")
def list_complaints(
    complaint_type: Optional[str] = Query(None, description="Filter by complaint type"),
    start_ts: Optional[str] = Query(None, description="Filter complaints from this ISO timestamp"),
    end_ts: Optional[str] = Query(None, description="Filter complaints up to this ISO timestamp"),
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(100, ge=1, description="Max number of records to return"),
) -> Dict[str, Any]:
    """
    Retrieve a list of complaints with optional filtering by type and timestamp, and pagination.
    """
    complaints = get_all_complaints()

    # Filter by type
    if complaint_type:
        complaints = [c for c in complaints if c.get("complaint_type") == complaint_type]

    # Filter by timestamp
    if start_ts:
        complaints = [c for c in complaints if c.get("timestamp", "") >= start_ts]
    if end_ts:
        complaints = [c for c in complaints if c.get("timestamp", "") <= end_ts]

    total = len(complaints)
    paginated = complaints[skip : skip + limit]

    return {"total": total, "count": len(paginated), "complaints": paginated}

@router.get("/stats", response_model=Dict[str, Any], summary="Get aggregate complaint statistics")
def get_statistics() -> Dict[str, Any]:
    """
    Return overall statistics: total complaints and count by complaint type.
    """
    complaints = get_all_complaints()
    if not complaints:
        raise HTTPException(status_code=404, detail="No complaints found.")

    # Aggregate counts by type
    counts: Dict[str, int] = {}
    for c in complaints:
        ctype = c.get("complaint_type", "unknown")
        counts[ctype] = counts.get(ctype, 0) + 1

    return {
        "total_complaints": len(complaints),
        "counts_by_type": counts
    }

class AdminLoginRequest(BaseModel):
    username: str
    password: str

@router.post("/login")
def login_admin(login_req: AdminLoginRequest):
    admin = authenticate_admin(login_req.username, login_req.password)
    if not admin:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return admin

class ComplaintUpdateRequest(BaseModel):
    complaint_id: str
    status: str
    remark: str

@router.put("/update")
def update_complaint(update_data: ComplaintUpdateRequest):
    success = update_complaint_status(update_data.complaint_id, update_data.status, update_data.remark)
    if not success:
        raise HTTPException(status_code=404, detail="Complaint not found")
    return {"message": "Complaint updated successfully"}
