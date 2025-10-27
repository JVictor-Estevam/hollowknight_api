from pydantic import BaseModel
from typing import Optional

class InsectRead(BaseModel):
    id: int
    common_name: str
    scientific_name: str | None
    description: str | None
    rarity: str
    location_id: int

    class Config:
        orm_mode = True

class InsectCreate(BaseModel):
    common_name: str
    scientific_name: Optional[str] = None
    description: Optional[str] = None
    rarity: str
    location_id: int
