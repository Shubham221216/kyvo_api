# from sqlalchemy import Column, Integer, String, Text, DateTime
# from sqlalchemy.sql import func
# from app.db.database import Base

# class Meeting(Base):
#     __tablename__ = "meetings"

#     id = Column(Integer, primary_key=True, index=True, autoincrement=True)
#     name = Column(String(120), nullable=False, index=True)  # full name
    
#     investor_email = Column(String(120), nullable=False,  index=True)
    
#     scheduled_date = Column(String(30), nullable=False, index=True)
#     scheduled_time = Column(String(20), nullable=False, index=True)
    
#     notes = Column(Text, nullable=True)
    
#     created_at = Column(DateTime(timezone=True), server_default=func.now())




from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
from app.db.database import Base

class Meeting(Base):
    __tablename__ = "meetings"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)

    first_name = Column(String(80), nullable=False, index=True)
    last_name = Column(String(80), nullable=False, index=True)
    role = Column(String(50), nullable=False, index=True)

    investor_email = Column(String(120), nullable=False, index=True)
    phone = Column(String(20), nullable=False, index=True)

    meeting_date = Column(String(30), nullable=False, index=True)
    preferred_time = Column(String(20), nullable=False, index=True)

    notes = Column(Text, nullable=True)

    created_at = Column(DateTime(timezone=True), server_default=func.now())
