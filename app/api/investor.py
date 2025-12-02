from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.investor import Investor
from app.schemas.investor import InvestorCreate, InvestorResponse

router = APIRouter(prefix="/investor", tags=["Weight Log"])

@router.post("/investors", response_model=InvestorResponse)
def create_investor(data: InvestorCreate, db: Session = Depends(get_db)):
    investor = Investor(
        full_name=data.full_name,
        email=data.email,
        company=data.company,
        investment_range=data.investment_range,
        linkedin_url=data.linkedin_url
    )
    try:
        db.add(investor)
        db.commit()
        db.refresh(investor)
        return investor
    except:
        db.rollback()
        raise HTTPException(status_code=400, detail="Email already exists")
    

@router.get("/investors/{email}")
def get_investor(email: str, db: Session = Depends(get_db)):
    investor = db.query(Investor).filter(Investor.email == email).first()
    if not investor:
        raise HTTPException(status_code=404, detail="Investor not found")
    return investor
