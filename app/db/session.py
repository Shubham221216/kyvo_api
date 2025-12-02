from sqlalchemy.orm import Session
from app.db.database import SessionLocal

# DB session dependency for FastAPI routes
def get_db():
    db: Session = SessionLocal()
    try:
        yield db
    finally:
        db.close()
