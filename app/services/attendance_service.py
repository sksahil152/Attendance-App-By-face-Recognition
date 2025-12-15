# app/services/attendance_service.py

from datetime import datetime
from sqlalchemy.orm import Session
from app.db.models import Embedding, Attendance
from app.services.face_engine import engine

class AttendanceService:

    def recognize_and_mark(self, db: Session, img_bytes: bytes, filename: str, threshold=0.7):

        # TEMP file only inside RAM
        temp = f"temp_{filename}"
        with open(temp, "wb") as f:
            f.write(img_bytes)

        live_emb = engine.extract_embedding(temp)

        best = None
        best_score = -1

        for row in db.query(Embedding).all():
            score = engine.similarity(live_emb, row.vector)
            if score > best_score:
                best_score = score
                best = row.student

        if best_score < threshold:
            return None, best_score, False

        # Mark attendance
        now = datetime.now()
        record = Attendance(
            student_id=best.id,
            date=now.date(),
            time=now.time(),
            source="webcam"
        )
        db.add(record)
        db.commit()

        return best, best_score, True
