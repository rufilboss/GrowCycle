from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def get_progress():
    """Get user's progress records"""
    return {"message": "Progress endpoint - coming soon!"}

@router.post("/")
async def record_progress():
    """Record task progress"""
    return {"message": "Record progress endpoint - coming soon!"} 