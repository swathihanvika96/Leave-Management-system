from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from schemas import LeaveCreate
import crud

router = APIRouter(prefix="/leaves", tags=["Leaves"])


@router.post("/")
def apply_leave(
        leave: LeaveCreate,
        db: Session = Depends(get_db)
):
    return crud.apply_leave(db, leave)


@router.get("/")
def get_leaves(db: Session = Depends(get_db)):
    return crud.get_leaves(db)


@router.put("/{leave_id}/approve")
def approve_leave(
        leave_id: int,
        db: Session = Depends(get_db)
):
    return crud.approve_leave(db, leave_id)


@router.put("/{leave_id}/reject")
def reject_leave(
        leave_id: int,
        db: Session = Depends(get_db)
):
    return crud.reject_leave(db, leave_id)