from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from utils.database import get_db
from utils.mock_db import mock_db

router = APIRouter()

@router.get("/")
async def get_systems():
    """Get all systems for the current user"""
    try:
        # For now, return all systems from mock database
        # In a real app, you'd filter by user_id
        systems = list(mock_db.systems.values())
        
        # Add task count for each system
        for system in systems:
            system['task_count'] = len([
                task for task in mock_db.tasks.values() 
                if task['system_id'] == system['id']
            ])
        
        return systems
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch systems: {str(e)}"
        )

@router.post("/")
async def create_system(system_data: dict):
    """Create a new system"""
    try:
        system_id = mock_db.system_id_counter
        system = {
            "id": system_id,
            "user_id": 1,  # For demo, always use user 1
            "name": system_data.get("name", "New System"),
            "description": system_data.get("description", ""),
            "color": system_data.get("color", "#3B82F6"),
            "icon": system_data.get("icon", "target"),
            "is_active": system_data.get("is_active", True),
            "is_public": system_data.get("is_public", False),
            "cycle_type": system_data.get("cycle_type", "daily"),
            "cycle_settings": system_data.get("cycle_settings", {}),
            "created_at": "2025-08-16T10:00:00Z",
            "updated_at": "2025-08-16T10:00:00Z"
        }
        
        mock_db.systems[system_id] = system
        mock_db.system_id_counter += 1
        
        return system
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create system: {str(e)}"
        )

@router.get("/{system_id}")
async def get_system(system_id: int):
    """Get a specific system"""
    try:
        system = mock_db.systems.get(system_id)
        if not system:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="System not found"
            )
        return system
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch system: {str(e)}"
        )

@router.put("/{system_id}")
async def update_system(system_id: int, system_data: dict):
    """Update a system"""
    try:
        system = mock_db.systems.get(system_id)
        if not system:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="System not found"
            )
        
        # Update fields
        for key, value in system_data.items():
            if key in system:
                system[key] = value
        
        system["updated_at"] = "2025-08-16T10:00:00Z"
        
        return system
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to update system: {str(e)}"
        )

@router.delete("/{system_id}")
async def delete_system(system_id: int):
    """Delete a system"""
    try:
        system = mock_db.systems.get(system_id)
        if not system:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="System not found"
            )
        
        del mock_db.systems[system_id]
        return {"message": "System deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to delete system: {str(e)}"
        ) 