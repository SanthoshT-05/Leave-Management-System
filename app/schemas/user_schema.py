from pydantic import BaseModel, EmailStr


class UserRegister(BaseModel):
    employee_id: str
    full_name: str
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    employee_id: str
    full_name: str
    email: EmailStr
    role: str

    class Config:
        from_attributes = True   # ← change this
    
class UserLogin(BaseModel):
    email: EmailStr
    password: str

class ChangePassword(BaseModel):
    old_password: str
    new_password: str

class ForgotPassword(BaseModel):
    email: EmailStr
    new_password: str