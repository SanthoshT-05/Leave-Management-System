from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.leave import LeaveRequest
from app.dependencies.auth import get_current_user
from app.schemas.leave_schema import LeaveUpdate
from datetime import date
import os
import shutil

router = APIRouter(
    prefix="/leave",
    tags=["Leave Management"]
)


@router.post("/apply")
def apply_leave(
    leave_type: str = Form(...),
    start_date: date = Form(...),
    end_date: date = Form(...),
    reason: str = Form(...),
    document: UploadFile = File(None),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    
    if start_date < date.today():
        raise HTTPException(
            status_code=400,
            detail="Start date cannot be in the past."
        )

    if end_date < start_date:
        raise HTTPException(
            status_code=400,
            detail="End date cannot be earlier than the start date."
        )

    filepath = None

    if document:
        folder = "uploads/leave_documents"
        os.makedirs(folder, exist_ok=True)

        filename = f"{current_user['employee_id']}_{document.filename}"
        filepath = os.path.join(folder, filename)

        with open(filepath, "wb") as buffer:
            shutil.copyfileobj(document.file, buffer)

    new_leave = LeaveRequest(
        employee_id=current_user["employee_id"],
        leave_type=leave_type,
        start_date=start_date,
        end_date=end_date,
        reason=reason,
        support_document=filepath
    )

    db.add(new_leave)
    db.commit()
    db.refresh(new_leave)

    return {
        "message": "Leave Applied Successfully",
        "leave": {
            "id": new_leave.id,
            "leave_type": new_leave.leave_type,
            "start_date": new_leave.start_date,
            "end_date": new_leave.end_date,
            "status": new_leave.status,
            "support_document": new_leave.support_document
        }
    }


@router.get("/my-leaves")
def my_leaves(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    leaves = db.query(LeaveRequest).filter(
        LeaveRequest.employee_id == current_user["employee_id"]
    ).all()

    return [
        {
            "id": leave.id,
            "leave_type": leave.leave_type,
            "start_date": leave.start_date,
            "end_date": leave.end_date,
            "reason": leave.reason,
            "status": leave.status,
            "support_document": leave.support_document,
            "admin_remark": leave.admin_remark,
            "created_at": leave.created_at
        }
        for leave in leaves
    ]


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

    # Date Validation
    if updated_leave.start_date < date.today():
        raise HTTPException(
            status_code=400,
            detail="Start date cannot be in the past."
        )

    if updated_leave.end_date < updated_leave.start_date:
        raise HTTPException(
            status_code=400,
            detail="End date cannot be earlier than the start date."
        )

    leave.leave_type = updated_leave.leave_type
    leave.start_date = updated_leave.start_date
    leave.end_date = updated_leave.end_date
    leave.reason = updated_leave.reason

    db.commit()
    db.refresh(leave)

    return {
        "message": "Leave updated successfully",
        "leave": {
            "id": leave.id,
            "leave_type": leave.leave_type,
            "start_date": leave.start_date,
            "end_date": leave.end_date,
            "reason": leave.reason,
            "status": leave.status,
            "support_document": leave.support_document,
            "admin_remark": leave.admin_remark
        }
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

    if leave.support_document and os.path.exists(leave.support_document):
        os.remove(leave.support_document)

    db.delete(leave)
    db.commit()

    return {
        "message": "Leave deleted successfully"
    }