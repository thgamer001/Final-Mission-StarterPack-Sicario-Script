# =====================================================
#  personnel/show_members.py — คนรับผิดชอบ: SHIN
#  หน้าที่: แสดงรายชื่อลูกน้องทั้งหมดในแฟมิลี่
# =====================================================
from data import family_members

def show_members():
    for person in family_members:
        print(f"ชื่อ: {person['name']} , ตำแหน่ง: {person['role']} , ความโหด: {person['power']} , อาวุธ: {person['equipment']}")
#   - print ข้อมูลลูกน้องทุกคนใน family_members บรรทัดละคน (ชื่อ, ตำแหน่ง, ความโหด, อาวุธ)


# ทดสอบเฉพาะไฟล์ตัวเอง: พิมพ์  python -m personnel.show_members
# if __name__ == "__main__":
#     show_members()   # ต้องเห็น Tony กับ Luigi คนละบรรทัด
