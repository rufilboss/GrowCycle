from typing import Dict, List, Optional, Any
from datetime import datetime, timedelta
import json
from utils.auth import get_password_hash

class MockDatabase:
    """In-memory mock database for development"""
    
    def __init__(self):
        self.users: Dict[int, Dict] = {}
        self.systems: Dict[int, Dict] = {}
        self.tasks: Dict[int, Dict] = {}
        self.progress_records: Dict[int, Dict] = {}
        self.notifications: Dict[int, Dict] = {}
        self.whiteboard_items: Dict[int, Dict] = {}
        
        # Auto-increment counters
        self.user_id_counter = 1
        self.system_id_counter = 1
        self.task_id_counter = 1
        self.progress_id_counter = 1
        self.notification_id_counter = 1
        self.whiteboard_id_counter = 1
        
        # Initialize with some sample data
        self._create_sample_data()
    
    def _create_sample_data(self):
        """Create sample data for testing"""
        # Create a sample user
        sample_user = {
            "id": 1,
            "email": "demo@growcycle.com",
            "username": "demo_user",
            "full_name": "Demo User",
            "hashed_password": get_password_hash("demo123"),
            "is_active": True,
            "is_verified": True,
            "bio": "Welcome to GrowCycle!",
            "timezone": "UTC",
            "notification_preferences": "{}",
            "created_at": datetime.now(),
            "updated_at": datetime.now()
        }
        self.users[1] = sample_user
        self.user_id_counter = 2
        
        # Create a sample system
        sample_system = {
            "id": 1,
            "user_id": 1,
            "name": "Morning Routine",
            "description": "My daily morning productivity system",
            "color": "#3B82F6",
            "icon": "sun",
            "is_active": True,
            "is_public": False,
            "cycle_type": "daily",
            "cycle_settings": {},
            "created_at": datetime.now(),
            "updated_at": datetime.now()
        }
        self.systems[1] = sample_system
        self.system_id_counter = 2
        
        # Create sample tasks
        sample_tasks = [
            {
                "id": 1,
                "user_id": 1,
                "system_id": 1,
                "title": "Morning Exercise",
                "description": "30 minutes of cardio",
                "priority": "high",
                "start_time": "06:00:00",
                "end_time": "06:30:00",
                "duration_minutes": 30,
                "is_recurring": True,
                "recurrence_pattern": {"type": "daily"},
                "is_active": True,
                "task_type": "habit",
                "color": "#10B981",
                "icon": "activity",
                "created_at": datetime.now(),
                "updated_at": datetime.now()
            },
            {
                "id": 2,
                "user_id": 1,
                "system_id": 1,
                "title": "Read 30 minutes",
                "description": "Personal development reading",
                "priority": "medium",
                "start_time": "07:00:00",
                "end_time": "07:30:00",
                "duration_minutes": 30,
                "is_recurring": True,
                "recurrence_pattern": {"type": "daily"},
                "is_active": True,
                "task_type": "habit",
                "color": "#8B5CF6",
                "icon": "book",
                "created_at": datetime.now(),
                "updated_at": datetime.now()
            }
        ]
        
        for task in sample_tasks:
            self.tasks[task["id"]] = task
            self.task_id_counter = max(self.task_id_counter, task["id"] + 1)
        
        # Create sample progress records
        today = datetime.now().date()
        sample_progress = [
            {
                "id": 1,
                "user_id": 1,
                "system_id": 1,
                "task_id": 1,
                "date": today,
                "is_completed": True,
                "completion_time": datetime.now(),
                "progress_percentage": 100.0,
                "time_spent_minutes": 30,
                "quality_rating": 5,
                "notes": "Great workout!",
                "mood_rating": 5,
                "energy_level": 4,
                "metadata": {},
                "created_at": datetime.now(),
                "updated_at": datetime.now()
            },
            {
                "id": 2,
                "user_id": 1,
                "system_id": 1,
                "task_id": 2,
                "date": today,
                "is_completed": False,
                "completion_time": None,
                "progress_percentage": 0.0,
                "time_spent_minutes": 0,
                "quality_rating": None,
                "notes": None,
                "mood_rating": None,
                "energy_level": None,
                "metadata": {},
                "created_at": datetime.now(),
                "updated_at": datetime.now()
            }
        ]
        
        for progress in sample_progress:
            self.progress_records[progress["id"]] = progress
            self.progress_id_counter = max(self.progress_id_counter, progress["id"] + 1)
        
        # Create sample whiteboard items
        sample_whiteboard = [
            {
                "id": 1,
                "user_id": 1,
                "item_type": "quote",
                "title": "Daily Motivation",
                "content": "The only way to do great work is to love what you do. - Steve Jobs",
                "color": "#FEF3C7",
                "text_color": "#92400E",
                "font_size": 16,
                "font_weight": "bold",
                "position_x": 100.0,
                "position_y": 100.0,
                "width": 300.0,
                "height": 150.0,
                "is_pinned": True,
                "is_archived": False,
                "metadata": {},
                "created_at": datetime.now(),
                "updated_at": datetime.now()
            }
        ]
        
        for item in sample_whiteboard:
            self.whiteboard_items[item["id"]] = item
            self.whiteboard_id_counter = max(self.whiteboard_id_counter, item["id"] + 1)

# Global mock database instance
mock_db = MockDatabase()

# Database session mock
class MockSession:
    """Mock database session"""
    
    def __init__(self):
        self.db = mock_db
    
    def query(self, model_class):
        """Mock query method"""
        return MockQuery(self.db, model_class)
    
    def add(self, obj):
        """Mock add method"""
        pass
    
    def commit(self):
        """Mock commit method"""
        pass
    
    def refresh(self, obj):
        """Mock refresh method"""
        pass
    
    def close(self):
        """Mock close method"""
        pass

class MockQuery:
    """Mock query object"""
    
    def __init__(self, db, model_class):
        self.db = db
        self.model_class = model_class
        self.filters = []
    
    def filter(self, condition):
        """Mock filter method"""
        self.filters.append(condition)
        return self
    
    def first(self):
        """Mock first method"""
        # This is a simplified implementation
        # In a real scenario, you'd parse the filter conditions
        if "User" in str(self.model_class):
            return list(self.db.users.values())[0] if self.db.users else None
        return None
    
    def all(self):
        """Mock all method"""
        if "User" in str(self.model_class):
            return list(self.db.users.values())
        elif "System" in str(self.model_class):
            return list(self.db.systems.values())
        elif "Task" in str(self.model_class):
            return list(self.db.tasks.values())
        elif "ProgressRecord" in str(self.model_class):
            return list(self.db.progress_records.values())
        elif "Notification" in str(self.model_class):
            return list(self.db.notifications.values())
        elif "WhiteboardItem" in str(self.model_class):
            return list(self.db.whiteboard_items.values())
        return []

def get_mock_db():
    """Get mock database session"""
    return MockSession() 