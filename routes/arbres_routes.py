from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from config.database import get_db
from controllers.arbres_controller import (
    ArbresController,
    TypeArbre, TypeArbreCreate,
    Arbre, ArbreCreate
)

router = APIRouter(prefix="/arbres", tags=["arbres"])

# Type arbres endpoints
@router.get("/types", response_model=List[TypeArbre])
def get_all_type_arbres(db: Session = Depends(get_db)):
    """Get all type arbres"""
    return ArbresController.get_all_type_arbres(db)

@router.get("/types/{type_arbre_id}", response_model=TypeArbre)
def get_type_arbre_by_id(type_arbre_id: int, db: Session = Depends(get_db)):
    """Get type arbre by ID"""
    type_arbre = ArbresController.get_type_arbre_by_id(db, type_arbre_id)
    if not type_arbre:
        raise HTTPException(status_code=404, detail="Type arbre not found")
    return type_arbre

@router.post("/types", response_model=TypeArbre)
def create_type_arbre(type_arbre: TypeArbreCreate, db: Session = Depends(get_db)):
    """Create a new type arbre"""
    return ArbresController.create_type_arbre(db, type_arbre)

# Arbres endpoints
@router.get("/", response_model=List[Arbre])
def get_all_arbres(db: Session = Depends(get_db)):
    """Get all arbres"""
    return ArbresController.get_all_arbres(db)

@router.get("/recensement/{recensement_id}", response_model=List[Arbre])
def get_arbres_by_recensement(recensement_id: int, db: Session = Depends(get_db)):
    """Get arbres by recensement ID"""
    return ArbresController.get_arbres_by_recensement(db, recensement_id)

@router.get("/recensement/{recensement_id}/type/{type_arbre_id}", response_model=Arbre)
def get_arbre_by_id(recensement_id: int, type_arbre_id: int, db: Session = Depends(get_db)):
    """Get arbre by recensement ID and type arbre ID"""
    arbre = ArbresController.get_arbre_by_id(db, recensement_id, type_arbre_id)
    if not arbre:
        raise HTTPException(status_code=404, detail="Arbre not found")
    return arbre

@router.post("/", response_model=Arbre)
def create_arbre(arbre: ArbreCreate, db: Session = Depends(get_db)):
    """Create a new arbre"""
    # Verify type arbre exists
    type_arbre = ArbresController.get_type_arbre_by_id(db, arbre.type_arbre_id)
    if not type_arbre:
        raise HTTPException(status_code=404, detail="Type arbre not found")
    
    return ArbresController.create_arbre(db, arbre)

@router.put("/recensement/{recensement_id}/type/{type_arbre_id}", response_model=Arbre)
def update_arbre(recensement_id: int, type_arbre_id: int, arbre_data: dict, db: Session = Depends(get_db)):
    """Update an arbre"""
    arbre = ArbresController.update_arbre(db, recensement_id, type_arbre_id, arbre_data)
    if not arbre:
        raise HTTPException(status_code=404, detail="Arbre not found")
    return arbre

@router.delete("/recensement/{recensement_id}/type/{type_arbre_id}")
def delete_arbre(recensement_id: int, type_arbre_id: int, db: Session = Depends(get_db)):
    """Delete an arbre"""
    if not ArbresController.delete_arbre(db, recensement_id, type_arbre_id):
        raise HTTPException(status_code=404, detail="Arbre not found")
    return {"message": "Arbre deleted successfully"}
