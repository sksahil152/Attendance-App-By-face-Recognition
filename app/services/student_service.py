# app/services/student_service.py

import os
from sqlalchemy.orm import Session
from app.db.models import Student, Embedding
from app.services.face_engine import engine

class StudentService:

    def register(self, db: Session, name, roll_no, class_name, img_bytes, filename):

        # Check duplicate roll_no
        exists = db.query(Student).filter_by(roll_no=roll_no).first()
        if exists:
            raise Exception("Roll number already exists")

        # Create folder
        folder = f"dataset/{name}"
        os.makedirs(folder, exist_ok=True)

        # Save image once (FINAL FIX)
        saved_img_path = f"{folder}/{filename}"
        with open(saved_img_path, "wb") as f:
            f.write(img_bytes)

        # Store student record
        student = Student(
            name=name,
            roll_no=roll_no,
            class_name=class_name,
            folder_path=folder
        )
        
        db.add(student)
        db.commit()
        db.refresh(student)

        # Generate embedding
        emb_vector = engine.extract_embedding(saved_img_path)

        db.add(Embedding(student_id=student.id, vector=emb_vector))
        db.commit()

        return student
