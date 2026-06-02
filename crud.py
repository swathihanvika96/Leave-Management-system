from fastapi import HTTPException
from models import Employee, Leave


# Employee CRUD

def create_employee(db, employee):
    db_employee = Employee(**employee.dict())
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    return db_employee


def get_employees(db):
    return db.query(Employee).all()


def get_employee(db, emp_id):
    employee = db.query(Employee).filter(Employee.id == emp_id).first()

    if not employee:
        raise HTTPException(status_code=404,
                            detail="Employee not found")

    return employee


def update_employee(db, emp_id, employee_data):
    employee = get_employee(db, emp_id)

    for key, value in employee_data.dict().items():
        setattr(employee, key, value)

    db.commit()
    db.refresh(employee)

    return employee


def delete_employee(db, emp_id):
    employee = get_employee(db, emp_id)

    db.delete(employee)
    db.commit()

    return {"message": "Employee deleted"}


# Leave CRUD

def apply_leave(db, leave):

    employee = db.query(Employee).filter(
        Employee.id == leave.employee_id
    ).first()

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    if leave.end_date < leave.start_date:
        raise HTTPException(
            status_code=400,
            detail="End date cannot be before start date"
        )

    overlap = db.query(Leave).filter(
        Leave.employee_id == leave.employee_id,
        Leave.start_date <= leave.end_date,
        Leave.end_date >= leave.start_date
    ).first()

    if overlap:
        raise HTTPException(
            status_code=400,
            detail="Overlapping leave request exists"
        )

    db_leave = Leave(**leave.dict())

    db.add(db_leave)
    db.commit()
    db.refresh(db_leave)

    return db_leave


def get_leaves(db):
    return db.query(Leave).all()


def approve_leave(db, leave_id):

    leave = db.query(Leave).filter(
        Leave.id == leave_id
    ).first()

    if not leave:
        raise HTTPException(
            status_code=404,
            detail="Leave not found"
        )

    leave.status = "Approved"

    db.commit()
    db.refresh(leave)

    return leave


def reject_leave(db, leave_id):

    leave = db.query(Leave).filter(
        Leave.id == leave_id
    ).first()

    if not leave:
        raise HTTPException(
            status_code=404,
            detail="Leave not found"
        )

    leave.status = "Rejected"

    db.commit()
    db.refresh(leave)

    return leave