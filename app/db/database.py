from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.core.config import settings
import urllib.parse

# Build MySQL connection for Hostinger
password = urllib.parse.quote_plus(settings.DB_PASSWORD)

DATABASE_URL = f"mysql+pymysql://{settings.DB_USER}:{password}@{settings.DB_HOST}:3306/{settings.DB_NAME}"

engine = create_engine(DATABASE_URL, pool_pre_ping=True)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
