from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from .base import Base


class Location(Base):
    __tablename__ = 'locations'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    region = Column(String, nullable=False)
    description = Column(String)

    insects = relationship("Insect", back_populates="location", cascade="all, delete-orphan")