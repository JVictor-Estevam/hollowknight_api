from pydantic import BaseModel

class LocationRead(BaseModel):
    id: int
    name: str
    region: str
    description: str | None

    class Config:
        orm_mode = True

class LocationCreate(BaseModel):
    name: str
    region: str
    description: str | None