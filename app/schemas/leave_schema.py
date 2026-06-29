from pydantic import BaseModel
from datetime import date


class LeaveCreate(BaseModel):
    leave_type: str
    start_date: date
    end_date: date
    reason: str


class LeaveResponse(BaseModel):
    id: int
    employee_id: str
    leave_type: str
    start_date: date
    end_date: date
    reason: str
    status: str

    class Config:
        from_attributes = True   # ← change this

class LeaveUpdate(BaseModel):
    leave_type: str
    start_date: date
    end_date: date
    reason: str