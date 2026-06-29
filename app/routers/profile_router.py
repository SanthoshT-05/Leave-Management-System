from fastapi import APIRouter, Depends, UploadFile, File
from sqlalchemy.orm import Session

from app.database import get_db
from app.dependencies.auth import get_current_user
from app.models.user import User
from app.schemas.profile_schema import ProfileUpdate

router = APIRouter(
    prefix="/profile",
    tags=["Profile"]
)

@router.get("/me")
def profile(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    return db.query(User).filter(
        User.email == current_user["sub"]
    ).first()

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

    filename = file.filename

    user = db.query(User).filter(
        User.email == current_user["sub"]
    ).first()

    user.profile_image = filename

    db.commit()

    return {
        "message": "Avatar Uploaded",
        "filename": filename
    }