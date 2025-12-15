from fastapi import APIRouter, UploadFile, File, Depends, Query
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.services.attendance_service import AttendanceService

router = APIRouter()
service = AttendanceService()

@router.post("/recognize")
async def recognize_student(
    file: UploadFile = File(...),
    threshold: float = Query(0.70),
    db: Session = Depends(get_db)
):

    # Read uploaded bytes
    img_bytes = await file.read()

    # Pass bytes + filename to service
    student, score, marked = service.recognize_and_mark(
        db=db,
        img_bytes=img_bytes,
        filename=file.filename,
        threshold=threshold
    )

    if student:
        return {
            "identified": True,
            "name": student.name,
            "roll_no": student.roll_no,
            "similarity": score,
            "attendance_marked": marked
        }

    return {
        "identified": False,
        "similarity": score
    }
