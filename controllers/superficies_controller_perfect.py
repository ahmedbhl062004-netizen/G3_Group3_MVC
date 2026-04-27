from sqlalchemy.orm import Session
from typing import List, Optional
from models.superficies import TypeSuperficie, Superficie
from pydantic import BaseModel

# Pydantic schemas
class TypeSuperficieBase(BaseModel):
    nom_fr: str
    nom_ar: Optional[str] = None

class TypeSuperficieCreate(TypeSuperficieBase):
    pass

class TypeSuperficieResponse(TypeSuperficieBase):
    id: int
    
    class Config:
        from_attributes = True

class SuperficieBase(BaseModel):
    surface_sec: float
    surface_irrigue: float
    recensement_id: int
    type_superficie_id: int

class SuperficieCreate(SuperficieBase):
    pass

class SuperficieResponse(SuperficieBase):
    id: int
    type_superficie: Optional[TypeSuperficieResponse] = None
    
    class Config:
        from_attributes = True

class SuperficiesController:
    
    @staticmethod
    def get_all_type_superficies(db: Session) -> List[TypeSuperficieResponse]:
        try:
            type_superficies = db.query(TypeSuperficie).all()
            return [TypeSuperficieResponse.model_validate(ts) for ts in type_superficies]
        except Exception as e:
            print(f"Error in get_all_type_superficies: {e}")
            return []
    
    @staticmethod
    def get_type_superficie_by_id(db: Session, type_superficie_id: int) -> Optional[TypeSuperficieResponse]:
        try:
            type_superficie = db.query(TypeSuperficie).filter(TypeSuperficie.id == type_superficie_id).first()
            if type_superficie:
                return TypeSuperficieResponse.model_validate(type_superficie)
            return None
        except Exception as e:
            print(f"Error in get_type_superficie_by_id: {e}")
            return None
    
    @staticmethod
    def create_type_superficie(db: Session, type_superficie: TypeSuperficieCreate) -> TypeSuperficieResponse:
        try:
            db_type_superficie = TypeSuperficie(**type_superficie.model_dump())
            db.add(db_type_superficie)
            db.commit()
            db.refresh(db_type_superficie)
            return TypeSuperficieResponse.model_validate(db_type_superficie)
        except Exception as e:
            print(f"Error in create_type_superficie: {e}")
            db.rollback()
            raise
    
    @staticmethod
    def get_all_superficies(db: Session) -> List[SuperficieResponse]:
        try:
            superficies = db.query(Superficie).all()
            return [SuperficieResponse.model_validate(s) for s in superficies]
        except Exception as e:
            print(f"Error in get_all_superficies: {e}")
            return []
    
    @staticmethod
    def get_superficies_by_recensement(db: Session, recensement_id: int) -> List[SuperficieResponse]:
        try:
            superficies = db.query(Superficie).filter(Superficie.recensement_id == recensement_id).all()
            return [SuperficieResponse.model_validate(s) for s in superficies]
        except Exception as e:
            print(f"Error in get_superficies_by_recensement: {e}")
            return []
    
    @staticmethod
    def create_superficie(db: Session, superficie: SuperficieCreate) -> SuperficieResponse:
        try:
            db_superficie = Superficie(**superficie.model_dump())
            db.add(db_superficie)
            db.commit()
            db.refresh(db_superficie)
            return SuperficieResponse.model_validate(db_superficie)
        except Exception as e:
            print(f"Error in create_superficie: {e}")
            db.rollback()
            raise
    
    @staticmethod
    def update_superficie(db: Session, recensement_id: int, type_superficie_id: int, superficie_data: dict) -> Optional[SuperficieResponse]:
        try:
            db_superficie = db.query(Superficie).filter(
                Superficie.recensement_id == recensement_id,
                Superficie.type_superficie_id == type_superficie_id
            ).first()
            if db_superficie:
                for key, value in superficie_data.items():
                    setattr(db_superficie, key, value)
                db.commit()
                db.refresh(db_superficie)
                return SuperficieResponse.model_validate(db_superficie)
            return None
        except Exception as e:
            print(f"Error in update_superficie: {e}")
            db.rollback()
            return None
    
    @staticmethod
    def delete_superficie(db: Session, recensement_id: int, type_superficie_id: int) -> bool:
        try:
            db_superficie = db.query(Superficie).filter(
                Superficie.recensement_id == recensement_id,
                Superficie.type_superficie_id == type_superficie_id
            ).first()
            if db_superficie:
                db.delete(db_superficie)
                db.commit()
                return True
            return False
        except Exception as e:
            print(f"Error in delete_superficie: {e}")
            db.rollback()
            return False
