from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import cultures_router, arbres_router, superficies_router
from config.database import engine
from models import Base

# Create database tables (commented out for testing without database)
# Base.metadata.create_all(bind=engine)

# Create FastAPI application
app = FastAPI(
    title="G3 Group 3 MVC API",
    description="API for managing agricultural surfaces, cultures, and trees (MVC Architecture)",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify actual origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(cultures_router)
app.include_router(arbres_router)
app.include_router(superficies_router)

@app.get("/")
def read_root():
    """Root endpoint"""
    return {
        "message": "G3 Group 3 MVC API",
        "description": "API for managing agricultural surfaces, cultures, and trees",
        "architecture": "MVC (Models, Controllers, Routes)",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "cultures": "/cultures",
            "arbres": "/arbres", 
            "superficies": "/superficies"
        }
    }

@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": "G3 Group 3 MVC API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
