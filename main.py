import streamlit as st
import os
import pandas as pd
from datetime import datetime

# ตั้งค่าที่เก็บไฟล์ให้เป็นตำแหน่งที่แน่นอน
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ATTENDANCE_DIR = os.path.join(BASE_DIR, "attendance_record")
LOG_DIR = os.path.join(BASE_DIR, "log")
os.makedirs(ATTENDANCE_DIR, exist_ok=True)
os.makedirs(LOG_DIR, exist_ok=True)

# สร้างชื่อไฟล์ตามวันที่
current_date = datetime.now().strftime("%d%m%Y")
attendance_file = os.path.join(ATTENDANCE_DIR, f"attendance_{current_date}.txt")
log_file = os.path.join(LOG_DIR, f"log_{current_date}.txt")

# สร้างไฟล์ใหม่ถ้าไม่มี
if not os.path.exists(attendance_file):
    with open(attendance_file, "w") as f:
        f.write(f"[Attendance at {datetime.now().strftime('%d/%m/%Y')}]")

if not os.path.exists(log_file):
    with open(log_file, "w") as f:
        f.write(f"[Log session {datetime.now().strftime('%d/%m/%Y')}]")

# โหลดข้อมูลจากไฟล์
attendance_data = []
with open(attendance_file, "r") as f:
    attendance_data = [line.strip() for line in f.readlines()[1:]]

log_data = []
with open(log_file, "r") as f:
    log_data = [line.strip() for line in f.readlines()[1:]]

def add_record(student_id):
    timestamp = datetime.now().strftime("%H:%M:%S %d-%m-%Y")

    # เพิ่มข้อมูลลงใน attendance_data และทำการ sort
    attendance_data.append(student_id)
    attendance_data.sort()

    # เขียนข้อมูล attendance ใหม่ทั้งหมดเพื่อให้เรียงลำดับ
    with open(attendance_file, "w") as f:
        f.write(f"[Attendance at {datetime.now().strftime('%d/%m/%Y')}]")
        for id in attendance_data:
            f.write(f"{id}\n")

    # Append ข้อมูลในไฟล์ log
    with open(log_file, "a") as f:
        index = len(log_data) + 1
        f.write(f"{index}\t{student_id}\t{timestamp}\n")

    st.success("บันทึกข้อมูลเรียบร้อยแล้ว!")

# Frontend
st.title("ระบบเช็คชื่อเข้าเรียน")
st.write("กรุณากรอกรหัสนักศึกษา 4 หลักท้ายในช่องข้อความด้านล่าง")

student_id = st.text_input("รหัสนักศึกษา", max_chars=4, placeholder="กรอกเฉพาะ 4 หลักสุดท้าย")
submit = st.button("ยืนยัน")

if submit:
    # ตรวจสอบความถูกต้องของรหัส
    if len(student_id) != 4 or not student_id.isdigit():
        st.error("กรุณากรอกรหัสนักศึกษาให้ถูกต้อง (4 หลักสุดท้ายเท่านั้น)")
    elif student_id in attendance_data:
        st.error("รหัสนักศึกษานี้ถูกบันทึกไปแล้ว")
    else:
        add_record(student_id)
        log_data.append(f"{len(log_data) + 1}\t{student_id}\t{datetime.now().strftime('%H:%M:%S %d-%m-%Y')}")

# แสดงข้อมูล log สำหรับไฟล์ปัจจุบัน
if os.path.exists(log_file):
    with open(log_file, "r") as f:
        log_data = [line.strip() for line in f.readlines()[1:]]

    if log_data:
        log_df = pd.DataFrame(
            [line.split("\t") for line in log_data],
            columns=["ลำดับ", "Student ID", "Timestamp"]
        )
        log_df = log_df.drop(columns=["ลำดับ"])

        # ใช้ CSS เพื่อปรับแต่งสีของตาราง
        st.write(f"### บันทึกการเช็คชื่อ ({datetime.now().strftime('%d/%m/%Y')})")
        st.markdown(
            """
            <style>
            .custom-table {
                margin: 0 auto;
                border-collapse: collapse;
                width: 100%;
            }
            .custom-table th, .custom-table td {
                border: 1px solid #ddd;
                padding: 8px;
            }
            .custom-table th {
                background-color: #4CAF50;
                color: white;
            }
            .custom-table tr:nth-child(even) {
                background-color: #f2f2f2;
            }
            .custom-table tr:hover {
                background-color: #ddd;
            }
            </style>
            """,
            unsafe_allow_html=True
        )

        # แสดงตารางในรูป HTML
        st.markdown(log_df.to_html(classes='custom-table', index=False), unsafe_allow_html=True)
