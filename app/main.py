
from fastapi import FastAPI

from app.api.employee import router as employee_router


app = FastAPI(
    title="Employee Management API",
    description="REST API for Employee CRUD operations",
    version="1.0.0"
)


# Register employee API routes
app.include_router(employee_router)


@app.get("/")
def root():
    return {
        "message": "Welcome to Employee Management API"
    }


@app.get("/health")
def health_check():
    return {
        "status": "UP"
    }