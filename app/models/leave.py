from sqlalchemy import Column, Integer, String, Date, DateTime, ForeignKey
from datetime import datetime

from app.database import Base


class LeaveRequest(Base):
    __tablename__ = "leave_requests"

    id = Column(Integer, primary_key=True, index=True)

    employee_id = Column(String(20), nullable=False)

    leave_type = Column(String(50), nullable=False)

    start_date = Column(Date, nullable=False)

    end_date = Column(Date, nullable=False)

    reason = Column(String(500), nullable=False)

    attachment = Column(String(255), nullable=True)

    status = Column(String(20), default="Pending")

    admin_remark = Column(String(500), nullable=True)

    created_at = Column(DateTime, default=datetime.utcnow)

    support_document = Column(String(255), nullable=True)