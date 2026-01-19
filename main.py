# นำเข้า FastAPI สำหรับสร้าง API
# Depends ใช้สำหรับ Dependency Injection
# HTTPException ใช้จัดการ error เช่น 404
from fastapi import FastAPI, Depends, HTTPException

# Session ใช้สำหรับติดต่อฐานข้อมูลผ่าน SQLAlchemy
from sqlalchemy.orm import Session

# Annotated ใช้ระบุ type พร้อม dependency
from typing import Annotated

# import models และ class Todos
import models
from models import Todos

# import engine และ SessionLocal จาก database
from database import engine, SessionLocal

# สร้าง FastAPI application
app = FastAPI()

# สร้างตารางในฐานข้อมูลจาก models (ถ้ายังไม่มี)
models.Base.metadata.create_all(bind=engine)

# ---------------- Database Dependency ----------------
# ฟังก์ชันสำหรับสร้างและปิด database session
def get_db():
    db = SessionLocal()   # เปิด session
    try:
        yield db          # ส่ง session ให้ endpoint ใช้งาน
    finally:
        db.close()        # ปิด session เมื่อใช้งานเสร็จ

# ---------------- GET ALL ----------------
# ดึงข้อมูล Todo ทั้งหมดจากฐานข้อมูล
@app.get("/todos")
def read_all(db: Annotated[Session, Depends(get_db)]):
    return db.query(Todos).all()

# ---------------- GET BY ID ----------------
# ดึงข้อมูล Todo ตาม id ที่ระบุ
@app.get("/todos/{todo_id}")
def read_todo(todo_id: int, db: Annotated[Session, Depends(get_db)]):
    # ค้นหา Todo ตาม id
    todo = db.query(Todos).filter(Todos.id == todo_id).first()

    # ถ้าไม่พบข้อมูล ให้ส่ง error 404
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    return todo

# ---------------- POST ----------------
# เพิ่ม Todo ใหม่ลงในฐานข้อมูล
@app.post("/todos")
def create_todo(
    title: str,
    description: str,
    priority: int,
    db: Annotated[Session, Depends(get_db)]
):
    # สร้าง object Todo ใหม่
    new_todo = Todos(
        title=title,
        description=description,
        priority=priority,
        complete=False   # ค่าเริ่มต้นคือยังไม่เสร็จ
    )

    # เพิ่มข้อมูลลง session
    db.add(new_todo)
    db.commit()          # บันทึกข้อมูลลงฐานข้อมูล
    db.refresh(new_todo) # ดึงข้อมูลล่าสุด (รวม id)

    return new_todo

# ---------------- PUT ----------------
# แก้ไขข้อมูล Todo ตาม id
@app.put("/todos/{todo_id}")
def update_todo(
    todo_id: int,
    title: str,
    description: str,
    priority: int,
    complete: bool,
    db: Annotated[Session, Depends(get_db)]
):
    # ค้นหา Todo ตาม id
    todo = db.query(Todos).filter(Todos.id == todo_id).first()

    # ถ้าไม่พบข้อมูล
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    # แก้ไขข้อมูล
    todo.title = title
    todo.description = description
    todo.priority = priority
    todo.complete = complete

    # บันทึกการแก้ไข
    db.commit()

    return todo

# ---------------- DELETE ----------------
# ลบ Todo ตาม id
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int, db: Annotated[Session, Depends(get_db)]):
    # ค้นหา Todo ตาม id
    todo = db.query(Todos).filter(Todos.id == todo_id).first()

    # ถ้าไม่พบข้อมูล
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    # ลบข้อมูล
    db.delete(todo)
    db.commit()

    return {"message": "Todo deleted successfully"}