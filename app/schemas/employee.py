from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, EmailStr, Field


# Used when creating an employee
class EmployeeCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    department: str | None = Field(default=None, max_length=100)
    salary: Decimal | None = Field(default=None, ge=0)


# Used when returning employee details
class EmployeeResponse(BaseModel):
    id: int
    name: str
    email: str
    department: str | None
    salary: Decimal | None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

# Used when updating an employee
class EmployeeUpdate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    department: str | None = Field(default=None, max_length=100)
    salary: Decimal | None = Field(default=None, ge=0)
