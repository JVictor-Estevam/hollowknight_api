from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from .base import Base 
from .location import Location

class Insect(Base):
    __tablename__ = "insects"

    id = Column(Integer, primary_key=True, index=True)
    common_name = Column(String, nullable=False)
    scientific_name = Column(String)
    description = Column(String)
    rarity = Column(String, nullable=False)  
    location_id = Column(Integer, ForeignKey("locations.id", ondelete="CASCADE"))

    location = relationship("Location", back_populates="insects")
