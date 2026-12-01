from datetime import datetime
import os
import pandas as pd
import streamlit as st

base_dir = os.path.dirname(os.path.abspath(__file__))
today = datetime.now()
attendance_file = os.path.join(base_dir, 'attendance_record', f'attendance_{today:%d%m%Y}.txt')
log_file = os.path.join(base_dir, 'log', f'log_{today:%d%m%Y}.txt')
attendance_header = f'[Attendance at {today:%d/%m/%Y}]\n'

for path, header in ((attendance_file, attendance_header), (log_file, f'[Log session {today:%d/%m/%Y}]\n')):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if not os.path.exists(path):
        with open(path, 'w') as f:
            f.write(header)

with open(attendance_file) as f:
    attendances = f.read().splitlines()[1:]

table_css = '''
<style>
.custom-table {margin: 0 auto; border-collapse: collapse; width: 100%;}
.custom-table th, .custom-table td {border: 1px solid #ddd; padding: 8px;}
.custom-table th {background-color: #4CAF50; color: white;}
.custom-table tr:nth-child(even) {background-color: #f2f2f2;}
.custom-table tr:hover {background-color: #ddd;}
</style>
'''

def add_record(student_id):
    attendances.append(student_id)
    with open(attendance_file, 'w') as f:
        f.write(attendance_header + ''.join(f'{i}\n' for i in sorted(attendances)))
    with open(log_file) as f:
        cnt = len(f.read().splitlines())
    with open(log_file, 'a') as f:
        f.write(f'{cnt}\t{student_id}\t{datetime.now():%H:%M:%S %d-%m-%Y}\n')
    st.success('บันทึกข้อมูลเรียบร้อยแล้ว!')

st.title('ระบบเช็คชื่อเข้าเรียน')
st.write('กรุณากรอกรหัสนักศึกษา 4 หลักท้ายในช่องข้อความด้านล่าง')
student_id = st.text_input('รหัสนักศึกษา', max_chars=4, placeholder='กรอกเฉพาะ 4 หลักสุดท้าย')

if st.button('ยืนยัน'):
    if len(student_id) != 4 or not student_id.isdigit():
        st.error('กรุณากรอกรหัสนักศึกษาให้ถูกต้อง (4 หลักสุดท้ายเท่านั้น)')
    elif student_id in attendances:
        st.error('รหัสนักศึกษานี้ถูกบันทึกไปแล้ว')
    else:
        add_record(student_id)

logs = pd.read_csv(log_file, sep='\t', skiprows=1, names=['ลำดับ', 'Student ID', 'Timestamp'], dtype=str)

if not logs.empty:
    st.write(f'### บันทึกการเช็คชื่อ ({today:%d/%m/%Y})')
    st.markdown(table_css + logs.drop(columns=['ลำดับ']).to_html(classes='custom-table', index=False), unsafe_allow_html=True)
