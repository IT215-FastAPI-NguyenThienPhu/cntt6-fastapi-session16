# Phần 1: Lỗi cấu hình
# 1. Lỗi cấu hình quan hệ Một - Một (Nhân viên - Thiết bị)
# - Vị trí dòng lỗi: Trong lớp Employee, dòng biến "device"
# - Nguyên nhân: Mặc định hệ thống hiểu đây là quan hệ Một - Nhiều, cho phép một nhân viên liên kết với nhiều thiết bị
# - Khắc phục: Thêm tham số tắt chế độ danh sách (uselist=False) ở lớp Employee và thêm ràng buộc duy nhất vào khóa ngoại ở lớp Device
# 2. Lỗi liên kết ngược trong quan hệ Một - Nhiều (Phòng ban - Nhân viên)
# - Vị trí dòng lỗi: Trong lớp Department, dòng biến "employees"
# - Nguyên nhân: Tham số liên kết ngược đang trỏ nhầm vào tên cột khóa ngoại (department_id) thay vì trỏ vào tên biến liên kết ở lớp department
# 3. Lỗi thiếu bảng trung gian trong quan hệ Nhiều - Nhiều (Nhân viên - Dự án)
# - Vị trí dòng lỗi: Trong cả hai lớp Employee (biến projects) và Project (biến employees)
# - Nguyên nhân: Thiếu tham số khai báo bảng kết nối trung gian, khiến hệ thống không tìm được cách liên kết dữ liệu giữa hai thực thể
# - Khắc phục: Thêm tham số chỉ định bảng secondary=employee_project vào cấu hình liên kết của cả hai lớp


# Phần 2 code

from sqlalchemy import Column, Integer, String, ForeignKey, Table
from sqlalchemy.orm import relationship
from database import Base

employee_project = Table(
    "employee_project",
    Base.metadata,
    Column("employee_id", Integer, ForeignKey("employees.id"), primary_key=True),
    Column("project_id", Integer, ForeignKey("projects.id"), primary_key=True)
)

class Department(Base):
    __tablename__ = "departments"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False) 
    employees = relationship("Employee", back_populates="department")

class Employee(Base):
    __tablename__ = "employees"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    department_id = Column(Integer, ForeignKey("departments.id"))
    department = relationship("Department", back_populates="employees")
    device = relationship("Device", back_populates="employee", uselist=False)
    projects = relationship("Project", secondary=employee_project, back_populates="employees")

class Device(Base):
    __tablename__ = "devices"
    id = Column(Integer, primary_key=True, index=True)
    serial_number = Column(String(50), unique=True, nullable=False)
    employee_id = Column(Integer, ForeignKey("employees.id"), unique=True)
    employee = relationship("Employee", back_populates="device")

class Project(Base):
    __tablename__ = "projects"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    employees = relationship("Employee", secondary=employee_project, back_populates="projects")