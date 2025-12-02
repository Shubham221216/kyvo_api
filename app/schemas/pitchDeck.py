from pydantic import BaseModel, EmailStr
from datetime import datetime

class PitchDeckBase(BaseModel):
    full_name: str
    email: EmailStr
    company: str
    investment_range: str
    linkedin_url: str | None = None

class PitchDeckCreate(PitchDeckBase):
    pass  # Used for POST request

class PitchDeckResponse(PitchDeckBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
