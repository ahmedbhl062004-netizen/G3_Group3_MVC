import sys
import os

# Add current directory to Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

print("Python path:", sys.path)
print("Current directory:", current_dir)

try:
    print("Testing imports...")
    from controllers.cultures_controller import CulturesController
    print("CulturesController imported successfully")
    
    from models.cultures import CategorieCulture, TypeCulture, Culture
    print("Models imported successfully")
    
    from routes.cultures_routes import router as cultures_router
    print("Routes imported successfully")
    
    from main import app
    print("Main app imported successfully")
    
    print("\nAll imports successful!")
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
