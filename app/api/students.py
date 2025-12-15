# app/api/students.py

from fastapi import APIRouter, UploadFile, File, Form, Depends
from sqlalchemy.orm import Session
from app.services.student_service import StudentService
from app.db.session import get_db

router = APIRouter()
service = StudentService()

@router.post("/register")
async def register_student(
    name: str = Form(...),
    roll_no: str = Form(...),
    class_name: str = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    # Read file content directly (NO TEMP FILE)
    img_bytes = await file.read()

    student = service.register(
        db=db,
        name=name,
        roll_no=roll_no,
        class_name=class_name,
        img_bytes=img_bytes,
        filename=file.filename
    )

    return {
        "message": "Registered",
        "student_id": student.id
    }
