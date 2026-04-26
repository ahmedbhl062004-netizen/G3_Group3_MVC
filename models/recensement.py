from sqlalchemy import Column, Integer, String, ForeignKey, Date
from sqlalchemy.orm import relationship
from config.database import Base

class Recensement(Base):
    __tablename__ = "recensements"
    
    id = Column(Integer, primary_key=True, index=True)
    campagne_id = Column(Integer, ForeignKey("recensement_campagne.id"), nullable=False)
    exploitation_id = Column(Integer, ForeignKey("exploitations.id"), nullable=False)
    recenseur_id = Column(Integer, ForeignKey("users.id"))
    controleur_id = Column(Integer, ForeignKey("users.id"))
    date_recensement = Column(Date)
    date_controle = Column(Date)
    status_id = Column(Integer, ForeignKey("recensement_status.id"))
    
    # Relationships
    cultures = relationship("Culture", back_populates="recensement")
    arbres = relationship("Arbre", back_populates="recensement")
    superficies = relationship("Superficie", back_populates="recensement")
