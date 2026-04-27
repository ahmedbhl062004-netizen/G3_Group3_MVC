from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from config.database import get_db
from controllers.arbres_controller_fixed import (
    ArbresController,
    TypeArbreResponse, TypeArbreCreate,
    ArbreResponse, ArbreCreate
)

router = APIRouter(prefix="/arbres", tags=["arbres"])

# Type arbres endpoints
@router.get("/types", response_model=List[TypeArbreResponse])
async def get_all_type_arbres(db: Session = Depends(get_db)):
    """Get all type arbres"""
    try:
        return ArbresController.get_all_type_arbres(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/types/{type_arbre_id}", response_model=TypeArbreResponse)
async def get_type_arbre_by_id(type_arbre_id: int, db: Session = Depends(get_db)):
    """Get type arbre by ID"""
    try:
        type_arbre = ArbresController.get_type_arbre_by_id(db, type_arbre_id)
        if not type_arbre:
            raise HTTPException(status_code=404, detail="Type arbre not found")
        return type_arbre
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/types", response_model=TypeArbreResponse)
async def create_type_arbre(type_arbre: TypeArbreCreate, db: Session = Depends(get_db)):
    """Create a new type arbre"""
    try:
        return ArbresController.create_type_arbre(db, type_arbre)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Arbres endpoints
@router.get("/", response_model=List[ArbreResponse])
async def get_all_arbres(db: Session = Depends(get_db)):
    """Get all arbres"""
    try:
        return ArbresController.get_all_arbres(db)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/recensement/{recensement_id}", response_model=List[ArbreResponse])
async def get_arbres_by_recensement(recensement_id: int, db: Session = Depends(get_db)):
    """Get arbres by recensement ID"""
    try:
        return ArbresController.get_arbres_by_recensement(db, recensement_id)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/recensement/{recensement_id}/type/{type_arbre_id}", response_model=ArbreResponse)
async def get_arbre_by_id(recensement_id: int, type_arbre_id: int, db: Session = Depends(get_db)):
    """Get arbre by recensement ID and type arbre ID"""
    try:
        arbre = ArbresController.get_arbre_by_id(db, recensement_id, type_arbre_id)
        if not arbre:
            raise HTTPException(status_code=404, detail="Arbre not found")
        return arbre
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/", response_model=ArbreResponse)
async def create_arbre(arbre: ArbreCreate, db: Session = Depends(get_db)):
    """Create a new arbre"""
    try:
        # Verify type arbre exists
        type_arbre = ArbresController.get_type_arbre_by_id(db, arbre.type_arbre_id)
        if not type_arbre:
            raise HTTPException(status_code=404, detail="Type arbre not found")
        
        return ArbresController.create_arbre(db, arbre)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.put("/recensement/{recensement_id}/type/{type_arbre_id}", response_model=ArbreResponse)
async def update_arbre(recensement_id: int, type_arbre_id: int, arbre_data: dict, db: Session = Depends(get_db)):
    """Update an arbre"""
    try:
        arbre = ArbresController.update_arbre(db, recensement_id, type_arbre_id, arbre_data)
        if not arbre:
            raise HTTPException(status_code=404, detail="Arbre not found")
        return arbre
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/recensement/{recensement_id}/type/{type_arbre_id}")
async def delete_arbre(recensement_id: int, type_arbre_id: int, db: Session = Depends(get_db)):
    """Delete an arbre"""
    try:
        if not ArbresController.delete_arbre(db, recensement_id, type_arbre_id):
            raise HTTPException(status_code=404, detail="Arbre not found")
        return {"message": "Arbre deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
