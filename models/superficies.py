from sqlalchemy import Column, Integer, String, ForeignKey, DECIMAL
from sqlalchemy.orm import relationship
from config.database import Base

class TypeSuperficie(Base):
    __tablename__ = "type_superficie"
    
    id = Column(Integer, primary_key=True, index=True)
    nom_fr = Column(String(150), nullable=False)
    nom_ar = Column(String(150))
    categorie = Column(String(50))
    
    # Relationship
    superficies = relationship("Superficie", back_populates="type_superficie")

class Superficie(Base):
    __tablename__ = "superficies"
    
    recensement_id = Column(Integer, ForeignKey("recensements.id"), primary_key=True)
    type_superficie_id = Column(Integer, ForeignKey("type_superficie.id"), primary_key=True)
    surface_sec = Column(DECIMAL(12, 2))
    surface_irrigue = Column(DECIMAL(12, 2))
    
    # Relationships
    type_superficie = relationship("TypeSuperficie", back_populates="superficies")
    recensement = relationship("Recensement", back_populates="superficies")
