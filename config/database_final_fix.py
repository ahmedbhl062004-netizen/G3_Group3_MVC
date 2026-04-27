"""
Final PostgreSQL Database Configuration - Complete Unicode Fix
"""

import os
import sys
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Set all encoding variables for Windows
if sys.platform == "win32":
    os.environ['PYTHONIOENCODING'] = 'utf-8'
    os.environ['PGCLIENTENCODING'] = 'utf8'
    os.environ['LANG'] = 'en_US.UTF-8'
    os.environ['LC_ALL'] = 'en_US.UTF-8'

# PostgreSQL connection with all encoding fixes
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:password@localhost:5432/agriculture_db")

# Create engine with comprehensive encoding settings
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_recycle=300,
    connect_args={
        "client_encoding": "utf8",
        "options": "-c client_encoding=utf8",
        "charset": "utf8"
    }
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    """Get database session with error handling"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Test connection function
def test_connection():
    """Test database connection"""
    try:
        db = SessionLocal()
        # Simple test query
        result = db.execute("SELECT 1 as test")
        test_value = result.fetchone()[0]
        db.close()
        return test_value == 1
    except Exception as e:
        print(f"Connection error: {e}")
        return False
