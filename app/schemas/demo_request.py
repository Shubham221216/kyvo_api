from pydantic import BaseModel, EmailStr
from datetime import datetime

class DemoRequestBase(BaseModel):
    first_name: str
    last_name: str
    investor_email: EmailStr
    phone: str | None = None
    roles: str
    # Example: "investor,vendor,customer"

class DemoRequestCreate(DemoRequestBase):
    pass  # Used for POST request

class DemoRequestResponse(DemoRequestBase):
    id: int
    requested_at: datetime
    created_at: datetime

    class Config:
        from_attributes = True
