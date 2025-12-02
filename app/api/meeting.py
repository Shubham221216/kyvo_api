from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.meeting import Meeting
from app.schemas.meeting import MeetingCreate, MeetingResponse

router = APIRouter(prefix="/meeting", tags=["Weight Log"])


@router.post("/schedule-meetings", response_model=MeetingResponse)
def create_meeting(data: MeetingCreate, db: Session = Depends(get_db)):
    # Enforce one meeting per email per day
    existing_for_user = db.query(Meeting).filter(
        Meeting.investor_email == data.investor_email,
        Meeting.meeting_date == data.meeting_date,
    ).first()

    if existing_for_user:
        raise HTTPException(
            status_code=409,
            detail=f"You already have a meeting scheduled on {data.meeting_date}"
        )

    
    #Check for time conflict
    conflict = db.query(Meeting).filter(
        Meeting.meeting_date == data.meeting_date,
        Meeting.preferred_time == data.preferred_time
    ).first()

    if conflict:
        raise HTTPException(
            status_code=409,
            detail=f"Slot {data.meeting_date} at {data.preferred_time} is already booked"
        )

    # 2️⃣ Save meeting if no conflict
    meeting = Meeting(
        first_name=data.first_name,
        last_name=data.last_name,
        role=data.role,
        investor_email=data.investor_email,
        phone=data.phone,
        meeting_date=data.meeting_date,
        preferred_time=data.preferred_time,
        notes=data.notes
    )

    db.add(meeting)
    db.commit()
    db.refresh(meeting)

    return meeting

@router.get("/meetings/all")
def get_all_meetings(db: Session = Depends(get_db)):
    return db.query(Meeting).all()


@router.get("/meetings/{email}")
def get_meetings(email: str, db: Session = Depends(get_db)):
    meetings = db.query(Meeting).filter(Meeting.investor_email == email).all()
    print("Meetings>>",meetings)
    if not meetings:
        raise HTTPException(status_code=404, detail="No meetings found")
    return meetings