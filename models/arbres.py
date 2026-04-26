from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from config.database import Base

class TypeArbre(Base):
    __tablename__ = "type_arbre"
    
    id = Column(Integer, primary_key=True, index=True)
    nom_fr = Column(String(150), nullable=False)
    nom_ar = Column(String(150))
    
    # Relationship
    arbres = relationship("Arbre", back_populates="type_arbre")

class Arbre(Base):
    __tablename__ = "arbres"
    
    recensement_id = Column(Integer, ForeignKey("recensements.id"), primary_key=True)
    type_arbre_id = Column(Integer, ForeignKey("type_arbre.id"), primary_key=True)
    nombre = Column(Integer)
    
    # Relationships
    type_arbre = relationship("TypeArbre", back_populates="arbres")
    recensement = relationship("Recensement", back_populates="arbres")
