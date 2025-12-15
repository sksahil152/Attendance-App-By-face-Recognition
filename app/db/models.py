from sqlalchemy import Column, Integer, String, Date, Time, ForeignKey, JSON
from sqlalchemy.orm import relationship
from app.db.session import Base

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    roll_no = Column(String(50), unique=True)
    class_name = Column(String(50))
    folder_path = Column(String(255))

    embeddings = relationship("Embedding", back_populates="student")
    attendance = relationship("Attendance", back_populates="student")


class Embedding(Base):
    __tablename__ = "embeddings"

    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    vector = Column(JSON)

    student = relationship("Student", back_populates="embeddings")


class Attendance(Base):
    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    date = Column(Date)
    time = Column(Time)
    source = Column(String(50))

    student = relationship("Student", back_populates="attendance")
