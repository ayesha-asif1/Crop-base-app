
from sqlalchemy import Column, Integer, String, Float, Date, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database.connection import Base


class FarmCrop(Base):
    __tablename__ = "farm_crops"

    id = Column(Integer, primary_key=True, index=True)

    farm_id = Column(
        Integer,
        ForeignKey("farms.id", ondelete="CASCADE"),
        nullable=False
    )

    crop_name = Column(String(100), nullable=False)
    variety = Column(String(100), nullable=True)

    area = Column(Float, nullable=False)
    planting_date = Column(Date, nullable=False)
    expected_harvest_date = Column(Date, nullable=True)

    status = Column(String(30), default="growing")

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    farm = relationship("Farm", back_populates="crops")

    activities = relationship(
        "Activity",
        back_populates="crop"
    )

    reminders = relationship(
        "Reminder",
        back_populates="crop"
    )
