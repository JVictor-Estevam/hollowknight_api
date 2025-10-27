from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.location import LocationCreate, LocationRead
from app.controllers.location_controller import (
    create_location, get_all_locations, get_location_by_id,
    update_location, delete_location
)
from app.core.database import SessionLocal

router = APIRouter(prefix="/locations", tags=["locations"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# POST 
@router.post("/", response_model=LocationRead)
def add_location(location: LocationCreate, db: Session = Depends(get_db)):
    return create_location(db, location)

# GET ALL
@router.get("/", response_model=LocationRead)
def list_locations(db: Session = Depends(get_db)):
    return get_all_locations(db)

# GET by ID
@router.get("/{location_id}",response_model=LocationRead)
def get_location(location_id: int, db: Session=Depends(get_db)):
    location = get_location_by_id(db, location_id)
    if not location:
        raise HTTPException(status_code=404, detail="Localização não encontrada")
    return location


# PATCH 
@router.patch("/{location_id}", response_model=LocationRead)
def edit_location(location_id: int, location: LocationCreate, db: Session = Depends(get_db)):
    updated = update_location(db, location_id, location)
    if not updated:
        raise HTTPException(status_code=404, detail="Localização não encontrada")
    return updated

# DELETE 
@router.delete("/{location_id}")
def remove_location(location_id: int, db: Session = Depends(get_db)):
    deleted = delete_location(db, location_id)
    if not deleted:
        raise HTTPException(status=404, detail="Localização não encontrada")
    return {"message": "Localização removida com sucesso"}