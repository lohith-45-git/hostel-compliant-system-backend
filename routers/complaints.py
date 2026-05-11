from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database import get_db

from models.complaint import Complaint

from schemas.complaint import ComplaintCreate

router = APIRouter()


@router.post("/complaint")
def create_complaint(
    data: ComplaintCreate,
    db: Session = Depends(get_db)
):
    complaint = Complaint(**data.dict())

    db.add(complaint)

    db.commit()

    db.refresh(complaint)

    return {
        "msg": "Complaint created successfully"
    }


@router.get("/complaints")
def get_complaints(db: Session = Depends(get_db)):
    return db.query(Complaint).all()


@router.put("/resolve/{id}")
def resolve_complaint(
    id: int,
    db: Session = Depends(get_db)
):
    complaint = (
        db.query(Complaint)
        .filter(Complaint.id == id)
        .first()
    )

    if not complaint:
        raise HTTPException(
            status_code=404,
            detail="Complaint not found"
        )

    complaint.status = "Resolved"

    db.commit()

    return {
        "msg": "Complaint resolved"
    }


@router.delete("/complaint/{id}")
def delete_complaint(
    id: int,
    db: Session = Depends(get_db)
):
    complaint = (
        db.query(Complaint)
        .filter(Complaint.id == id)
        .first()
    )

    if not complaint:
        raise HTTPException(
            status_code=404,
            detail="Complaint not found"
        )

    db.delete(complaint)

    db.commit()

    return {
        "msg": "Complaint deleted"
    }