from sqlalchemy.orm import Session
from typing import List, Optional, Dict, Any
from models.superficies import TypeSuperficie, Superficie
from pydantic import BaseModel
from decimal import Decimal

# Pydantic schemas
class TypeSuperficieBase(BaseModel):
    nom_fr: str
    nom_ar: Optional[str] = None
    categorie: Optional[str] = None

class TypeSuperficieCreate(TypeSuperficieBase):
    pass

class TypeSuperficie(TypeSuperficieBase):
    id: int
    
    class Config:
        from_attributes = True

class SuperficieBase(BaseModel):
    surface_sec: Optional[Decimal] = None
    surface_irrigue: Optional[Decimal] = None

class SuperficieCreate(SuperficieBase):
    recensement_id: int
    type_superficie_id: int

class Superficie(SuperficieBase):
    recensement_id: int
    type_superficie_id: int
    type_superficie: Optional[TypeSuperficie] = None
    
    class Config:
        from_attributes = True

class SuperficiesController:
    
    @staticmethod
    def get_all_type_superficies(db: Session) -> List[TypeSuperficie]:
        return db.query(TypeSuperficie).all()
    
    @staticmethod
    def get_type_superficie_by_id(db: Session, type_superficie_id: int) -> Optional[TypeSuperficie]:
        return db.query(TypeSuperficie).filter(TypeSuperficie.id == type_superficie_id).first()
    
    @staticmethod
    def get_type_superficies_by_categorie(db: Session, categorie: str) -> List[TypeSuperficie]:
        return db.query(TypeSuperficie).filter(TypeSuperficie.categorie == categorie).all()
    
    @staticmethod
    def create_type_superficie(db: Session, type_superficie: TypeSuperficieCreate) -> TypeSuperficie:
        db_type_superficie = TypeSuperficie(**type_superficie.dict())
        db.add(db_type_superficie)
        db.commit()
        db.refresh(db_type_superficie)
        return db_type_superficie
    
    @staticmethod
    def get_all_superficies(db: Session) -> List[Superficie]:
        return db.query(Superficie).all()
    
    @staticmethod
    def get_superficies_by_recensement(db: Session, recensement_id: int) -> List[Superficie]:
        return db.query(Superficie).filter(Superficie.recensement_id == recensement_id).all()
    
    @staticmethod
    def get_superficie_by_id(db: Session, recensement_id: int, type_superficie_id: int) -> Optional[Superficie]:
        return db.query(Superficie).filter(
            Superficie.recensement_id == recensement_id,
            Superficie.type_superficie_id == type_superficie_id
        ).first()
    
    @staticmethod
    def create_superficie(db: Session, superficie: SuperficieCreate) -> Superficie:
        db_superficie = Superficie(**superficie.dict())
        db.add(db_superficie)
        db.commit()
        db.refresh(db_superficie)
        return db_superficie
    
    @staticmethod
    def update_superficie(db: Session, recensement_id: int, type_superficie_id: int, superficie_data: Dict[str, Any]) -> Optional[Superficie]:
        db_superficie = db.query(Superficie).filter(
            Superficie.recensement_id == recensement_id,
            Superficie.type_superficie_id == type_superficie_id
        ).first()
        if db_superficie:
            for key, value in superficie_data.items():
                setattr(db_superficie, key, value)
            db.commit()
            db.refresh(db_superficie)
        return db_superficie
    
    @staticmethod
    def delete_superficie(db: Session, recensement_id: int, type_superficie_id: int) -> bool:
        db_superficie = db.query(Superficie).filter(
            Superficie.recensement_id == recensement_id,
            Superficie.type_superficie_id == type_superficie_id
        ).first()
        if db_superficie:
            db.delete(db_superficie)
            db.commit()
            return True
        return False
    
    @staticmethod
    def get_statistics_by_recensement(db: Session, recensement_id: int) -> Dict[str, Any]:
        superficies = db.query(Superficie).filter(Superficie.recensement_id == recensement_id).all()
        
        total_sec = sum(s.surface_sec or 0 for s in superficies)
        total_irrigue = sum(s.surface_irrigue or 0 for s in superficies)
        
        return {
            "recensement_id": recensement_id,
            "total_surface_sec": total_sec,
            "total_surface_irrigue": total_irrigue,
            "total_surface": total_sec + total_irrigue,
            "nombre_types": len(superficies)
        }
