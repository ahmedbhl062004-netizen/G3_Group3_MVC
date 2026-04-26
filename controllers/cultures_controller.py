from sqlalchemy.orm import Session
from typing import List, Optional, Dict, Any
from models.cultures import CategorieCulture as CategorieCultureModel, TypeCulture as TypeCultureModel, Culture as CultureModel
from pydantic import BaseModel
from decimal import Decimal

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
    categorie_id: int

class TypeCultureCreate(TypeCultureBase):
    pass

class TypeCultureResponse(TypeCultureBase):
    id: int
    categorie: Optional[CategorieCultureResponse] = None
    
    class Config:
        from_attributes = True

class CultureBase(BaseModel):
    surface_sec: Optional[Decimal] = None
    surface_irrigue: Optional[Decimal] = None
    surface_intercalaire: Optional[Decimal] = None

class CultureCreate(CultureBase):
    recensement_id: int
    type_culture_id: int

class CultureResponse(CultureBase):
    recensement_id: int
    type_culture_id: int
    type_culture: Optional[TypeCultureResponse] = None
    
    class Config:
        from_attributes = True

class CulturesController:
    
    @staticmethod
    def get_all_categories(db: Session) -> List[CategorieCultureResponse]:
        categories = db.query(CategorieCultureModel).all()
        return [CategorieCultureResponse.from_orm(cat) for cat in categories]
    
    @staticmethod
    def get_category_by_id(db: Session, category_id: int) -> Optional[CategorieCultureResponse]:
        category = db.query(CategorieCultureModel).filter(CategorieCultureModel.id == category_id).first()
        if category:
            return CategorieCultureResponse.from_orm(category)
        return None
    
    @staticmethod
    def create_category(db: Session, category: CategorieCultureCreate) -> CategorieCultureResponse:
        db_category = CategorieCultureModel(**category.dict())
        db.add(db_category)
        db.commit()
        db.refresh(db_category)
        return CategorieCultureResponse.from_orm(db_category)
    
    @staticmethod
    def get_all_type_cultures(db: Session) -> List[TypeCultureResponse]:
        type_cultures = db.query(TypeCultureModel).all()
        return [TypeCultureResponse.from_orm(type_culture) for type_culture in type_cultures]
    
    @staticmethod
    def get_type_culture_by_id(db: Session, type_culture_id: int) -> Optional[TypeCultureResponse]:
        type_culture = db.query(TypeCultureModel).filter(TypeCultureModel.id == type_culture_id).first()
        if type_culture:
            return TypeCultureResponse.from_orm(type_culture)
        return None
    
    @staticmethod
    def get_type_cultures_by_category(db: Session, category_id: int) -> List[TypeCultureResponse]:
        type_cultures = db.query(TypeCultureModel).filter(TypeCultureModel.categorie_id == category_id).all()
        return [TypeCultureResponse.from_orm(type_culture) for type_culture in type_cultures]
    
    @staticmethod
    def create_type_culture(db: Session, type_culture: TypeCultureCreate) -> TypeCultureResponse:
        db_type_culture = TypeCultureModel(**type_culture.dict())
        db.add(db_type_culture)
        db.commit()
        db.refresh(db_type_culture)
        return TypeCultureResponse.from_orm(db_type_culture)
    
    @staticmethod
    def get_all_cultures(db: Session) -> List[CultureResponse]:
        cultures = db.query(CultureModel).all()
        return [CultureResponse.from_orm(culture) for culture in cultures]
    
    @staticmethod
    def get_cultures_by_recensement(db: Session, recensement_id: int) -> List[CultureResponse]:
        cultures = db.query(CultureModel).filter(CultureModel.recensement_id == recensement_id).all()
        return [CultureResponse.from_orm(culture) for culture in cultures]
    
    @staticmethod
    def get_culture_by_id(db: Session, recensement_id: int, type_culture_id: int) -> Optional[CultureResponse]:
        culture = db.query(CultureModel).filter(
            CultureModel.recensement_id == recensement_id,
            CultureModel.type_culture_id == type_culture_id
        ).first()
        if culture:
            return CultureResponse.from_orm(culture)
        return None
    
    @staticmethod
    def create_culture(db: Session, culture: CultureCreate) -> CultureResponse:
        db_culture = CultureModel(**culture.dict())
        db.add(db_culture)
        db.commit()
        db.refresh(db_culture)
        return CultureResponse.from_orm(db_culture)
    
    @staticmethod
    def update_culture(db: Session, recensement_id: int, type_culture_id: int, culture_data: Dict[str, Any]) -> Optional[CultureResponse]:
        db_culture = db.query(CultureModel).filter(
            CultureModel.recensement_id == recensement_id,
            CultureModel.type_culture_id == type_culture_id
        ).first()
        if db_culture:
            for key, value in culture_data.items():
                setattr(db_culture, key, value)
            db.commit()
            db.refresh(db_culture)
            return CultureResponse.from_orm(db_culture)
        return None
    
    @staticmethod
    def delete_culture(db: Session, recensement_id: int, type_culture_id: int) -> bool:
        db_culture = db.query(CultureModel).filter(
            CultureModel.recensement_id == recensement_id,
            CultureModel.type_culture_id == type_culture_id
        ).first()
        if db_culture:
            db.delete(db_culture)
            db.commit()
            return True
        return False
