from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def get_notifications():
    """Get user's notifications"""
    return {"message": "Notifications endpoint - coming soon!"}

@router.post("/")
async def create_notification():
    """Create a new notification"""
    return {"message": "Create notification endpoint - coming soon!"} 