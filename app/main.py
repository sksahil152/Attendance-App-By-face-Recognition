from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware   # ✅ REQUIRED
from app.api import students, recognition, logs
from app.db.models import Base
from app.db.session import engine

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],  # Angular
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(students.router,prefix="/students")          
app.include_router(recognition.router, prefix="/attendance")
app.include_router(logs.router, prefix="/attendance")
