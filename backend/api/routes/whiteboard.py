from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def get_whiteboard_items():
    """Get user's whiteboard items"""
    return {"message": "Whiteboard endpoint - coming soon!"}

@router.post("/")
async def create_whiteboard_item():
    """Create a new whiteboard item"""
    return {"message": "Create whiteboard item endpoint - coming soon!"} 