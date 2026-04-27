from sqlalchemy import Column, Integer, String, ForeignKey, DECIMAL
from sqlalchemy.orm import relationship
from config.database import Base

class CategorieCulture(Base):
    __tablename__ = "categorie_culture"
    
    id = Column(Integer, primary_key=True, index=True)
    nom_fr = Column(String(150), nullable=False)
    nom_ar = Column(String(150))
    
    # Relationship
    type_cultures = relationship("TypeCulture", back_populates="categorie")

class TypeCulture(Base):
    __tablename__ = "type_culture"
    
    id = Column(Integer, primary_key=True, index=True)
    categorie_culture_id = Column(Integer, ForeignKey("categorie_culture.id"), nullable=False)
    nom_fr = Column(String(150), nullable=False)
    nom_ar = Column(String(150))
    
    # Relationships
    categorie = relationship("CategorieCulture", back_populates="type_cultures")
    cultures = relationship("Culture", back_populates="type_culture")

class Culture(Base):
    __tablename__ = "cultures"
    
    recensement_id = Column(Integer, ForeignKey("recensements.id"), primary_key=True)
    type_culture_id = Column(Integer, ForeignKey("type_culture.id"), primary_key=True)
    surface_sec = Column(DECIMAL(12, 2))
    surface_irrigue = Column(DECIMAL(12, 2))
    surface_intercalaire = Column(DECIMAL(12, 2))
    
    # Relationships
    type_culture = relationship("TypeCulture", back_populates="cultures")
    recensement = relationship("Recensement", back_populates="cultures")
