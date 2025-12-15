from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.db.models import Attendance

router = APIRouter()

@router.get("/logs")
def get_logs(db: Session = Depends(get_db)):
    return db.query(Attendance).all()
