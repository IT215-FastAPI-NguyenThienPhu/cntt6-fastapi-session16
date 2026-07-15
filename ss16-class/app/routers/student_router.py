from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
# from app.services.student_service import get_all_student
import app.services.student_service as student_service
from app.schemas.student_schema import StudentCreateDTO

student_router = APIRouter(
    prefix="/students",
    tags=["Students"]
)

# Viết API ngay bên trong router
@student_router.get("/")
def get_all_student(db: Session = Depends(get_db)):
    return {
        "message": "Lấy dữ liệu thành công",
        "data": student_service.get_all_student(db)
    }

@student_router.post("/")
def create_student(student: StudentCreateDTO, db: Session =  Depends(get_db)):
    student_data = student_service.add_student(db, student)
    return {
        "message": "Đã thêm dữ liệu thành công",
        "data": student_data
    }