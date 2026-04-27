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

class TypeArbreResponse(TypeArbreBase):
    id: int
    
    class Config:
        from_attributes = True

class ArbreBase(BaseModel):
    nombre: int

class ArbreCreate(ArbreBase):
    recensement_id: int
    type_arbre_id: int

class ArbreResponse(ArbreBase):
    recensement_id: int
    type_arbre_id: int
    type_arbre: Optional[TypeArbreResponse] = None
    
    class Config:
        from_attributes = True

class ArbresController:
    
    @staticmethod
    def get_all_type_arbres(db: Session) -> List[TypeArbreResponse]:
        try:
            type_arbres = db.query(TypeArbre).all()
            return [TypeArbreResponse.model_validate(ta) for ta in type_arbres]
        except Exception as e:
            print(f"Error in get_all_type_arbres: {e}")
            return []
    
    @staticmethod
    def get_type_arbre_by_id(db: Session, type_arbre_id: int) -> Optional[TypeArbreResponse]:
        try:
            type_arbre = db.query(TypeArbre).filter(TypeArbre.id == type_arbre_id).first()
            if type_arbre:
                return TypeArbreResponse.model_validate(type_arbre)
            return None
        except Exception as e:
            print(f"Error in get_type_arbre_by_id: {e}")
            return None
    
    @staticmethod
    def create_type_arbre(db: Session, type_arbre: TypeArbreCreate) -> TypeArbreResponse:
        try:
            db_type_arbre = TypeArbre(**type_arbre.model_dump())
            db.add(db_type_arbre)
            db.commit()
            db.refresh(db_type_arbre)
            return TypeArbreResponse.model_validate(db_type_arbre)
        except Exception as e:
            print(f"Error in create_type_arbre: {e}")
            db.rollback()
            raise
    
    @staticmethod
    def get_all_arbres(db: Session) -> List[ArbreResponse]:
        try:
            arbres = db.query(Arbre).all()
            return [ArbreResponse.model_validate(arbre) for arbre in arbres]
        except Exception as e:
            print(f"Error in get_all_arbres: {e}")
            return []
    
    @staticmethod
    def get_arbres_by_recensement(db: Session, recensement_id: int) -> List[ArbreResponse]:
        try:
            arbres = db.query(Arbre).filter(Arbre.recensement_id == recensement_id).all()
            return [ArbreResponse.model_validate(arbre) for arbre in arbres]
        except Exception as e:
            print(f"Error in get_arbres_by_recensement: {e}")
            return []
    
    @staticmethod
    def get_arbre_by_id(db: Session, recensement_id: int, type_arbre_id: int) -> Optional[ArbreResponse]:
        try:
            arbre = db.query(Arbre).filter(
                Arbre.recensement_id == recensement_id,
                Arbre.type_arbre_id == type_arbre_id
            ).first()
            if arbre:
                return ArbreResponse.model_validate(arbre)
            return None
        except Exception as e:
            print(f"Error in get_arbre_by_id: {e}")
            return None
    
    @staticmethod
    def create_arbre(db: Session, arbre: ArbreCreate) -> ArbreResponse:
        try:
            db_arbre = Arbre(**arbre.model_dump())
            db.add(db_arbre)
            db.commit()
            db.refresh(db_arbre)
            return ArbreResponse.model_validate(db_arbre)
        except Exception as e:
            print(f"Error in create_arbre: {e}")
            db.rollback()
            raise
    
    @staticmethod
    def update_arbre(db: Session, recensement_id: int, type_arbre_id: int, arbre_data: Dict[str, Any]) -> Optional[ArbreResponse]:
        try:
            db_arbre = db.query(Arbre).filter(
                Arbre.recensement_id == recensement_id,
                Arbre.type_arbre_id == type_arbre_id
            ).first()
            if db_arbre:
                for key, value in arbre_data.items():
                    setattr(db_arbre, key, value)
                db.commit()
                db.refresh(db_arbre)
                return ArbreResponse.model_validate(db_arbre)
            return None
        except Exception as e:
            print(f"Error in update_arbre: {e}")
            db.rollback()
            return None
    
    @staticmethod
    def delete_arbre(db: Session, recensement_id: int, type_arbre_id: int) -> bool:
        try:
            db_arbre = db.query(Arbre).filter(
                Arbre.recensement_id == recensement_id,
                Arbre.type_arbre_id == type_arbre_id
            ).first()
            if db_arbre:
                db.delete(db_arbre)
                db.commit()
                return True
            return False
        except Exception as e:
            print(f"Error in delete_arbre: {e}")
            db.rollback()
            return False
