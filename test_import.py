import sys
import os

# Add current directory to Python path
current_dir = os.path.dirname(os.path.abspath(__file__))
if current_dir not in sys.path:
    sys.path.insert(0, current_dir)

print("Testing imports...")

try:
    from models.cultures import CategorieCulture as ModelCategorieCulture
    print("Model CategorieCulture imported successfully")
    print(f"Model CategorieCulture: {ModelCategorieCulture}")
    print(f"Model CategorieCulture type: {type(ModelCategorieCulture)}")
    
    from controllers.cultures_controller import CategorieCulture as ControllerCategorieCulture
    print("Controller CategorieCulture imported successfully")
    print(f"Controller CategorieCulture: {ControllerCategorieCulture}")
    print(f"Controller CategorieCulture type: {type(ControllerCategorieCulture)}")
    
    print(f"Are they the same? {ModelCategorieCulture is ControllerCategorieCulture}")
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
