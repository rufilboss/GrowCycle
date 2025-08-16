from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, ForeignKey, JSON, Float
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from utils.database import Base


class WhiteboardItem(Base):
    """Whiteboard item model for digital whiteboard feature"""
    
    __tablename__ = "whiteboard_items"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Item details
    item_type = Column(String(50), default="note")  # note, quote, task, goal, reminder
    title = Column(String(200), nullable=True)
    content = Column(Text, nullable=False)
    
    # Visual properties
    color = Column(String(7), default="#FFFFFF")  # Background color
    text_color = Column(String(7), default="#000000")  # Text color
    font_size = Column(Integer, default=14)
    font_weight = Column(String(20), default="normal")  # normal, bold
    
    # Position and size
    position_x = Column(Float, default=0.0)
    position_y = Column(Float, default=0.0)
    width = Column(Float, default=200.0)
    height = Column(Float, default=150.0)
    
    # Styling
    is_pinned = Column(Boolean, default=False)
    is_archived = Column(Boolean, default=False)
    
    # Additional data
    meta_data = Column(JSON, default={})  # Flexible additional properties (renamed from metadata)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    user = relationship("User", back_populates="whiteboard_items")
    
    def __repr__(self):
        return f"<WhiteboardItem(id={self.id}, type='{self.item_type}', user_id={self.user_id})>" 