# =====================================================
#  personnel/search_member.py — คนรับผิดชอบ: SHIN
#  หน้าที่: ค้นหาลูกน้องจากชื่อ
# =====================================================
from data import family_members

def search_member(target_name):
    for person in family_members:
        if person["name"].lower() == target_name.lower():
            return person
        return None


# ทดสอบเฉพาะไฟล์ตัวเอง: พิมพ์  python -m personnel.search_member
# if __name__ == "__main__":
#     print(search_member("tony"))        # ต้องได้ dict ของ Tony (พิมพ์เล็กก็ต้องเจอ)
#     print(search_member("ไม่มีคนนี้"))    # ต้องได้ None
