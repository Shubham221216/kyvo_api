from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
from app.db.database import Base

class PitchDeckRequest(Base):
    __tablename__ = "pitch_deck_requests"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)

    full_name = Column(String(120), nullable=False, index=True)
    email = Column(String(120), nullable=False, index=True)
    company = Column(String(150), nullable=False, index=True)

    investment_range = Column(String(50), nullable=False, index=True)
    linkedin_url = Column(Text, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
