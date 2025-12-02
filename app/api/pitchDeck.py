from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.pitchDeck import PitchDeckRequest
from app.schemas.pitchDeck import PitchDeckCreate, PitchDeckResponse

router = APIRouter(prefix="/pitchdeck", tags=["Pitch Deck"])

@router.post("/pitch-deck", response_model=PitchDeckResponse)
def create_pitch_request(data: PitchDeckCreate, db: Session = Depends(get_db)):
    """Investor submits a request to get pitch deck access (emails can repeat)"""

    pitch = PitchDeckRequest(
        full_name=data.full_name,
        email=data.email,
        company=data.company,
        investment_range=data.investment_range,
        linkedin_url=data.linkedin_url
    )

    try:
        db.add(pitch)
        db.commit()
        db.refresh(pitch)
        return pitch
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail="Failed to save pitch deck request")

  
    
@router.get("/pitch-deck/all")
def get_all_pitch_requests(db: Session = Depends(get_db)):
    return db.query(PitchDeckRequest).order_by(PitchDeckRequest.created_at.desc()).all()
