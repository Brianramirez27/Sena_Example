from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app import models, schemas

router = APIRouter()


@router.get("/", response_model=List[schemas.StatusOut])
def get_all_status(db: Session = Depends(get_db)):
    return db.query(models.Status).all()


@router.post("/", response_model=schemas.StatusOut, status_code=status.HTTP_201_CREATED)
def create_status(status_data: schemas.StatusCreate, db: Session = Depends(get_db)):
    db_status = models.Status(**status_data.model_dump())
    db.add(db_status)
    db.commit()
    db.refresh(db_status)
    return db_status


@router.delete("/{status_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_status(status_id: int, db: Session = Depends(get_db)):
    st = db.query(models.Status).filter(models.Status.status_id == status_id).first()
    if not st:
        raise HTTPException(status_code=404, detail="Status no encontrado")
    db.delete(st)
    db.commit()
    return None
