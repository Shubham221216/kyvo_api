# from pydantic import BaseModel, EmailStr
# from datetime import datetime

# class MeetingBase(BaseModel):
#     name: str
#     investor_email: EmailStr
#     scheduled_date: str
#     scheduled_time: str
#     notes: str | None = None

# class MeetingCreate(MeetingBase):
#     pass  # Used for POST

# class MeetingResponse(MeetingBase):
#     id: int
#     created_at: datetime

#     class Config:
#         from_attributes = True



from pydantic import BaseModel, EmailStr
from datetime import datetime

class MeetingBase(BaseModel):
    first_name: str
    last_name: str
    role: str  # Investor, Vendor, Customer, Manufacturer, Tech Enthusiast
    investor_email: EmailStr
    phone: str
    meeting_date: str  # dd-mm-yyyy
    preferred_time: str  # dropdown
    notes: str | None = None

class MeetingCreate(MeetingBase):
    pass  # Used for POST request body

class MeetingResponse(MeetingBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
