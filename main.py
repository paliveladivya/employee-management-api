
from fastapi import FastAPI

from database.connection import engine, Base
from models.employee import Employee
from routes.employees import router as employee_router

# Create database tables
Base.metadata.create_all(bind=engine)

# Initialize FastAPI
app = FastAPI(
    title="Employee Management API",
    description="Backend API for managing employee records",
    version="1.0.0"
)

# Register employee routes
app.include_router(
    employee_router,
    prefix="/employees",
    tags=["Employees"]
)


@app.get("/")
def home():
    return {
        "message": "Employee Management API is running"
    }
