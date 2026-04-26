from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from config.database import get_db
from controllers.cultures_controller import (
    CulturesController,
    CategorieCultureResponse, CategorieCultureCreate,
    TypeCultureResponse, TypeCultureCreate,
    CultureResponse, CultureCreate
)

router = APIRouter(prefix="/cultures", tags=["cultures"])

# Categories endpoints
@router.get("/categories", response_model=List[CategorieCultureResponse])
def get_all_categories(db: Session = Depends(get_db)):
    """Get all culture categories"""
    return CulturesController.get_all_categories(db)

@router.get("/categories/{category_id}", response_model=CategorieCultureResponse)
def get_category_by_id(category_id: int, db: Session = Depends(get_db)):
    """Get category by ID"""
    category = CulturesController.get_category_by_id(db, category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    return category

@router.post("/categories", response_model=CategorieCultureResponse)
def create_category(category: CategorieCultureCreate, db: Session = Depends(get_db)):
    """Create a new culture category"""
    return CulturesController.create_category(db, category)

# Type cultures endpoints
@router.get("/types", response_model=List[TypeCultureResponse])
def get_all_type_cultures(db: Session = Depends(get_db)):
    """Get all type cultures"""
    return CulturesController.get_all_type_cultures(db)

@router.get("/types/{type_culture_id}", response_model=TypeCultureResponse)
def get_type_culture_by_id(type_culture_id: int, db: Session = Depends(get_db)):
    """Get type culture by ID"""
    type_culture = CulturesController.get_type_culture_by_id(db, type_culture_id)
    if not type_culture:
        raise HTTPException(status_code=404, detail="Type culture not found")
    return type_culture

@router.get("/categories/{category_id}/types", response_model=List[TypeCultureResponse])
def get_type_cultures_by_category(category_id: int, db: Session = Depends(get_db)):
    """Get type cultures by category"""
    # Verify category exists
    category = CulturesController.get_category_by_id(db, category_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    
    return CulturesController.get_type_cultures_by_category(db, category_id)

@router.post("/types", response_model=TypeCultureResponse)
def create_type_culture(type_culture: TypeCultureCreate, db: Session = Depends(get_db)):
    """Create a new type culture"""
    # Verify category exists
    category = CulturesController.get_category_by_id(db, type_culture.categorie_id)
    if not category:
        raise HTTPException(status_code=404, detail="Category not found")
    
    return CulturesController.create_type_culture(db, type_culture)

# Cultures endpoints
@router.get("/", response_model=List[CultureResponse])
def get_all_cultures(db: Session = Depends(get_db)):
    """Get all cultures"""
    return CulturesController.get_all_cultures(db)

@router.get("/recensement/{recensement_id}", response_model=List[CultureResponse])
def get_cultures_by_recensement(recensement_id: int, db: Session = Depends(get_db)):
    """Get cultures by recensement ID"""
    return CulturesController.get_cultures_by_recensement(db, recensement_id)

@router.get("/recensement/{recensement_id}/type/{type_culture_id}", response_model=CultureResponse)
def get_culture_by_id(recensement_id: int, type_culture_id: int, db: Session = Depends(get_db)):
    """Get culture by recensement ID and type culture ID"""
    culture = CulturesController.get_culture_by_id(db, recensement_id, type_culture_id)
    if not culture:
        raise HTTPException(status_code=404, detail="Culture not found")
    return culture

@router.post("/", response_model=CultureResponse)
def create_culture(culture: CultureCreate, db: Session = Depends(get_db)):
    """Create a new culture"""
    # Verify type culture exists
    type_culture = CulturesController.get_type_culture_by_id(db, culture.type_culture_id)
    if not type_culture:
        raise HTTPException(status_code=404, detail="Type culture not found")
    
    return CulturesController.create_culture(db, culture)

@router.put("/recensement/{recensement_id}/type/{type_culture_id}", response_model=CultureResponse)
def update_culture(recensement_id: int, type_culture_id: int, culture_data: dict, db: Session = Depends(get_db)):
    """Update a culture"""
    culture = CulturesController.update_culture(db, recensement_id, type_culture_id, culture_data)
    if not culture:
        raise HTTPException(status_code=404, detail="Culture not found")
    return culture

@router.delete("/recensement/{recensement_id}/type/{type_culture_id}")
def delete_culture(recensement_id: int, type_culture_id: int, db: Session = Depends(get_db)):
    """Delete a culture"""
    if not CulturesController.delete_culture(db, recensement_id, type_culture_id):
        raise HTTPException(status_code=404, detail="Culture not found")
    return {"message": "Culture deleted successfully"}
