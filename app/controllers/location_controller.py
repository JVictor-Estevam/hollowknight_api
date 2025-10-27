from sqlalchemy.orm import Session
from app.models.location import Location
from app.schemas.location import LocationCreate

# Para criar uma nova localização
def create_location(db: Session, location_data: LocationCreate):
    location = Location(**location_data.model_dump())
    db.add(location)
    db.commit
    db.refresh
    return location

# Listar todas as localizações
def get_all_locations(db: Session):
    return db.query(Location).all()

# Localização por ID
def get_location_by_id(db: Session, location_id: int):
    return db.query(Location).filter(Location.id == location_id).first()

# Atualizar uma localização 
def update_location(db:Session, location_id:int, location_data: LocationCreate):
    location = get_location_by_id(db, location_id)
    if not location:
        return None
    for key, value in location_data.model_dump().items():
        setattr(location, key, value)
    db.commit()
    db.refresh()
    return location

# Remover uma localização
def delete_location(db: Session, location_id: int):
    location = get_location_by_id(db, location_id)
    if not location:
        return None
    db.delete(location)
    db.commit()
    return location