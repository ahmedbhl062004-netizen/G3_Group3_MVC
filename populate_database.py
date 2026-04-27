"""
Populate Database with Sample Data
"""

import sys
import os
from sqlalchemy.orm import Session

# Set encoding for Windows
if sys.platform == "win32":
    os.environ['PYTHONIOENCODING'] = 'utf-8'

from config.database import engine, SessionLocal
from models.cultures import CategorieCulture, TypeCulture, Culture
from models.arbres import TypeArbre, Arbre
from models.superficies import TypeSuperficie, Superficie

def populate_database():
    """Populate database with sample data"""
    db = SessionLocal()
    try:
        print("🌱 Starting database population...")
        
        # Clear existing data
        print("🗑️ Clearing existing data...")
        db.query(Culture).delete()
        db.query(TypeCulture).delete()
        db.query(CategorieCulture).delete()
        db.query(Arbre).delete()
        db.query(TypeArbre).delete()
        db.query(Superficie).delete()
        db.query(TypeSuperficie).delete()
        db.commit()
        
        # 1. Create Culture Categories
        print("📋 Creating culture categories...")
        categories_data = [
            {"nom_fr": "Céréales", "nom_ar": "الحبوب"},
            {"nom_fr": "Légumes", "nom_ar": "الخضروات"},
            {"nom_fr": "Fruits", "nom_ar": "الفواكه"},
            {"nom_fr": "Oléagineux", "nom_ar": "الزيوت"},
            {"nom_fr": "Fourrages", "nom_ar": "الأعلاف"}
        ]
        
        for cat_data in categories_data:
            category = CategorieCulture(**cat_data)
            db.add(category)
        db.commit()
        
        # 2. Create Type Cultures
        print("🌾 Creating type cultures...")
        type_cultures_data = [
            {"nom_fr": "Blé tendre", "nom_ar": "قمح طري", "categorie_culture_id": 1},
            {"nom_fr": "Orge", "nom_ar": "شعير", "categorie_culture_id": 1},
            {"nom_fr": "Maïs", "nom_ar": "ذرة", "categorie_culture_id": 1},
            {"nom_fr": "Tomate", "nom_ar": "طماطم", "categorie_culture_id": 2},
            {"nom_fr": "Pomme de terre", "nom_ar": "بطاطس", "categorie_culture_id": 2},
            {"nom_fr": "Oignon", "nom_ar": "بصل", "categorie_culture_id": 2},
            {"nom_fr": "Orange", "nom_ar": "برتقال", "categorie_culture_id": 3},
            {"nom_fr": "Pomme", "nom_ar": "تفاح", "categorie_culture_id": 3},
            {"nom_fr": "Olive", "nom_ar": "زيتون", "categorie_culture_id": 4},
            {"nom_fr": "Tournesol", "nom_ar": "عباد الشمس", "categorie_culture_id": 4},
            {"nom_fr": "Luzerne", "nom_ar": "جتة", "categorie_culture_id": 5},
            {"nom_fr": "Trèfle", "nom_ar": "برسيم", "categorie_culture_id": 5}
        ]
        
        for tc_data in type_cultures_data:
            type_culture = TypeCulture(**tc_data)
            db.add(type_culture)
        db.commit()
        
        # 3. Create Type Arbres
        print("🌳 Creating type arbres...")
        type_arbres_data = [
            {"nom_fr": "Olivier", "nom_ar": "شجرة الزيتون"},
            {"nom_fr": "Oranger", "nom_ar": "شجرة البرتقال"},
            {"nom_fr": "Pommier", "nom_ar": "شجرة التفاح"},
            {"nom_fr": "Amandier", "nom_ar": "شجرة اللوز"},
            {"nom_fr": "Figuier", "nom_ar": "شجرة التين"},
            {"nom_fr": "Citronnier", "nom_ar": "شجرة الليمون"},
            {"nom_fr": "Pêcher", "nom_ar": "شجرة الخوخ"},
            {"nom_fr": "Abricotier", "nom_ar": "شجرة المشمش"},
            {"nom_fr": "Poirier", "nom_ar": "شجرة الكمثرى"},
            {"nom_fr": "Noyer", "nom_ar": "شجرة الجوز"}
        ]
        
        for ta_data in type_arbres_data:
            type_arbre = TypeArbre(**ta_data)
            db.add(type_arbre)
        db.commit()
        
        # 4. Create Type Superficies
        print("📐 Creating type superficies...")
        type_superficies_data = [
            {"nom_fr": "Terre agricole", "nom_ar": "أرض زراعية"},
            {"nom_fr": "Serre", "nom_ar": "دفيئة"},
            {"nom_fr": "Jardin", "nom_ar": "حديقة"},
            {"nom_fr": "Verger", "nom_ar": "بستان"},
            {"nom_fr": "Champ", "nom_ar": "حقل"},
            {"nom_fr": "Pépinière", "nom_ar": "مشتل"},
            {"nom_fr": "Terrain vague", "nom_ar": "أرض فارغة"},
            {"nom_fr": "Prairie", "nom_ar": "مرج"}
        ]
        
        for ts_data in type_superficies_data:
            type_superficie = TypeSuperficie(**ts_data)
            db.add(type_superficie)
        db.commit()
        
        # 5. Create Cultures
        print("🌱 Creating cultures...")
        cultures_data = [
            {"superficie": 15.5, "recensement_id": 1, "type_culture_id": 1},
            {"superficie": 8.2, "recensement_id": 1, "type_culture_id": 2},
            {"superficie": 12.0, "recensement_id": 1, "type_culture_id": 3},
            {"superficie": 6.8, "recensement_id": 2, "type_culture_id": 4},
            {"superficie": 4.5, "recensement_id": 2, "type_culture_id": 5},
            {"superficie": 7.3, "recensement_id": 2, "type_culture_id": 6},
            {"superficie": 10.0, "recensement_id": 3, "type_culture_id": 7},
            {"superficie": 9.5, "recensement_id": 3, "type_culture_id": 8},
            {"superficie": 20.0, "recensement_id": 4, "type_culture_id": 9},
            {"superficie": 15.0, "recensement_id": 4, "type_culture_id": 10},
            {"superficie": 18.0, "recensement_id": 5, "type_culture_id": 11},
            {"superficie": 14.0, "recensement_id": 5, "type_culture_id": 12}
        ]
        
        for c_data in cultures_data:
            culture = Culture(**c_data)
            db.add(culture)
        db.commit()
        
        # 6. Create Arbres
        print("🌳 Creating arbres...")
        arbres_data = [
            {"nombre": 150, "recensement_id": 1, "type_arbre_id": 1},
            {"nombre": 80, "recensement_id": 1, "type_arbre_id": 2},
            {"nombre": 120, "recensement_id": 2, "type_arbre_id": 3},
            {"nombre": 60, "recensement_id": 2, "type_arbre_id": 4},
            {"nombre": 90, "recensement_id": 3, "type_arbre_id": 5},
            {"nombre": 45, "recensement_id": 3, "type_arbre_id": 6},
            {"nombre": 75, "recensement_id": 4, "type_arbre_id": 7},
            {"nombre": 55, "recensement_id": 4, "type_arbre_id": 8},
            {"nombre": 100, "recensement_id": 5, "type_arbre_id": 9},
            {"nombre": 40, "recensement_id": 5, "type_arbre_id": 10}
        ]
        
        for a_data in arbres_data:
            arbre = Arbre(**a_data)
            db.add(arbre)
        db.commit()
        
        # 7. Create Superficies
        print("📐 Creating superficies...")
        superficies_data = [
            {"superficie": 25.5, "recensement_id": 1, "type_superficie_id": 1},
            {"superficie": 2.0, "recensement_id": 1, "type_superficie_id": 2},
            {"superficie": 1.5, "recensement_id": 2, "type_superficie_id": 3},
            {"superficie": 18.0, "recensement_id": 2, "type_superficie_id": 4},
            {"superficie": 30.0, "recensement_id": 3, "type_superficie_id": 5},
            {"superficie": 5.0, "recensement_id": 3, "type_superficie_id": 6},
            {"superficie": 12.0, "recensement_id": 4, "type_superficie_id": 7},
            {"superficie": 22.0, "recensement_id": 4, "type_superficie_id": 8},
            {"superficie": 28.0, "recensement_id": 5, "type_superficie_id": 1},
            {"superficie": 3.5, "recensement_id": 5, "type_superficie_id": 2}
        ]
        
        for s_data in superficies_data:
            superficie = Superficie(**s_data)
            db.add(superficie)
        db.commit()
        
        # Print summary
        print("\n✅ Database populated successfully!")
        print("\n📊 Data Summary:")
        print(f"   Culture Categories: {db.query(CategorieCulture).count()}")
        print(f"   Type Cultures: {db.query(TypeCulture).count()}")
        print(f"   Cultures: {db.query(Culture).count()}")
        print(f"   Type Arbres: {db.query(TypeArbre).count()}")
        print(f"   Arbres: {db.query(Arbre).count()}")
        print(f"   Type Superficies: {db.query(TypeSuperficie).count()}")
        print(f"   Superficies: {db.query(Superficie).count()}")
        
        print("\n🎯 Sample data is ready for testing!")
        
    except Exception as e:
        print(f"❌ Error populating database: {e}")
        db.rollback()
        raise
    finally:
        db.close()

if __name__ == "__main__":
    populate_database()
