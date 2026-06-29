from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies.auth import get_current_user
from app.models.leave import LeaveRequest

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)


@router.get("/employee")
def employee_dashboard(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    employee_id = current_user["employee_id"]

    total = db.query(LeaveRequest).filter(
        LeaveRequest.employee_id == employee_id
    ).count()

    approved = db.query(LeaveRequest).filter(
        LeaveRequest.employee_id == employee_id,
        LeaveRequest.status == "Approved"
    ).count()

    rejected = db.query(LeaveRequest).filter(
        LeaveRequest.employee_id == employee_id,
        LeaveRequest.status == "Rejected"
    ).count()

    pending = db.query(LeaveRequest).filter(
        LeaveRequest.employee_id == employee_id,
        LeaveRequest.status == "Pending"
    ).count()

    return {
        "total_leaves": total,
        "approved": approved,
        "rejected": rejected,
        "pending": pending
    }