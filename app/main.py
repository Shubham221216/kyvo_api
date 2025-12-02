from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import investor,meeting,demo_requests,pitchDeck,admin
from app.db.database import Base, engine
# Ensure models are imported so metadata knows about all tables
import app.models.demo_request  # noqa: F401
import app.models.investor  # noqa: F401
import app.models.meeting  # noqa: F401
import app.models.pitchDeck  # noqa: F401
import os

app = FastAPI(title="Kyvo Project")



# CORS configuration
# Read comma-separated origins from env CORS_ALLOW_ORIGINS, or use sensible dev defaults
_cors_env = os.getenv("CORS_ALLOW_ORIGINS", "").strip()
if _cors_env:
    ALLOWED_ORIGINS = [o.strip() for o in _cors_env.split(",") if o.strip()]
else:
    ALLOWED_ORIGINS = [
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5174",
        "https://kyvo-ai.com",
        "https://www.kyvo-ai.com",  # <--- ADD THIS (Safety for www redirects)
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ]

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "API is running 🚀"}


app.include_router(investor.router)
app.include_router(meeting.router)
app.include_router(demo_requests.router)
app.include_router(pitchDeck.router)
app.include_router(admin.router)


@app.on_event("startup")
def on_startup_create_tables():
    """Create any missing tables on startup (dev convenience)."""
    try:
        Base.metadata.create_all(bind=engine)
    except Exception:
        # Let FastAPI log the stacktrace; avoid crashing silently
        raise