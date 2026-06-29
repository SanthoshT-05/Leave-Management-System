import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware   # ← add this

from app.database import Base, engine
from app.models.user import User
from app.models.leave import LeaveRequest
from app.routers.auth_router import router as auth_router
from app.routers.leave_router import router as leave_router
from app.routers.admin_router import router as admin_router
from app.routers.profile_router import router as profile_router
from app.routers.dashboard_router import router as dashboard_router
from fastapi.staticfiles import StaticFiles

Base.metadata.create_all(bind=engine)

os.makedirs("uploads/profile_images", exist_ok=True)
os.makedirs("uploads/leave_documents", exist_ok=True)
app = FastAPI(title="Leave Management System API", version="1.0.0")
app.mount(
    "/uploads",
    StaticFiles(directory="uploads"),
    name="uploads"
)

# ← Add this entire block
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],           # For development. In production, set your domain here.
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(leave_router)
app.include_router(admin_router)
app.include_router(profile_router)
app.include_router(dashboard_router)

@app.get("/")
def home():
    return {"message": "Leave Management Backend Running Successfully"}