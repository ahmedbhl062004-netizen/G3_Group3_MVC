from sqlalchemy.orm import Session
from typing import List, Optional
from models.cultures import CategorieCulture, TypeCulture, Culture
from pydantic import BaseModel

# Pydantic schemas
class CategorieCultureBase(BaseModel):
    nom_fr: str
    nom_ar: Optional[str] = None

class CategorieCultureCreate(CategorieCultureBase):
    pass

class CategorieCultureResponse(CategorieCultureBase):
    id: int
    
    class Config:
        from_attributes = True

class TypeCultureBase(BaseModel):
    nom_fr: str
    nom_ar: Optional[str] = None
    categorie_culture_id: int

class TypeCultureCreate(TypeCultureBase):
    pass

class TypeCultureResponse(TypeCultureBase):
    id: int
    categorie_culture: Optional[CategorieCultureResponse] = None
    
    class Config:
        from_attributes = True

class CultureBase(BaseModel):
    superficie: float
    recensement_id: int
    type_culture_id: int

class CultureCreate(CultureBase):
    pass

class CultureResponse(CultureBase):
    id: int
    type_culture: Optional[TypeCultureResponse] = None
    
    class Config:
        from_attributes = True

class CulturesController:
    
    @staticmethod
    def get_all_categories(db: Session) -> List[CategorieCultureResponse]:
        try:
            categories = db.query(CategorieCulture).all()
            return [CategorieCultureResponse.model_validate(cat) for cat in categories]
        except Exception as e:
            print(f"Error in get_all_categories: {e}")
            return []
    
    @staticmethod
    def get_categorie_by_id(db: Session, categorie_id: int) -> Optional[CategorieCultureResponse]:
        try:
            categorie = db.query(CategorieCulture).filter(CategorieCulture.id == categorie_id).first()
            if categorie:
                return CategorieCultureResponse.model_validate(categorie)
            return None
        except Exception as e:
            print(f"Error in get_categorie_by_id: {e}")
            return None
    
    @staticmethod
    def create_categorie(db: Session, categorie: CategorieCultureCreate) -> CategorieCultureResponse:
        try:
            db_categorie = CategorieCulture(**categorie.model_dump())
            db.add(db_categorie)
            db.commit()
            db.refresh(db_categorie)
            return CategorieCultureResponse.model_validate(db_categorie)
        except Exception as e:
            print(f"Error in create_categorie: {e}")
            db.rollback()
            raise
    
    @staticmethod
    def get_all_type_cultures(db: Session) -> List[TypeCultureResponse]:
        try:
            type_cultures = db.query(TypeCulture).all()
            return [TypeCultureResponse.model_validate(tc) for tc in type_cultures]
        except Exception as e:
            print(f"Error in get_all_type_cultures: {e}")
            return []
    
    @staticmethod
    def get_type_culture_by_id(db: Session, type_culture_id: int) -> Optional[TypeCultureResponse]:
        try:
            type_culture = db.query(TypeCulture).filter(TypeCulture.id == type_culture_id).first()
            if type_culture:
                return TypeCultureResponse.model_validate(type_culture)
            return None
        except Exception as e:
            print(f"Error in get_type_culture_by_id: {e}")
            return None
    
    @staticmethod
    def create_type_culture(db: Session, type_culture: TypeCultureCreate) -> TypeCultureResponse:
        try:
            db_type_culture = TypeCulture(**type_culture.model_dump())
            db.add(db_type_culture)
            db.commit()
            db.refresh(db_type_culture)
            return TypeCultureResponse.model_validate(db_type_culture)
        except Exception as e:
            print(f"Error in create_type_culture: {e}")
            db.rollback()
            raise
    
    @staticmethod
    def get_all_cultures(db: Session) -> List[CultureResponse]:
        try:
            cultures = db.query(Culture).all()
            return [CultureResponse.model_validate(c) for c in cultures]
        except Exception as e:
            print(f"Error in get_all_cultures: {e}")
            return []
    
    @staticmethod
    def get_cultures_by_recensement(db: Session, recensement_id: int) -> List[CultureResponse]:
        try:
            cultures = db.query(Culture).filter(Culture.recensement_id == recensement_id).all()
            return [CultureResponse.model_validate(c) for c in cultures]
        except Exception as e:
            print(f"Error in get_cultures_by_recensement: {e}")
            return []
    
    @staticmethod
    def create_culture(db: Session, culture: CultureCreate) -> CultureResponse:
        try:
            db_culture = Culture(**culture.model_dump())
            db.add(db_culture)
            db.commit()
            db.refresh(db_culture)
            return CultureResponse.model_validate(db_culture)
        except Exception as e:
            print(f"Error in create_culture: {e}")
            db.rollback()
            raise
    
    @staticmethod
    def update_culture(db: Session, recensement_id: int, type_culture_id: int, culture_data: dict) -> Optional[CultureResponse]:
        try:
            db_culture = db.query(Culture).filter(
                Culture.recensement_id == recensement_id,
                Culture.type_culture_id == type_culture_id
            ).first()
            if db_culture:
                for key, value in culture_data.items():
                    setattr(db_culture, key, value)
                db.commit()
                db.refresh(db_culture)
                return CultureResponse.model_validate(db_culture)
            return None
        except Exception as e:
            print(f"Error in update_culture: {e}")
            db.rollback()
            return None
    
    @staticmethod
    def delete_culture(db: Session, recensement_id: int, type_culture_id: int) -> bool:
        try:
            db_culture = db.query(Culture).filter(
                Culture.recensement_id == recensement_id,
                Culture.type_culture_id == type_culture_id
            ).first()
            if db_culture:
                db.delete(db_culture)
                db.commit()
                return True
            return False
        except Exception as e:
            print(f"Error in delete_culture: {e}")
            db.rollback()
            return False
