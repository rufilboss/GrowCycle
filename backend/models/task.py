from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, ForeignKey, Time, JSON
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from utils.database import Base


class Task(Base):
    """Task model - represents individual tasks within a system"""
    
    __tablename__ = "tasks"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    system_id = Column(Integer, ForeignKey("systems.id"), nullable=False)
    
    # Task details
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    priority = Column(String(20), default="medium")  # low, medium, high, urgent
    
    # Scheduling
    start_time = Column(Time, nullable=True)
    end_time = Column(Time, nullable=True)
    duration_minutes = Column(Integer, nullable=True)
    
    # Task configuration
    is_recurring = Column(Boolean, default=False)
    recurrence_pattern = Column(JSON, default={})  # For recurring tasks
    is_active = Column(Boolean, default=True)
    
    # Task type
    task_type = Column(String(20), default="task")  # task, habit, goal, reminder
    
    # Visual settings
    color = Column(String(7), nullable=True)  # Override system color
    icon = Column(String(50), nullable=True)  # Override system icon
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="tasks")
    system = relationship("System", back_populates="tasks")
    progress_records = relationship("ProgressRecord", back_populates="task", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Task(id={self.id}, title='{self.title}', system_id={self.system_id})>" 