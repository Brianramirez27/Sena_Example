from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app import models, schemas

router = APIRouter()


@router.get("/", response_model=List[schemas.BrandOut])
def get_all_brands(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Obtener todas las marcas."""
    return db.query(models.Brand).offset(skip).limit(limit).all()


@router.get("/{brand_id}", response_model=schemas.BrandOut)
def get_brand(brand_id: int, db: Session = Depends(get_db)):
    """Obtener una marca por ID."""
    brand = db.query(models.Brand).filter(models.Brand.brand_id == brand_id).first()
    if not brand:
        raise HTTPException(status_code=404, detail="Marca no encontrada")
    return brand


@router.post("/", response_model=schemas.BrandOut, status_code=status.HTTP_201_CREATED)
def create_brand(brand: schemas.BrandCreate, db: Session = Depends(get_db)):
    """Crear una nueva marca (C de CRUD)."""
    # Verificar slug único
    existing = db.query(models.Brand).filter(models.Brand.brand_slug == brand.brand_slug).first()
    if existing:
        raise HTTPException(status_code=400, detail="El slug ya existe")
    # Verificar que el status existe
    st = db.query(models.Status).filter(models.Status.status_id == brand.brand_status_id).first()
    if not st:
        raise HTTPException(status_code=400, detail="Status no encontrado")
    
    db_brand = models.Brand(**brand.model_dump())
    db.add(db_brand)
    db.commit()
    db.refresh(db_brand)
    return db_brand


@router.put("/{brand_id}", response_model=schemas.BrandOut)
def update_brand(brand_id: int, brand_data: schemas.BrandUpdate, db: Session = Depends(get_db)):
    """Actualizar una marca (U de CRUD)."""
    brand = db.query(models.Brand).filter(models.Brand.brand_id == brand_id).first()
    if not brand:
        raise HTTPException(status_code=404, detail="Marca no encontrada")
    
    update_data = brand_data.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(brand, key, value)
    
    db.commit()
    db.refresh(brand)
    return brand


@router.delete("/{brand_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_brand(brand_id: int, db: Session = Depends(get_db)):
    """Eliminar una marca (D de CRUD)."""
    brand = db.query(models.Brand).filter(models.Brand.brand_id == brand_id).first()
    if not brand:
        raise HTTPException(status_code=404, detail="Marca no encontrada")
    db.delete(brand)
    db.commit()
    return None
