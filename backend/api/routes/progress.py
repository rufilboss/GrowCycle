from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from utils.database import get_db
from utils.mock_db import mock_db

router = APIRouter()

@router.get("/")
async def get_progress():
    """Get all progress records for the current user"""
    try:
        # For now, return all progress records from mock database
        # In a real app, you'd filter by user_id
        progress_records = list(mock_db.progress_records.values())
        return progress_records
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch progress records: {str(e)}"
        )

@router.post("/")
async def record_progress(progress_data: dict):
    """Record new progress"""
    try:
        progress_id = mock_db.progress_id_counter
        progress = {
            "id": progress_id,
            "user_id": 1,  # For demo, always use user 1
            "system_id": progress_data.get("system_id", 1),
            "task_id": progress_data.get("task_id", 1),
            "date": progress_data.get("date", "2025-08-16"),
            "is_completed": progress_data.get("is_completed", False),
            "completion_time": progress_data.get("completion_time"),
            "progress_percentage": progress_data.get("progress_percentage", 0.0),
            "time_spent_minutes": progress_data.get("time_spent_minutes", 0),
            "quality_rating": progress_data.get("quality_rating"),
            "notes": progress_data.get("notes"),
            "mood_rating": progress_data.get("mood_rating"),
            "energy_level": progress_data.get("energy_level"),
            "meta_data": progress_data.get("meta_data", {}),
            "created_at": "2025-08-16T10:00:00Z",
            "updated_at": "2025-08-16T10:00:00Z"
        }
        
        mock_db.progress_records[progress_id] = progress
        mock_db.progress_id_counter += 1
        
        return progress
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to record progress: {str(e)}"
        )

@router.get("/date/{date}")
async def get_progress_by_date(date: str):
    """Get progress records for a specific date"""
    try:
        progress_records = [
            record for record in mock_db.progress_records.values()
            if record.get("date") == date
        ]
        return progress_records
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch progress for date: {str(e)}"
        )

@router.get("/{progress_id}")
async def get_progress_record(progress_id: int):
    """Get a specific progress record"""
    try:
        progress = mock_db.progress_records.get(progress_id)
        if not progress:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Progress record not found"
            )
        return progress
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to fetch progress record: {str(e)}"
        )

@router.put("/{progress_id}")
async def update_progress(progress_id: int, progress_data: dict):
    """Update a progress record"""
    try:
        progress = mock_db.progress_records.get(progress_id)
        if not progress:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Progress record not found"
            )
        
        # Update fields
        for key, value in progress_data.items():
            if key in progress:
                progress[key] = value
        
        progress["updated_at"] = "2025-08-16T10:00:00Z"
        
        return progress
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to update progress record: {str(e)}"
        )

@router.delete("/{progress_id}")
async def delete_progress(progress_id: int):
    """Delete a progress record"""
    try:
        progress = mock_db.progress_records.get(progress_id)
        if not progress:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Progress record not found"
            )
        
        del mock_db.progress_records[progress_id]
        return {"message": "Progress record deleted successfully"}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to delete progress record: {str(e)}"
        ) 