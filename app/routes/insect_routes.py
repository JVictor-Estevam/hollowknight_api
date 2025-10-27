from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.insect import InsectCreate, InsectRead
from app.controllers.insect_controller import (
    create_insect, get_all_insects, get_insect_by_id,
    update_insect, delete_insect, get_insects_by_location
)
from app.core.database import SessionLocal

router = APIRouter(prefix="/insects", tags=["insects"])

# Depêndencia para sessão com o banco
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# POST
@router.post("/", response_model=InsectRead)
def add_insect(insect: InsectCreate, db: Session = Depends(get_db)):
    return create_insect(db, insect)

# GET Alll
@router.get("/", response_model=list[InsectRead])
def get_insect(db: Session = Depends(get_db)):
    return get_all_insects(db)

# GET by ID
@router.get("/{insect_id}", response_model=InsectRead)
def get_insect(insect_id: int, db: Session = Depends(get_db)):
    insect = get_insect_by_id(db, insect_id)
    if not insect:
        raise HTTPException(status_code=404, detail="Inseto não encontrado")
    return insect

# GET by Location
@router.get("/location/{location_id}", response_model=list[InsectRead])
def get_insects_in_location(location_id: int, db: Session = Depends(get_db)):
    return get_insects_by_location(db, location_id)

# PATCH
@router.patch("/{insect_id}", response_model=InsectRead)
def edit_insect(insect_id: int, insect: InsectCreate, db: Session = Depends(get_db)):
    updated = update_insect(db, insect_id, insect)
    if not updated:
        raise HTTPException(status_code=404, detail="Inseto não encontrado")
    return updated

# DELETE
@router.delete("/{insect_id}")
def remove_insect(insect_id: int, db: Session = Depends(get_db)):
    deleted = delete_insect(db, insect_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Inseto não encontrado")
    return {"message": "Inseto removido com sucesso"}