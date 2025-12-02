from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
from app.db.database import Base

class DemoRequest(Base):
    __tablename__ = "demo_requests"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)

    first_name = Column(String(80), nullable=False, index=True)
    last_name = Column(String(80), nullable=False, index=True)
    
    investor_email = Column(String(120), nullable=False, unique=True, index=True)
    
    phone = Column(String(20), nullable=True, index=True)

    roles = Column(String(200), nullable=False, index=True)
    # Example: "investor,vendor,customer"

    requested_at = Column(DateTime(timezone=True), server_default=func.now())
    created_at = Column(DateTime(timezone=True), server_default=func.now())
