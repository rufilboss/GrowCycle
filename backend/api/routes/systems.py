from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def get_systems():
    """Get user's productivity systems"""
    return {"message": "Systems endpoint - coming soon!"}

@router.post("/")
async def create_system():
    """Create a new productivity system"""
    return {"message": "Create system endpoint - coming soon!"} 