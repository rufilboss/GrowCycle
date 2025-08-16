from fastapi import APIRouter

router = APIRouter()

@router.get("/")
async def get_tasks():
    """Get user's tasks"""
    return {"message": "Tasks endpoint - coming soon!"}

@router.post("/")
async def create_task():
    """Create a new task"""
    return {"message": "Create task endpoint - coming soon!"} 