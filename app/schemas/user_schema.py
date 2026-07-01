from pydantic import BaseModel, EmailStr, field_validator
import re

class UserRegister(BaseModel):
    full_name: str
    email: EmailStr
    password: str
    role: str = "employee"

    @field_validator("password")
    @classmethod
    def validate_password(cls, password):

        if len(password) < 8 or len(password) > 20:
            raise ValueError(
                "Password must be 8-20 characters long."
            )

        pattern = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&#^()_\-+=])[A-Za-z\d@$!%*?&#^()_\-+=]{8,20}$'

        if not re.match(pattern, password):
            raise ValueError(
                "Password must contain at least one uppercase letter, one lowercase letter, one number, and one special character."
            )

        return password


class UserResponse(BaseModel):
    id: int
    employee_id: str
    full_name: str
    email: EmailStr
    role: str

    class Config:
        from_attributes = True
    
class UserLogin(BaseModel):
    email: EmailStr
    password: str

class ChangePassword(BaseModel):
    old_password: str
    new_password: str
    @field_validator("new_password")
    @classmethod
    def validate_password(cls, password):

        if len(password) < 8 or len(password) > 20:
            raise ValueError(
                "Password must be 8-20 characters long."
            )

        pattern = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&#^()_\-+=])[A-Za-z\d@$!%*?&#^()_\-+=]{8,20}$'

        if not re.match(pattern, password):
            raise ValueError(
                "Password must contain uppercase, lowercase, number and special character."
            )

        return password

class ForgotPassword(BaseModel):
    email: EmailStr
    new_password: str
    @field_validator("new_password")
    @classmethod
    def validate_password(cls, password):

        if len(password) < 8 or len(password) > 20:
            raise ValueError(
                "Password must be 8-20 characters long."
            )

        pattern = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@$!%*?&#^()_\-+=])[A-Za-z\d@$!%*?&#^()_\-+=]{8,20}$'

        if not re.match(pattern, password):
            raise ValueError(
                "Password must contain uppercase, lowercase, number and special character."
            )

        return password