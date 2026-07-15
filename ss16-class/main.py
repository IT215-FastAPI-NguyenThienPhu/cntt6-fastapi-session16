from fastapi import FastAPI, Depends, HTTPException
from database import Base, get_db, engine
from sqlalchemy.orm import Session
# from sqlalchemy import text
from app.models.student_model import StudentModel, ProfileModel
from app.routers.student_router import student_router


app = FastAPI(
    title="Get Root"
)

Base.metadata.create_all(bind=engine)

app.include_router(student_router)

@app.get("/")
def get_root():
    return "Server đang khởi động"

# @app.get("/test-connection")
# def test_connection(db: Session = Depends(get_db)):
#     try:
#         db.execute(text('SELECT 1'))
#         return {
#             "message":"Kết nối oke!"
#         }
#     except:
#         raise HTTPException(status_code=400, detail="Kết nối KO oke!")