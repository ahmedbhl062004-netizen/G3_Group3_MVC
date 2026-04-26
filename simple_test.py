from sqlalchemy.orm import Session
from config.database import engine, SessionLocal
from models.cultures import CategorieCulture

# Test database connection and query
def test_database():
    print("Testing database connection...")
    
    # Create a session
    db = SessionLocal()
    
    try:
        # Test query
        categories = db.query(CategorieCulture).all()
        print(f"Found {len(categories)} categories")
        
        for category in categories:
            print(f"Category: {category.id} - {category.nom_fr}")
            
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        db.close()

if __name__ == "__main__":
    test_database()
