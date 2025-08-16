from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, ForeignKey, JSON
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from utils.database import Base


class System(Base):
    """Productivity system model - represents a user's organized set of tasks/habits"""
    
    __tablename__ = "systems"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    name = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    color = Column(String(7), default="#3B82F6")  # Hex color code
    icon = Column(String(50), default="target")  # Icon name
    
    # System configuration
    is_active = Column(Boolean, default=True)
    is_public = Column(Boolean, default=False)
    cycle_type = Column(String(20), default="daily")  # daily, weekly, monthly
    
    # Cycle settings
    cycle_settings = Column(JSON, default={})  # Flexible settings for different cycle types
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="systems")
    tasks = relationship("Task", back_populates="system", cascade="all, delete-orphan")
    progress_records = relationship("ProgressRecord", back_populates="system", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<System(id={self.id}, name='{self.name}', user_id={self.user_id})>" 