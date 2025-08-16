from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from utils.database import get_db
from utils.mock_db import mock_db

router = APIRouter()

@router.get("/")
async def get_tasks():
    """Get all tasks for the current user"""
    try:
        # For now, return all tasks from mock database
        # In a real app, you'd filter by user_id
        tasks = list(mock_db.tasks.values())
        return tasks
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch tasks: {str(e)}"
        )

@router.post("/")
async def create_task(task_data: dict):
    """Create a new task"""
    try:
        task_id = mock_db.task_id_counter
        task = {
            "id": task_id,
            "user_id": 1,  # For demo, always use user 1
            "system_id": task_data.get("system_id", 1),
            "title": task_data.get("title", "New Task"),
            "description": task_data.get("description", ""),
            "priority": task_data.get("priority", "medium"),
            "start_time": task_data.get("start_time"),
            "end_time": task_data.get("end_time"),
            "duration_minutes": task_data.get("duration_minutes", 30),
            "is_recurring": task_data.get("is_recurring", False),
            "recurrence_pattern": task_data.get("recurrence_pattern", {}),
            "is_active": task_data.get("is_active", True),
            "task_type": task_data.get("task_type", "task"),
            "color": task_data.get("color", "#3B82F6"),
            "icon": task_data.get("icon", "check-circle"),
            "created_at": "2025-08-16T10:00:00Z",
            "updated_at": "2025-08-16T10:00:00Z"
        }
        
        mock_db.tasks[task_id] = task
        mock_db.task_id_counter += 1
        
        return task
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to create task: {str(e)}"
        )

@router.get("/{task_id}")
async def get_task(task_id: int):
    """Get a specific task"""
    try:
        task = mock_db.tasks.get(task_id)
        if not task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )
        return task
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch task: {str(e)}"
        )

@router.put("/{task_id}")
async def update_task(task_id: int, task_data: dict):
    """Update a task"""
    try:
        task = mock_db.tasks.get(task_id)
        if not task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )
        
        # Update fields
        for key, value in task_data.items():
            if key in task:
                task[key] = value
        
        task["updated_at"] = "2025-08-16T10:00:00Z"
        
        return task
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to update task: {str(e)}"
        )

@router.delete("/{task_id}")
async def delete_task(task_id: int):
    """Delete a task"""
    try:
        task = mock_db.tasks.get(task_id)
        if not task:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Task not found"
            )
        
        del mock_db.tasks[task_id]
        return {"message": "Task deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to delete task: {str(e)}"
        ) 