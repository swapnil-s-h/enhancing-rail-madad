from fastapi import FastAPI
from app.routers import complaints, admin
from fastapi.middleware.cors import CORSMiddleware
from app.routers import users
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="Railway Complaint Management")

app.mount("/uploaded_files", StaticFiles(directory="uploaded_files"), name="uploaded_files")

app.include_router(complaints.router, prefix="/complaints", tags=["Complaints"])
app.include_router(admin.router, prefix="/admin", tags=["Admin"])
app.include_router(users.router, prefix="/user", tags=["User"])

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)