# For development, we're using mock database only
from utils.mock_db import get_mock_db

# Create base class for models (for future use)
from sqlalchemy.ext.declarative import declarative_base
Base = declarative_base()


def get_db():
    """Dependency to get database session - uses mock for now"""
    # For development, use mock database
    return get_mock_db()
    
    # Uncomment when ready for real database:
    # from sqlalchemy import create_engine
    # from sqlalchemy.orm import sessionmaker
    # from utils.config import settings
    # 
    # engine = create_engine(settings.DATABASE_URL)
    # SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    # 
    # db = SessionLocal()
    # try:
    #     yield db
    # finally:
    #     db.close()


async def init_db():
    """Initialize database tables"""
    # For now, just print success message
    print("✅ Mock database initialized successfully")
    
    # Uncomment when ready for real database:
    # from sqlalchemy import create_engine
    # from utils.config import settings
    # 
    # engine = create_engine(settings.DATABASE_URL)
    # 
    # # Import all models to ensure they're registered
    # from models.user import User
    # from models.system import System
    # from models.task import Task
    # from models.progress import ProgressRecord
    # from models.notification import Notification
    # from models.whiteboard import WhiteboardItem
    # 
    # # Create all tables
    # Base.metadata.create_all(bind=engine)
    # print("✅ Database tables created successfully") 