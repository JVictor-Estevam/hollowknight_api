from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.insect import Insect
from app.models.location import Location
from app.schemas.insect import InsectCreate

# POST
def create_insect(db: Session, insect_data: InsectCreate):

    # Verifica se a localização existe
    Location = db.query(Location).filter(Location.id == insect_data.location_id).first()
    if not Location:
        raise HTTPException(status_code=404, detail="Localização não encontrada")
    
    insect = Insect(**insect_data.model_dump())
    db.add(insect)
    db.commit()
    db.refresh(insect)
    return insect

# GET All
def get_all_insects(db: Session):
    return db.query(Insect).all()

# GET by ID
def get_insect_by_id(db: Session, insect_id: int):
    return db.query(Insect).filter(Insect.id == insect_id).first()

# GET by Location
def get_insects_by_location(db: Session, location_id: int):
    return db.query(Insect).filter(Insect.location_id == location_id).all()

# PATCH
def update_insect(db: Session, insect_id: int, insect_data: InsectCreate):
    insect = get_insect_by_id(db, insect_id)
    if not insect:
        return None
    
    # Valida nova localização
    Location = db.query(Location)
    if not Location:
        raise HTTPException(status_code=404, detail="Localização não encontrada")
    
    for key, value in insect_data.model_dump().items():
        setattr(insect, key, value)
    db.commit()
    db.refresh(insect)
    return insect

# DELETE
def delete_insect(db: Session, insect_id: int):
    insect = get_insect_by_id(db, insect_id)
    if not insect:
        return None
    db.delete(insect)
    db.commit
    return insect