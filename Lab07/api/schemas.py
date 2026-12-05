from typing import Literal
from pydantic import BaseModel, Field


class CarIn(BaseModel):
    model: Literal["Alto", "City IVTEC", "Civic", "Corolla GLI", "Cultus VXR", "Mehran VXR"]
    year: int = Field(ge=1990, le=2025, description="Manufacturing year")
    km: int = Field(ge=0, le=2_000_000, description="Mileage in km")
    fuel: Literal["Petrol", "CNG"]


class PredictionOut(BaseModel):
    estimate_lakh: float
    estimate_pkr: int
    low_lakh: float
    high_lakh: float
    currency: str = "PKR"
    warning: str | None = None
