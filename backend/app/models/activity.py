
from sqlalchemy import Column, Integer, String, Float, Text, Date, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database.connection import Base


class Activity(Base):
    __tablename__ = "activities"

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

    activity_type = Column(String(50), nullable=False)

    quantity = Column(Float, nullable=True)
    unit = Column(String(30), nullable=True)

    activity_date = Column(Date, nullable=False)
    notes = Column(Text, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    farm = relationship("Farm", back_populates="activities")
    crop = relationship("FarmCrop", back_populates="activities")
