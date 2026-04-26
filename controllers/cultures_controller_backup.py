from sqlalchemy.orm import Session
from typing import List, Optional, Dict, Any
from models.cultures import CategorieCulture, TypeCulture, Culture
from pydantic import BaseModel
from decimal import Decimal

# Pydantic schemas
class CategorieCultureBase(BaseModel):
    nom_fr: str
    nom_ar: Optional[str] = None

class CategorieCultureCreate(CategorieCultureBase):
    pass

class CategorieCulture(CategorieCultureBase):
    id: int
    
    class Config:
        from_attributes = True

class TypeCultureBase(BaseModel):
    nom_fr: str
    nom_ar: Optional[str] = None
    categorie_id: int

class TypeCultureCreate(TypeCultureBase):
    pass

class TypeCulture(TypeCultureBase):
    id: int
    categorie: Optional[CategorieCulture] = None
    
    class Config:
        from_attributes = True

class CultureBase(BaseModel):
    surface_sec: Optional[Decimal] = None
    surface_irrigue: Optional[Decimal] = None
    surface_intercalaire: Optional[Decimal] = None

class CultureCreate(CultureBase):
    recensement_id: int
    type_culture_id: int

class Culture(CultureBase):
    recensement_id: int
    type_culture_id: int
    type_culture: Optional[TypeCulture] = None
    
    class Config:
        from_attributes = True

class CulturesController:
    
    @staticmethod
    def get_all_categories(db: Session) -> List[CategorieCulture]:
        return db.query(CategorieCulture).all()
    
    @staticmethod
    def get_category_by_id(db: Session, category_id: int) -> Optional[CategorieCulture]:
        return db.query(CategorieCulture).filter(CategorieCulture.id == category_id).first()
    
    @staticmethod
    def create_category(db: Session, category: CategorieCultureCreate) -> CategorieCulture:
        db_category = CategorieCulture(**category.dict())
        db.add(db_category)
        db.commit()
        db.refresh(db_category)
        return db_category
    
    @staticmethod
    def get_all_type_cultures(db: Session) -> List[TypeCulture]:
        return db.query(TypeCulture).all()
    
    @staticmethod
    def get_type_culture_by_id(db: Session, type_culture_id: int) -> Optional[TypeCulture]:
        return db.query(TypeCulture).filter(TypeCulture.id == type_culture_id).first()
    
    @staticmethod
    def get_type_cultures_by_category(db: Session, category_id: int) -> List[TypeCulture]:
        return db.query(TypeCulture).filter(TypeCulture.categorie_id == category_id).all()
    
    @staticmethod
    def create_type_culture(db: Session, type_culture: TypeCultureCreate) -> TypeCulture:
        db_type_culture = TypeCulture(**type_culture.dict())
        db.add(db_type_culture)
        db.commit()
        db.refresh(db_type_culture)
        return db_type_culture
    
    @staticmethod
    def get_all_cultures(db: Session) -> List[Culture]:
        return db.query(Culture).all()
    
    @staticmethod
    def get_cultures_by_recensement(db: Session, recensement_id: int) -> List[Culture]:
        return db.query(Culture).filter(Culture.recensement_id == recensement_id).all()
    
    @staticmethod
    def get_culture_by_id(db: Session, recensement_id: int, type_culture_id: int) -> Optional[Culture]:
        return db.query(Culture).filter(
            Culture.recensement_id == recensement_id,
            Culture.type_culture_id == type_culture_id
        ).first()
    
    @staticmethod
    def create_culture(db: Session, culture: CultureCreate) -> Culture:
        db_culture = Culture(**culture.dict())
        db.add(db_culture)
        db.commit()
        db.refresh(db_culture)
        return db_culture
    
    @staticmethod
    def update_culture(db: Session, recensement_id: int, type_culture_id: int, culture_data: Dict[str, Any]) -> Optional[Culture]:
        db_culture = db.query(Culture).filter(
            Culture.recensement_id == recensement_id,
            Culture.type_culture_id == type_culture_id
        ).first()
        if db_culture:
            for key, value in culture_data.items():
                setattr(db_culture, key, value)
            db.commit()
            db.refresh(db_culture)
        return db_culture
    
    @staticmethod
    def delete_culture(db: Session, recensement_id: int, type_culture_id: int) -> bool:
        db_culture = db.query(Culture).filter(
            Culture.recensement_id == recensement_id,
            Culture.type_culture_id == type_culture_id
        ).first()
        if db_culture:
            db.delete(db_culture)
            db.commit()
            return True
        return False
