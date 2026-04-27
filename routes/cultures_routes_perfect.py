from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from config.database import get_db
from controllers.cultures_controller_perfect import (
    CulturesController,
    CategorieCultureResponse, CategorieCultureCreate,
    TypeCultureResponse, TypeCultureCreate,
    CultureResponse, CultureCreate
)

router = APIRouter(tags=["cultures"])

# Categories endpoints
@router.get("/categories", response_model=List[CategorieCultureResponse])
async def get_all_categories(db: Session = Depends(get_db)):
    """Get all culture categories"""
    try:
        return CulturesController.get_all_categories(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/categories/{categorie_id}", response_model=CategorieCultureResponse)
async def get_categorie_by_id(categorie_id: int, db: Session = Depends(get_db)):
    """Get culture category by ID"""
    try:
        categorie = CulturesController.get_categorie_by_id(db, categorie_id)
        if not categorie:
            raise HTTPException(status_code=404, detail="Culture category not found")
        return categorie
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/categories", response_model=CategorieCultureResponse)
async def create_categorie(categorie: CategorieCultureCreate, db: Session = Depends(get_db)):
    """Create a new culture category"""
    try:
        return CulturesController.create_categorie(db, categorie)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Type cultures endpoints
@router.get("/types", response_model=List[TypeCultureResponse])
async def get_all_type_cultures(db: Session = Depends(get_db)):
    """Get all type cultures"""
    try:
        return CulturesController.get_all_type_cultures(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/types/{type_culture_id}", response_model=TypeCultureResponse)
async def get_type_culture_by_id(type_culture_id: int, db: Session = Depends(get_db)):
    """Get type culture by ID"""
    try:
        type_culture = CulturesController.get_type_culture_by_id(db, type_culture_id)
        if not type_culture:
            raise HTTPException(status_code=404, detail="Type culture not found")
        return type_culture
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/types", response_model=TypeCultureResponse)
async def create_type_culture(type_culture: TypeCultureCreate, db: Session = Depends(get_db)):
    """Create a new type culture"""
    try:
        # Verify category exists
        categorie = CulturesController.get_categorie_by_id(db, type_culture.categorie_culture_id)
        if not categorie:
            raise HTTPException(status_code=404, detail="Culture category not found")
        
        return CulturesController.create_type_culture(db, type_culture)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Cultures endpoints
@router.get("/", response_model=List[CultureResponse])
async def get_all_cultures(db: Session = Depends(get_db)):
    """Get all cultures"""
    try:
        return CulturesController.get_all_cultures(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/recensement/{recensement_id}", response_model=List[CultureResponse])
async def get_cultures_by_recensement(recensement_id: int, db: Session = Depends(get_db)):
    """Get cultures by recensement ID"""
    try:
        return CulturesController.get_cultures_by_recensement(db, recensement_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/", response_model=CultureResponse)
async def create_culture(culture: CultureCreate, db: Session = Depends(get_db)):
    """Create a new culture"""
    try:
        # Verify type culture exists
        type_culture = CulturesController.get_type_culture_by_id(db, culture.type_culture_id)
        if not type_culture:
            raise HTTPException(status_code=404, detail="Type culture not found")
        
        return CulturesController.create_culture(db, culture)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.put("/recensement/{recensement_id}/type/{type_culture_id}", response_model=CultureResponse)
async def update_culture(recensement_id: int, type_culture_id: int, culture_data: dict, db: Session = Depends(get_db)):
    """Update a culture"""
    try:
        culture = CulturesController.update_culture(db, recensement_id, type_culture_id, culture_data)
        if not culture:
            raise HTTPException(status_code=404, detail="Culture not found")
        return culture
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/recensement/{recensement_id}/type/{type_culture_id}")
async def delete_culture(recensement_id: int, type_culture_id: int, db: Session = Depends(get_db)):
    """Delete a culture"""
    try:
        if not CulturesController.delete_culture(db, recensement_id, type_culture_id):
            raise HTTPException(status_code=404, detail="Culture not found")
        return {"message": "Culture deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
