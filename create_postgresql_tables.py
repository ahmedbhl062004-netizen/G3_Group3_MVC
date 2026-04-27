"""
Create PostgreSQL Tables
"""

from config.database import engine
from models.cultures import CategorieCulture, TypeCulture, Culture
from models.arbres import TypeArbre, Arbre
from models.superficies import TypeSuperficie, Superficie

def create_postgresql_tables():
    """Create all tables in PostgreSQL"""
    print("Creating PostgreSQL tables...")
    
    try:
        # Create tables one by one to avoid foreign key issues
        CategorieCulture.__table__.create(engine, checkfirst=True)
        print("Created categorie_culture table")
        
        TypeCulture.__table__.create(engine, checkfirst=True)
        print("Created type_culture table")
        
        Culture.__table__.create(engine, checkfirst=True)
        print("Created cultures table")
        
        TypeArbre.__table__.create(engine, checkfirst=True)
        print("Created type_arbre table")
        
        Arbre.__table__.create(engine, checkfirst=True)
        print("Created arbres table")
        
        TypeSuperficie.__table__.create(engine, checkfirst=True)
        print("Created type_superficie table")
        
        Superficie.__table__.create(engine, checkfirst=True)
        print("Created superficies table")
        
        print("\nSUCCESS: All PostgreSQL tables created!")
        
    except Exception as e:
        print(f"ERROR: Failed to create tables: {e}")
        print("\nPossible solutions:")
        print("1. Make sure PostgreSQL is running")
        print("2. Check database exists: agriculture_db")
        print("3. Check user permissions")
        print("4. Run: python setup_postgresql.py")

if __name__ == "__main__":
    create_postgresql_tables()
