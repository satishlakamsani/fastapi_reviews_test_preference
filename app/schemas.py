from pydantic import BaseModel, ConfigDict
from typing import Optional, Literal
from datetime import datetime

class PreferenceBase(BaseModel):
    customer_id: int
    preference: Literal["save", "dontsave", "rtbf"]

class PreferenceCreate(PreferenceBase):
    pass

class Preference(PreferenceBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

class ReviewBase(BaseModel):
    customer_id: int
    review: Optional[str] = None
    liked: Optional[bool] = None
    rating: Optional[int] = None  # 1-5

class ReviewCreate(ReviewBase):
    pass

class Review(ReviewBase):
    id: int
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)
