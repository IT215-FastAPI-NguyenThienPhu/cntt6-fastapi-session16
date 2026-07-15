from database import Base
from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship

# Bảng student
class StudentModel(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    age = Column(Integer, nullable=False)

    #  Liên kết theo chiều xuôi
    profile = relationship("ProfileModel", back_populates="student", uselist=False)

# Tạo thêm bảng profile
class ProfileModel(Base):
    __tablename__ = "profiles"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    bio = Column(String(100), nullable=False)

    # Viết khóa ngoại
    student_id = Column(Integer, ForeignKey("students.id"), unique=True)

    #  Liên kết theo chiều ngược
    student = relationship("StudentModel", back_populates="profile")
# Mối quan hệ 1 - 1


# Yêu cầu 1: Tạo bảng Department lên kết với bảng student với mối quan hệ 1 - N
# 1 Khoa sẽ có nhiều sinh viên

# Yêu cầu 2: Tạo bảng course (khóa học) liên kết với bảng student mối quan hệ N - N
# 1 sinh viên học được nhiều khóa học, 1 khóa học có nhiều sinh viên