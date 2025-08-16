from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, ForeignKey, Float, JSON, Date
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from utils.database import Base


class ProgressRecord(Base):
    """Progress tracking model - records task completion and progress"""
    
    __tablename__ = "progress_records"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    system_id = Column(Integer, ForeignKey("systems.id"), nullable=False)
    task_id = Column(Integer, ForeignKey("tasks.id"), nullable=False)
    
    # Progress details
    date = Column(Date, nullable=False, index=True)
    is_completed = Column(Boolean, default=False)
    completion_time = Column(DateTime(timezone=True), nullable=True)
    
    # Progress metrics
    progress_percentage = Column(Float, default=0.0)  # 0.0 to 100.0
    time_spent_minutes = Column(Integer, default=0)
    quality_rating = Column(Integer, nullable=True)  # 1-5 scale
    
    # Notes and reflections
    notes = Column(Text, nullable=True)
    mood_rating = Column(Integer, nullable=True)  # 1-5 scale
    energy_level = Column(Integer, nullable=True)  # 1-5 scale
    
    # Additional data
    meta_data = Column(JSON, default={})  # Flexible additional data (renamed from metadata)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="progress_records")
    system = relationship("System", back_populates="progress_records")
    task = relationship("Task", back_populates="progress_records")
    
    def __repr__(self):
        return f"<ProgressRecord(id={self.id}, task_id={self.task_id}, date={self.date}, completed={self.is_completed})>" 