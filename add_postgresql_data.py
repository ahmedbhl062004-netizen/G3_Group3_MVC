"""
Add Sample Data to PostgreSQL
"""

from sqlalchemy.orm import Session
from config.database import SessionLocal
from models.cultures import CategorieCulture, TypeCulture
from models.arbres import TypeArbre
from models.superficies import TypeSuperficie

def add_postgresql_data():
    """Add sample data to PostgreSQL"""
    print("Adding sample data to PostgreSQL...")
    
    db = SessionLocal()
    
    try:
        # Add culture categories
        if db.query(CategorieCulture).count() == 0:
            categories = [
                CategorieCulture(nom_fr="Céréales", nom_ar="الحبوب"),
                CategorieCulture(nom_fr="Légumes", nom_ar="خضروات"),
                CategorieCulture(nom_fr="Fruits", nom_ar="فواكه"),
                CategorieCulture(nom_fr="Fourrages", nom_ar="أعلاف")
            ]
            
            for cat in categories:
                db.add(cat)
            
            db.commit()
            print("Added culture categories")
            
            # Add type cultures
            type_cultures = [
                TypeCulture(nom_fr="Blé", nom_ar="قمح", categorie_id=1),
                TypeCulture(nom_fr="Orge", nom_ar="شعير", categorie_id=1),
                TypeCulture(nom_fr="Tomates", nom_ar="طماطم", categorie_id=2),
                TypeCulture(nom_fr="Carottes", nom_ar="جزر", categorie_id=2),
                TypeCulture(nom_fr="Pommes", nom_ar="تفاح", categorie_id=3),
                TypeCulture(nom_fr="Oranges", nom_ar="برتقال", categorie_id=3),
                TypeCulture(nom_fr="Luzerne", nom_ar="برسيم", categorie_id=4)
            ]
            
            for tc in type_cultures:
                db.add(tc)
            
            db.commit()
            print("Added type cultures")
        
        # Add type arbres
        if db.query(TypeArbre).count() == 0:
            arbres = [
                TypeArbre(nom_fr="Olivier", nom_ar="زيتون"),
                TypeArbre(nom_fr="Oranger", nom_ar="برتقال"),
                TypeArbre(nom_fr="Pommier", nom_ar="تفاح"),
                TypeArbre(nom_fr="Amandier", nom_ar="لوز")
            ]
            
            for arbre in arbres:
                db.add(arbre)
            
            db.commit()
            print("Added type arbres")
        
        # Add type superficies
        if db.query(TypeSuperficie).count() == 0:
            superficies = [
                TypeSuperficie(nom_fr="Terre agricole", nom_ar="أرض زراعية", categorie="agricole"),
                TypeSuperficie(nom_fr="Forêt", nom_ar="غابة", categorie="forest"),
                TypeSuperficie(nom_fr="Pâturage", nom_ar="مرعى", categorie="pasture"),
                TypeSuperficie(nom_fr="Jardin", nom_ar="حديقة", categorie="garden")
            ]
            
            for sup in superficies:
                db.add(sup)
            
            db.commit()
            print("Added type superficies")
        
        print("\nSUCCESS: Sample data added to PostgreSQL!")
        
        # Print counts
        print(f"Culture categories: {db.query(CategorieCulture).count()}")
        print(f"Type cultures: {db.query(TypeCulture).count()}")
        print(f"Type arbres: {db.query(TypeArbre).count()}")
        print(f"Type superficies: {db.query(TypeSuperficie).count()}")
        
    except Exception as e:
        print(f"ERROR: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    add_postgresql_data()
