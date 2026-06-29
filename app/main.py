from fastapi import FastAPI

from app.database import Base, engine

from app.models.user import User
from app.models.leave import LeaveRequest

from app.routers.auth_router import router as auth_router
from app.routers.leave_router import router as leave_router
from app.routers.admin_router import router as admin_router
from app.routers.profile_router import router as profile_router
from app.routers.dashboard_router import router as dashboard_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Leave Management System API",
    version="1.0.0"
)


app.include_router(auth_router)
app.include_router(leave_router)
app.include_router(admin_router)
app.include_router(profile_router)
app.include_router(dashboard_router)


@app.get("/")
def home():
    return {
        "message": "Leave Management Backend Running Successfully"
    }