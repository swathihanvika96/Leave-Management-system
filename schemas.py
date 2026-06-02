from pydantic import BaseModel
from datetime import date


class EmployeeCreate(BaseModel):
    name: str
    email: str
    department: str
    designation: str


class EmployeeResponse(EmployeeCreate):
    id: int

    class Config:
        from_attributes = True


class LeaveCreate(BaseModel):
    employee_id: int
    leave_type: str
    start_date: date
    end_date: date
    reason: str


class LeaveResponse(LeaveCreate):
    id: int
    status: str

    class Config:
        from_attributes = True