from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
from app.db.database import Base

class Investor(Base):
    __tablename__ = "investors"
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(80), nullable=False)
    email = Column(String(120), unique=True, index=True, nullable=False)
    company = Column(String(120), nullable=False)
    investment_range = Column(String(50), nullable=False)
    linkedin_url = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
