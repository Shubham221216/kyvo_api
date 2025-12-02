from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.admin import Admin
from app.schemas.admin import AdminCreate, AdminResponse,LoginRequest,PasswordUpdateRequest


router = APIRouter(prefix="/admins", tags=["Admin"])

@router.put("/password/{admin_id}")
def update_password(
    admin_id: int,
    data: PasswordUpdateRequest,
    db: Session = Depends(get_db)
):
    admin = db.query(Admin).filter(Admin.id == admin_id).first()

    if not admin:
        raise HTTPException(status_code=404, detail="Admin not found")

    admin.password = data.password  # simple plaintext update
    db.commit()
    return {"message": "Password updated successfully"}



@router.post("/register", response_model=AdminResponse)
def register_admin(data: AdminCreate, db: Session = Depends(get_db)):
    admin = Admin(
        first_name=data.first_name,
        last_name=data.last_name,
        email=data.email,
        phone_number=data.phone_number,
        password=data.password  # stored as plain password
    )

    db.add(admin)
    db.commit()
    db.refresh(admin)

    return admin


@router.get("/{email}", response_model=AdminResponse)
def get_admin(email: str, db: Session = Depends(get_db)):
    admin = db.query(Admin).filter(Admin.email == email).first()
    if not admin:
        raise HTTPException(status_code=404, detail="Admin not found")
    return admin


@router.post("/login")
def login_admin(data: LoginRequest, db: Session = Depends(get_db)):
    admin = db.query(Admin).filter(Admin.email == data.email).first()

    if not admin:
        raise HTTPException(status_code=404, detail="Admin not found")

    if admin.password != data.password:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    return {
        "message": "Login successful",
        "admin": {
            "id": admin.id,
            "first_name": admin.first_name,
            "last_name": admin.last_name,
            "email": admin.email,
            "phone_number": admin.phone_number
        }
    }
