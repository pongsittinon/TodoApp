# models.py

# นำเข้า Base class จากไฟล์ database.py ที่เราสร้างไว้
from database import Base
# นำเข้าเครื่องมือสำหรับสร้าง Column และประเภทข้อมูลต่างๆ จาก SQLAlchemy
from sqlalchemy import Column, Integer, String, Boolean


# สร้างคลาส Todos ซึ่งสืบทอดมาจาก Base
# คลาสนี้จะเป็นตัวแทนของตาราง (Table) ในฐานข้อมูล
class Todos(Base):
    # กำหนดชื่อตารางในฐานข้อมูล
    __tablename__ = "todos"

    # กำหนดคอลัมน์ id ให้เป็น Integer, เป็น Primary Key และสร้าง Index
    id = Column(Integer, primary_key=True, index=True)
    # กำหนดคอลัมน์ title (หัวข้อ) เป็น String
    title = Column(String)
    # กำหนดคอลัมน์ description (รายละเอียด) เป็น String
    description = Column(String)
    # กำหนดคอลัมน์ priority (ลำดับความสำคัญ) เป็น Integer
    priority = Column(Integer)
    # กำหนดคอลัมน์ complete (สถานะเสร็จสิ้น) เป็น Boolean โดยมีค่าเริ่มต้นเป็น False
    complete = Column(Boolean, default=False)  # ในฐานข้อมูลจะเก็บเป็น 0 (False) หรือ 1 (True)