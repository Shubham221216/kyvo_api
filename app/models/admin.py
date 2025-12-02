from sqlalchemy import Column, Integer, String, DateTime, Text
from sqlalchemy.sql import func
from app.db.database import Base

class Admin(Base):
    __tablename__ = "admin"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    first_name = Column(String(80), nullable=False, index=True)
    last_name = Column(String(80), nullable=False, index=True)
    email = Column(String(120), nullable=False, index=True)
    phone_number = Column(String(20), nullable=False, index=True)
    password = Column(String(200), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
