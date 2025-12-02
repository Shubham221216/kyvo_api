from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.demo_request import DemoRequest
from app.schemas.demo_request import DemoRequestCreate, DemoRequestResponse

# router = APIRouter()
router = APIRouter(prefix="/demo-requests", tags=["Weight Log"])


@router.post("/demo", response_model=DemoRequestResponse)
def create_demo_request(data: DemoRequestCreate, db: Session = Depends(get_db)):
    demo = DemoRequest(**data.dict())
    db.add(demo)
    db.commit()
    db.refresh(demo)
    return demo


@router.get("/demo/{email}")
def get_demo_requests(email: str, db: Session = Depends(get_db)):
    return db.query(DemoRequest).filter(DemoRequest.investor_email == email).all()

@router.get("/demo-all")
def get_all_demo_requests(db: Session = Depends(get_db)):
    print("Fetching all demo requests")
    demo = db.query(DemoRequest).all()
    print("Demo Requests>>",demo)

    return demo