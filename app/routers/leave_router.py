from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.leave import LeaveRequest
from app.schemas.leave_schema import LeaveCreate
from app.dependencies.auth import get_current_user
from app.schemas.leave_schema import LeaveUpdate

import os
import shutil


router = APIRouter(
    prefix="/leave",
    tags=["Leave Management"]
)


@router.post("/apply")
def apply_leave(
    leave_type: str = Form(...),
    start_date: str = Form(...),
    end_date: str = Form(...),
    reason: str = Form(...),
    document: UploadFile = File(None),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    filename = None

    if document:

        os.makedirs("uploads", exist_ok=True)

        filename = document.filename

        filepath = os.path.join("uploads", filename)

        with open(filepath, "wb") as buffer:
            shutil.copyfileobj(document.file, buffer)

    new_leave = LeaveRequest(
        employee_id=current_user["employee_id"],
        leave_type=leave_type,
        start_date=start_date,
        end_date=end_date,
        reason=reason,
        support_document=filename
    )

    db.add(new_leave)
    db.commit()
    db.refresh(new_leave)

    return {
        "message": "Leave Applied Successfully",
        "leave_id": new_leave.id
    }
@router.get("/my-leaves")
def my_leaves(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    leaves = db.query(LeaveRequest).filter(
        LeaveRequest.employee_id == current_user["employee_id"]
    ).all()

    return leaves

@router.put("/update/{leave_id}")
def update_leave(
    leave_id: int,
    updated_leave: LeaveUpdate,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    leave = db.query(LeaveRequest).filter(
        LeaveRequest.id == leave_id,
        LeaveRequest.employee_id == current_user["employee_id"]
    ).first()

    if not leave:
        raise HTTPException(
            status_code=404,
            detail="Leave request not found"
        )

    if leave.status != "Pending":
        raise HTTPException(
            status_code=400,
            detail="Only pending leave requests can be updated"
        )

    leave.leave_type = updated_leave.leave_type
    leave.start_date = updated_leave.start_date
    leave.end_date = updated_leave.end_date
    leave.reason = updated_leave.reason

    db.commit()
    db.refresh(leave)

    return {
        "message": "Leave updated successfully",
        "leave": leave
    }

@router.delete("/delete/{leave_id}")
def delete_leave(
    leave_id: int,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    leave = db.query(LeaveRequest).filter(
        LeaveRequest.id == leave_id,
        LeaveRequest.employee_id == current_user["employee_id"]
    ).first()

    if not leave:
        raise HTTPException(
            status_code=404,
            detail="Leave request not found"
        )

    if leave.status != "Pending":
        raise HTTPException(
            status_code=400,
            detail="Approved or Rejected leave cannot be deleted"
        )

    db.delete(leave)
    db.commit()

    return {
        "message": "Leave deleted successfully"
    }