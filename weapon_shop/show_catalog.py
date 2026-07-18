# =====================================================
#  weapon_shop/show_catalog.py — คนรับผิดชอบ: Pao
#  หน้าที่: แสดงรายการอาวุธทั้งหมดที่มีขาย
# =====================================================
from data import weapons_catalog

def show_catalog():
    for key, item in weapons_catalog.items():
        print(key, "-", item)

# ทดสอบเฉพาะไฟล์ตัวเอง: พิมพ์  python -m weapon_shop.show_catalog
if __name__ == "__main__":
    show_catalog()   # ต้องเห็นอาวุธครบ 3 ชิ้น
