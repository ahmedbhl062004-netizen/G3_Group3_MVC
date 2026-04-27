from sqlalchemy.orm import Session
from config.database import SessionLocal
from models.cultures import CategorieCulture, TypeCulture
from models.arbres import TypeArbre
from models.superficies import TypeSuperficie

def add_sample_data():
    print("Adding sample data...")
    
    db = SessionLocal()
    
    try:
        # Add culture categories
        if db.query(CategorieCulture).count() == 0:
            categories = [
                CategorieCulture(nom_fr="Cereales", nom_ar="Houboub"),
                CategorieCulture(nom_fr="Legumes", nom_ar="Khodorat"),
                CategorieCulture(nom_fr="Fruits", nom_ar="Fawakeh"),
                CategorieCulture(nom_fr="Fourrages", nom_ar="A'laaf")
            ]
            
            for cat in categories:
                db.add(cat)
            
            db.commit()
            print("Added culture categories")
            
            # Add type cultures
            type_cultures = [
                TypeCulture(nom_fr="Ble", nom_ar="Qamh", categorie_culture_id=1),
                TypeCulture(nom_fr="Orge", nom_ar="Sha'ir", categorie_culture_id=1),
                TypeCulture(nom_fr="Tomates", nom_ar="Tomat", categorie_culture_id=2),
                TypeCulture(nom_fr="Carottes", nom_ar="Jazar", categorie_culture_id=2),
                TypeCulture(nom_fr="Pommes", nom_ar="Tfah", categorie_culture_id=3),
                TypeCulture(nom_fr="Oranges", nom_ar="Borteqal", categorie_culture_id=3),
                TypeCulture(nom_fr="Luzerne", nom_ar="Barsim", categorie_culture_id=4)
            ]
            
            for tc in type_cultures:
                db.add(tc)
            
            db.commit()
            print("Added type cultures")
        
        # Add type arbres
        if db.query(TypeArbre).count() == 0:
            arbres = [
                TypeArbre(nom_fr="Olivier", nom_ar="Zaytoun"),
                TypeArbre(nom_fr="Oranger", nom_ar="Borteqal"),
                TypeArbre(nom_fr="Pommier", nom_ar="Tfah"),
                TypeArbre(nom_fr="Amandier", nom_ar="Louz")
            ]
            
            for arbre in arbres:
                db.add(arbre)
            
            db.commit()
            print("Added type arbres")
        
        # Add type superficies
        if db.query(TypeSuperficie).count() == 0:
            superficies = [
                TypeSuperficie(nom_fr="Terre agricole", nom_ar="Ard Zira'iya", categorie="agricole"),
                TypeSuperficie(nom_fr="Foret", nom_ar="Ghaba", categorie="forest"),
                TypeSuperficie(nom_fr="Patuage", nom_ar="Mar'a", categorie="pasture"),
                TypeSuperficie(nom_fr="Jardin", nom_ar="Hadiqa", categorie="garden")
            ]
            
            for sup in superficies:
                db.add(sup)
            
            db.commit()
            print("Added type superficies")
        
        print("\nSample data added successfully!")
        
        # Print counts
        print(f"Culture categories: {db.query(CategorieCulture).count()}")
        print(f"Type cultures: {db.query(TypeCulture).count()}")
        print(f"Type arbres: {db.query(TypeArbre).count()}")
        print(f"Type superficies: {db.query(TypeSuperficie).count()}")
        
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    add_sample_data()
