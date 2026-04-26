from config.database import engine
from models.cultures import CategorieCulture, TypeCulture, Culture
from models.arbres import TypeArbre, Arbre
from models.superficies import TypeSuperficie, Superficie

# Create only the tables we need for cultures, arbres, and superficies
def create_simple_tables():
    print("Creating simple database tables...")
    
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
    
    print("\nAll tables created successfully!")

if __name__ == "__main__":
    create_simple_tables()
