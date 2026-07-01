from fastapi import APIRouter, Depends, UploadFile, File
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies.auth import get_current_user
from app.models.user import User
from app.schemas.profile_schema import ProfileUpdate
import os
import shutil

router = APIRouter(
    prefix="/profile",
    tags=["Profile"]
)

@router.get("/me")
def profile(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
    User.email == current_user["sub"]
).first()

    return{
    "employee_id": user.employee_id,
    "full_name": user.full_name,
    "email": user.email,
    "role": user.role,
    "profile_image": user.profile_image,
    "is_active": user.is_active,
    "created_at": user.created_at
}

@router.put("/update")
def update_profile(
    data: ProfileUpdate,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.email == current_user["sub"]
    ).first()

    user.full_name = data.full_name
    user.email = data.email

    db.commit()

    return {
        "message": "Profile Updated Successfully"
    }

@router.post("/upload-avatar")
def upload_avatar(
    file: UploadFile = File(...),
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    folder = "uploads/profile_images"
    os.makedirs(folder, exist_ok=True)

    filename = f"{current_user['employee_id']}_{file.filename}"
    filepath = os.path.join(folder, filename)

    with open(filepath, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    user = db.query(User).filter(
        User.email == current_user["sub"]
    ).first()

    user.profile_image = filepath

    db.commit()

    return {
        "message": "Profile image uploaded successfully",
        "profile_image": filepath
    }
@router.delete("/remove-avatar")
def remove_avatar(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.email == current_user["sub"]
    ).first()

    if user.profile_image and os.path.exists(user.profile_image):
        os.remove(user.profile_image)

    user.profile_image = None

    db.commit()

    return {
        "message": "Profile picture removed successfully"
    }