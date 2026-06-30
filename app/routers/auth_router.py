from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import User
from app.schemas.user_schema import UserRegister
from app.auth.hash import hash_password
from fastapi.security import OAuth2PasswordRequestForm
from app.auth.jwt_handler import create_access_token
from app.auth.hash import verify_password
from app.dependencies.auth import get_current_user
from app.schemas.user_schema import ChangePassword
from app.schemas.user_schema import ForgotPassword

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)



@router.post("/register")
def register(user: UserRegister, db: Session = Depends(get_db)):

    # Check if email already exists
    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    # Generate Employee ID automatically
    prefix = "EMP"

    last_user = (
        db.query(User)
        .filter(User.employee_id.like(f"{prefix}%"))
        .order_by(User.id.desc())
        .first()
    )

    if last_user:
        last_number = int(last_user.employee_id.replace(prefix, ""))
        employee_id = f"{prefix}{last_number + 1:03d}"
    else:
        employee_id = f"{prefix}001"

    # Create new employee
    new_user = User(
        employee_id=employee_id,
        full_name=user.full_name,
        email=user.email,
        password=hash_password(user.password),
        role="employee"
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "User Registered Successfully",
        "employee_id": employee_id
    }

@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):

    existing_user = db.query(User).filter(
        User.email == form_data.username
    ).first()

    if not existing_user:
        raise HTTPException(
            status_code=401,
            detail="Invalid Email"
        )

    if not verify_password(
        form_data.password,
        existing_user.password
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid Password"
        )

    token_data = {
        "sub": existing_user.email,
        "employee_id": existing_user.employee_id,
        "role": existing_user.role
    }

    token = create_access_token(token_data)

    return {
        "access_token": token,
        "token_type": "bearer"
    }

@router.get("/me")
def current_user(user=Depends(get_current_user)):
    return user

@router.put("/change-password")
def change_password(
    data: ChangePassword,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.email == current_user["sub"]
    ).first()

    if not verify_password(data.old_password, user.password):
        raise HTTPException(
            status_code=400,
            detail="Old password is incorrect"
        )

    user.password = hash_password(data.new_password)

    db.commit()

    return {
        "message": "Password changed successfully"
    }

@router.put("/forgot-password")
def forgot_password(
    data: ForgotPassword,
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.email == data.email
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    user.password = hash_password(data.new_password)

    db.commit()

    return {
        "message": "Password updated successfully"
    }

@router.post("/logout")
def logout():
    return {
        "message": "Logout successful"
    }