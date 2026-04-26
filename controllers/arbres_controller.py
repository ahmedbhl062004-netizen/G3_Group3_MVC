from sqlalchemy.orm import Session
from typing import List, Optional, Dict, Any
from models.arbres import TypeArbre, Arbre
from pydantic import BaseModel

# Pydantic schemas
class TypeArbreBase(BaseModel):
    nom_fr: str
    nom_ar: Optional[str] = None

class TypeArbreCreate(TypeArbreBase):
    pass

class TypeArbre(TypeArbreBase):
    id: int
    
    class Config:
        from_attributes = True

class ArbreBase(BaseModel):
    nombre: int

class ArbreCreate(ArbreBase):
    recensement_id: int
    type_arbre_id: int

class Arbre(ArbreBase):
    recensement_id: int
    type_arbre_id: int
    type_arbre: Optional[TypeArbre] = None
    
    class Config:
        from_attributes = True

class ArbresController:
    
    @staticmethod
    def get_all_type_arbres(db: Session) -> List[TypeArbre]:
        return db.query(TypeArbre).all()
    
    @staticmethod
    def get_type_arbre_by_id(db: Session, type_arbre_id: int) -> Optional[TypeArbre]:
        return db.query(TypeArbre).filter(TypeArbre.id == type_arbre_id).first()
    
    @staticmethod
    def create_type_arbre(db: Session, type_arbre: TypeArbreCreate) -> TypeArbre:
        db_type_arbre = TypeArbre(**type_arbre.dict())
        db.add(db_type_arbre)
        db.commit()
        db.refresh(db_type_arbre)
        return db_type_arbre
    
    @staticmethod
    def get_all_arbres(db: Session) -> List[Arbre]:
        return db.query(Arbre).all()
    
    @staticmethod
    def get_arbres_by_recensement(db: Session, recensement_id: int) -> List[Arbre]:
        return db.query(Arbre).filter(Arbre.recensement_id == recensement_id).all()
    
    @staticmethod
    def get_arbre_by_id(db: Session, recensement_id: int, type_arbre_id: int) -> Optional[Arbre]:
        return db.query(Arbre).filter(
            Arbre.recensement_id == recensement_id,
            Arbre.type_arbre_id == type_arbre_id
        ).first()
    
    @staticmethod
    def create_arbre(db: Session, arbre: ArbreCreate) -> Arbre:
        db_arbre = Arbre(**arbre.dict())
        db.add(db_arbre)
        db.commit()
        db.refresh(db_arbre)
        return db_arbre
    
    @staticmethod
    def update_arbre(db: Session, recensement_id: int, type_arbre_id: int, arbre_data: Dict[str, Any]) -> Optional[Arbre]:
        db_arbre = db.query(Arbre).filter(
            Arbre.recensement_id == recensement_id,
            Arbre.type_arbre_id == type_arbre_id
        ).first()
        if db_arbre:
            for key, value in arbre_data.items():
                setattr(db_arbre, key, value)
            db.commit()
            db.refresh(db_arbre)
        return db_arbre
    
    @staticmethod
    def delete_arbre(db: Session, recensement_id: int, type_arbre_id: int) -> bool:
        db_arbre = db.query(Arbre).filter(
            Arbre.recensement_id == recensement_id,
            Arbre.type_arbre_id == type_arbre_id
        ).first()
        if db_arbre:
            db.delete(db_arbre)
            db.commit()
            return True
        return False
