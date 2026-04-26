from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from config.database import get_db
from controllers.superficies_controller import (
    SuperficiesController,
    TypeSuperficie, TypeSuperficieCreate,
    Superficie, SuperficieCreate
)

router = APIRouter(prefix="/superficies", tags=["superficies"])

# Type superficies endpoints
@router.get("/types", response_model=List[TypeSuperficie])
def get_all_type_superficies(db: Session = Depends(get_db)):
    """Get all type superficies"""
    return SuperficiesController.get_all_type_superficies(db)

@router.get("/types/{type_superficie_id}", response_model=TypeSuperficie)
def get_type_superficie_by_id(type_superficie_id: int, db: Session = Depends(get_db)):
    """Get type superficie by ID"""
    type_superficie = SuperficiesController.get_type_superficie_by_id(db, type_superficie_id)
    if not type_superficie:
        raise HTTPException(status_code=404, detail="Type superficie not found")
    return type_superficie

@router.get("/types/categorie/{categorie}", response_model=List[TypeSuperficie])
def get_type_superficies_by_categorie(categorie: str, db: Session = Depends(get_db)):
    """Get type superficies by category"""
    return SuperficiesController.get_type_superficies_by_categorie(db, categorie)

@router.post("/types", response_model=TypeSuperficie)
def create_type_superficie(type_superficie: TypeSuperficieCreate, db: Session = Depends(get_db)):
    """Create a new type superficie"""
    return SuperficiesController.create_type_superficie(db, type_superficie)

# Superficies endpoints
@router.get("/", response_model=List[Superficie])
def get_all_superficies(db: Session = Depends(get_db)):
    """Get all superficies"""
    return SuperficiesController.get_all_superficies(db)

@router.get("/recensement/{recensement_id}", response_model=List[Superficie])
def get_superficies_by_recensement(recensement_id: int, db: Session = Depends(get_db)):
    """Get superficies by recensement ID"""
    return SuperficiesController.get_superficies_by_recensement(db, recensement_id)

@router.get("/recensement/{recensement_id}/type/{type_superficie_id}", response_model=Superficie)
def get_superficie_by_id(recensement_id: int, type_superficie_id: int, db: Session = Depends(get_db)):
    """Get superficie by recensement ID and type superficie ID"""
    superficie = SuperficiesController.get_superficie_by_id(db, recensement_id, type_superficie_id)
    if not superficie:
        raise HTTPException(status_code=404, detail="Superficie not found")
    return superficie

@router.post("/", response_model=Superficie)
def create_superficie(superficie: SuperficieCreate, db: Session = Depends(get_db)):
    """Create a new superficie"""
    # Verify type superficie exists
    type_superficie = SuperficiesController.get_type_superficie_by_id(db, superficie.type_superficie_id)
    if not type_superficie:
        raise HTTPException(status_code=404, detail="Type superficie not found")
    
    return SuperficiesController.create_superficie(db, superficie)

@router.put("/recensement/{recensement_id}/type/{type_superficie_id}", response_model=Superficie)
def update_superficie(recensement_id: int, type_superficie_id: int, superficie_data: dict, db: Session = Depends(get_db)):
    """Update a superficie"""
    superficie = SuperficiesController.update_superficie(db, recensement_id, type_superficie_id, superficie_data)
    if not superficie:
        raise HTTPException(status_code=404, detail="Superficie not found")
    return superficie

@router.delete("/recensement/{recensement_id}/type/{type_superficie_id}")
def delete_superficie(recensement_id: int, type_superficie_id: int, db: Session = Depends(get_db)):
    """Delete a superficie"""
    if not SuperficiesController.delete_superficie(db, recensement_id, type_superficie_id):
        raise HTTPException(status_code=404, detail="Superficie not found")
    return {"message": "Superficie deleted successfully"}

@router.get("/recensement/{recensement_id}/statistics")
def get_superficie_statistics(recensement_id: int, db: Session = Depends(get_db)):
    """Get superficie statistics for a recensement"""
    return SuperficiesController.get_statistics_by_recensement(db, recensement_id)
