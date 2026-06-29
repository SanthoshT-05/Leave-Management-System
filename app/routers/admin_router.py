from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.leave import LeaveRequest
from app.dependencies.auth import get_current_user

router = APIRouter(
    prefix="/admin",
    tags=["Admin"]
)

@router.get("/leaves")
def all_leaves(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if current_user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Access Denied"
        )

    return db.query(LeaveRequest).all()

@router.put("/approve/{leave_id}")
def approve_leave(
    leave_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if current_user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Access Denied"
        )

    leave = db.query(LeaveRequest).filter(
        LeaveRequest.id == leave_id
    ).first()

    if not leave:
        raise HTTPException(
            status_code=404,
            detail="Leave not found"
        )

    leave.status = "Approved"

    db.commit()

    return {
        "message": "Leave Approved"
    }

@router.put("/reject/{leave_id}")
def reject_leave(
    leave_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if current_user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Access Denied"
        )

    leave = db.query(LeaveRequest).filter(
        LeaveRequest.id == leave_id
    ).first()

    if not leave:
        raise HTTPException(
            status_code=404,
            detail="Leave not found"
        )

    leave.status = "Rejected"

    db.commit()

    return {
        "message": "Leave Rejected"
    }