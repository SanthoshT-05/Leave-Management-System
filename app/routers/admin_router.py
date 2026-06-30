from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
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

    leaves = db.query(LeaveRequest).all()

    return [
    {
        "id": leave.id,
        "employee_id": leave.employee_id,
        "leave_type": leave.leave_type,
        "start_date": leave.start_date,
        "end_date": leave.end_date,
        "reason": leave.reason,
        "support_document": leave.support_document,
        "status": leave.status,
        "admin_remark": leave.admin_remark,
        "created_at": leave.created_at
    }
    for leave in leaves
]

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

    if leave.status != "Pending":
        raise HTTPException(
            status_code=400,
            detail="Leave already processed"
        )

    leave.admin_remark = "Approved by Admin"

    leave.status = "Approved"
    db.commit()
    db.refresh(leave)

    return {
    "message": "Leave Approved",
    "leave_id": leave.id,
    "status": leave.status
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

    if leave.status != "Pending":
        raise HTTPException(
        status_code=400,
        detail="Leave already processed"
    )

    leave.admin_remark = "Rejected by Admin"
    
    leave.status = "Rejected"
    db.commit()
    db.refresh(leave)

    return {
    "message": "Leave Rejected",
    "leave_id": leave.id,
    "status": leave.status
}

@router.get("/employees")
def employee_list(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    if current_user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Access Denied"
        )

    employees = db.query(User).all()

    return [
        {
            "employee_id": emp.employee_id,
            "full_name": emp.full_name,
            "email": emp.email,
            "role": emp.role,
            "profile_image": emp.profile_image,
            "is_active": emp.is_active
        }
        for emp in employees
    ]