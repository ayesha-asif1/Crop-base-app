
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.farm import Farm
from app.schemas.farm import FarmCreate, FarmResponse

router = APIRouter(
    prefix="/farms",
    tags=["Farm Management"]
)


# Add a new farm
@router.post("/", response_model=FarmResponse)
def create_farm(farm_data: FarmCreate, db: Session = Depends(get_db)):

    new_farm = Farm(
        name=farm_data.name,
        location=farm_data.location,
        district=farm_data.district,
        total_area=farm_data.total_area,
        area_unit=farm_data.area_unit,
        description=farm_data.description
    )

    db.add(new_farm)
    db.commit()
    db.refresh(new_farm)

    return new_farm


# Get all farms
@router.get("/", response_model=list[FarmResponse])
def get_all_farms(db: Session = Depends(get_db)):

    farms = db.query(Farm).order_by(Farm.id.desc()).all()

    return farms


# Get one farm by ID
@router.get("/{farm_id}", response_model=FarmResponse)
def get_farm(farm_id: int, db: Session = Depends(get_db)):

    farm = db.query(Farm).filter(Farm.id == farm_id).first()

    if farm is None:
        raise HTTPException(
            status_code=404,
            detail="Farm not found"
        )

    return farm
