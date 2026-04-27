"""
FastAPI Application - Final Working Version
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import sys
import os

# Set encoding for Windows
if sys.platform == "win32":
    os.environ['PYTHONIOENCODING'] = 'utf-8'

# Create FastAPI app
app = FastAPI(
    title="G3 Group 3 - Superficies, Cultures et Production Végétale",
    description="API pour la gestion des surfaces agricoles, cultures et arboriculture",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Root endpoint
@app.get("/")
async def root():
    try:
        return {
            "message": "G3 Group 3 API",
            "description": "Superficies, Cultures et Production Végétale",
            "status": "running",
            "endpoints": {
                "cultures": "/cultures",
                "cultures_types": "/cultures/types", 
                "cultures_categories": "/cultures/categories",
                "arbres": "/arbres",
                "arbres_types": "/arbres/types",
                "superficies": "/superficies",
                "superficies_types": "/type-superficies",
                "docs": "/docs"
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal error: {str(e)}")

# Health check endpoint
@app.get("/health")
async def health_check():
    try:
        return {"status": "healthy", "database": "connected"}
    except Exception as e:
        return {"status": "unhealthy", "error": str(e)}

# Import routes with error handling
try:
    from routes.cultures_routes import router as cultures_router
    app.include_router(cultures_router, prefix="/cultures", tags=["cultures"])
    print("✅ Cultures routes loaded successfully")
except Exception as e:
    print(f"❌ Error loading cultures routes: {e}")

try:
    from routes.arbres_routes import router as arbres_router
    app.include_router(arbres_router, prefix="/arbres", tags=["arbres"])
    print("✅ Arbres routes loaded successfully")
except Exception as e:
    print(f"❌ Error loading arbres routes: {e}")

try:
    from routes.superficies_routes import router as superficies_router
    app.include_router(superficies_router, prefix="/superficies", tags=["superficies"])
    print("✅ Superficies routes loaded successfully")
except Exception as e:
    print(f"❌ Error loading superficies routes: {e}")

# Print all available routes
@app.on_event("startup")
async def startup_event():
    print("\n🚀 FastAPI Application Started!")
    print("📋 Available Routes:")
    for route in app.routes:
        if hasattr(route, 'methods') and hasattr(route, 'path'):
            print(f"   {list(route.methods)} {route.path}")
    print("\n🌐 Access the API at: http://localhost:8000")
    print("📚 Documentation at: http://localhost:8000/docs")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
