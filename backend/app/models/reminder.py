
from sqlalchemy import Column, Integer, String, Text, Date, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database.connection import Base


class Reminder(Base):
    __tablename__ = "reminders"

    id = Column(Integer, primary_key=True, index=True)

    farm_id = Column(
        Integer,
        ForeignKey("farms.id", ondelete="CASCADE"),
        nullable=False
    )

    crop_id = Column(
        Integer,
        ForeignKey("farm_crops.id", ondelete="SET NULL"),
        nullable=True
    )

    title = Column(String(150), nullable=False)
    reminder_type = Column(String(50), nullable=False)

    due_date = Column(Date, nullable=False)

    is_completed = Column(Boolean, default=False)

    notes = Column(Text, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    farm = relationship("Farm", back_populates="reminders")
    crop = relationship("FarmCrop", back_populates="reminders")
