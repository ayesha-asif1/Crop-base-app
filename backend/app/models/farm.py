
from sqlalchemy import Column, Integer, String, Float, Text, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database.connection import Base


class Farm(Base):
    __tablename__ = "farms"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)
    location = Column(String(150), nullable=False)
    district = Column(String(100), nullable=True)

    total_area = Column(Float, nullable=False)
    area_unit = Column(String(20), default="acres")

    description = Column(Text, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Relationships
    crops = relationship(
        "FarmCrop",
        back_populates="farm",
        cascade="all, delete-orphan"
    )

    activities = relationship(
        "Activity",
        back_populates="farm",
        cascade="all, delete-orphan"
    )

    reminders = relationship(
        "Reminder",
        back_populates="farm",
        cascade="all, delete-orphan"
    )
