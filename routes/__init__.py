from .cultures_routes import router as cultures_router
from .arbres_routes import router as arbres_router
from .superficies_routes import router as superficies_router

__all__ = [
    "cultures_router",
    "arbres_router",
    "superficies_router"
]
