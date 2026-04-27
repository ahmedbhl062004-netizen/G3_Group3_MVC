from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from config.database import get_db
from controllers.superficies_controller_perfect import (
    SuperficiesController,
    TypeSuperficieResponse, TypeSuperficieCreate,
    SuperficieResponse, SuperficieCreate
)

router = APIRouter(tags=["superficies"])
type_superficies_router = APIRouter(prefix="/type-superficies", tags=["type-superficies"])

# Type superficies endpoints (global path /type-superficies)
@type_superficies_router.get("/", response_model=List[TypeSuperficieResponse])
async def get_all_type_superficies(db: Session = Depends(get_db)):
    """Get all type superficies"""
    try:
        return SuperficiesController.get_all_type_superficies(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@type_superficies_router.get("/{type_superficie_id}", response_model=TypeSuperficieResponse)
async def get_type_superficie_by_id(type_superficie_id: int, db: Session = Depends(get_db)):
    """Get type superficie by ID"""
    try:
        type_superficie = SuperficiesController.get_type_superficie_by_id(db, type_superficie_id)
        if not type_superficie:
            raise HTTPException(status_code=404, detail="Type superficie not found")
        return type_superficie
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@type_superficies_router.post("/", response_model=TypeSuperficieResponse)
async def create_type_superficie(type_superficie: TypeSuperficieCreate, db: Session = Depends(get_db)):
    """Create a new type superficie"""
    try:
        return SuperficiesController.create_type_superficie(db, type_superficie)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Superficies endpoints
@router.get("/", response_model=List[SuperficieResponse])
async def get_all_superficies(db: Session = Depends(get_db)):
    """Get all superficies"""
    try:
        return SuperficiesController.get_all_superficies(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/recensement/{recensement_id}", response_model=List[SuperficieResponse])
async def get_superficies_by_recensement(recensement_id: int, db: Session = Depends(get_db)):
    """Get superficies by recensement ID"""
    try:
        return SuperficiesController.get_superficies_by_recensement(db, recensement_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/", response_model=SuperficieResponse)
async def create_superficie(superficie: SuperficieCreate, db: Session = Depends(get_db)):
    """Create a new superficie"""
    try:
        # Verify type superficie exists
        type_superficie = SuperficiesController.get_type_superficie_by_id(db, superficie.type_superficie_id)
        if not type_superficie:
            raise HTTPException(status_code=404, detail="Type superficie not found")
        
        return SuperficiesController.create_superficie(db, superficie)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.put("/recensement/{recensement_id}/type/{type_superficie_id}", response_model=SuperficieResponse)
async def update_superficie(recensement_id: int, type_superficie_id: int, superficie_data: dict, db: Session = Depends(get_db)):
    """Update a superficie"""
    try:
        superficie = SuperficiesController.update_superficie(db, recensement_id, type_superficie_id, superficie_data)
        if not superficie:
            raise HTTPException(status_code=404, detail="Superficie not found")
        return superficie
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/recensement/{recensement_id}/type/{type_superficie_id}")
async def delete_superficie(recensement_id: int, type_superficie_id: int, db: Session = Depends(get_db)):
    """Delete a superficie"""
    try:
        if not SuperficiesController.delete_superficie(db, recensement_id, type_superficie_id):
            raise HTTPException(status_code=404, detail="Superficie not found")
        return {"message": "Superficie deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
