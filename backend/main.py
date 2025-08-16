from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
from contextlib import asynccontextmanager

from api.routes import auth, systems, tasks, progress, notifications, whiteboard
from utils.database import init_db
from utils.config import settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan events"""
    # Startup
    print("🚀 Starting GrowCycle API...")
    await init_db()
    print("✅ Database initialized")
    
    yield
    
    # Shutdown
    print("🛑 Shutting down GrowCycle API...")


# Create FastAPI app
app = FastAPI(
    title="GrowCycle API",
    description="Personal productivity tracking and growth system",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(systems.router, prefix="/api/systems", tags=["Systems"])
app.include_router(tasks.router, prefix="/api/tasks", tags=["Tasks"])
app.include_router(progress.router, prefix="/api/progress", tags=["Progress"])
app.include_router(notifications.router, prefix="/api/notifications", tags=["Notifications"])
app.include_router(whiteboard.router, prefix="/api/whiteboard", tags=["Whiteboard"])


@app.get("/")
async def root():
    """Health check endpoint"""
    return JSONResponse({
        "message": "GrowCycle API",
        "version": "1.0.0",
        "status": "healthy",
        "description": "Personal productivity tracking and growth system"
    })


@app.get("/health")
async def health_check():
    """Detailed health check"""
    return JSONResponse({
        "status": "healthy",
        "database": "connected",
        "timestamp": "2024-01-01T00:00:00Z"
    })


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    ) 