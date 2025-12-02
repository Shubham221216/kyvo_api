from pydantic import BaseModel, EmailStr
from datetime import datetime

class InvestorBase(BaseModel):
    full_name: str
    email: EmailStr
    company: str
    investment_range: str
    linkedin_url: str | None = None

class InvestorCreate(InvestorBase):
    pass  # used for POST request body

class InvestorResponse(InvestorBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
