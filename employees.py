from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from schemas import EmployeeCreate
import crud

router = APIRouter(prefix="/employees", tags=["Employees"])


@router.post("/")
def create_employee(
        employee: EmployeeCreate,
        db: Session = Depends(get_db)
):
    return crud.create_employee(db, employee)


@router.get("/")
def get_employees(db: Session = Depends(get_db)):
    return crud.get_employees(db)


@router.get("/{emp_id}")
def get_employee(
        emp_id: int,
        db: Session = Depends(get_db)
):
    return crud.get_employee(db, emp_id)


@router.put("/{emp_id}")
def update_employee(
        emp_id: int,
        employee: EmployeeCreate,
        db: Session = Depends(get_db)
):
    return crud.update_employee(
        db,
        emp_id,
        employee
    )


@router.delete("/{emp_id}")
def delete_employee(
        emp_id: int,
        db: Session = Depends(get_db)
):
    return crud.delete_employee(db, emp_id)