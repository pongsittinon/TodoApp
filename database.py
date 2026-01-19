# database.py

# นำเข้าโมดูลที่จำเป็นจาก SQLAlchemy
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

# กำหนด URL สำหรับเชื่อมต่อฐานข้อมูล ในที่นี้ใช้ SQLite และสร้างไฟล์ชื่อ todos.db ในโฟลเดอร์ปัจจุบัน
SQLALCHEMY_DATABASE_URL = "sqlite:///./todos.db"

# สร้าง engine ซึ่งเปรียบเสมือนตัวกลางในการสื่อสารกับฐานข้อมูล
# connect_args={"check_same_thread": False} จำเป็นสำหรับ SQLite เมื่อใช้กับ FastAPI เพื่อให้สามารถใช้งานได้หลาย thread
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# สร้าง SessionLocal class เพื่อใช้สร้าง database session ในแต่ละ request
# autocommit=False: ไม่บันทึกข้อมูลอัตโนมัติ ต้องสั่ง commit เอง
# autoflush=False: ไม่ refresh ข้อมูลอัตโนมัติ
# bind=engine: ผูก session เข้ากับ engine ที่สร้างไว้
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# สร้าง Base class ซึ่ง model class อื่นๆ จะต้องสืบทอดจาก class นี้
Base = declarative_base()
