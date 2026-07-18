# =====================================================
#  weapon_shop/equip_item.py — คนรับผิดชอบ: ______________________
#  หน้าที่: ซื้อและสวมใส่อาวุธให้ลูกน้อง (เช็คเงื่อนไข 2 อย่างก่อน)
# =====================================================
from data import weapons_catalog

def equip_item(person, weapon):
    if person["money"] < weapon["price"]:
        return("ซื้อไม่ได้")
    if person["equipment"] != "ไม่มี":
        return("ใส่เพิ่มไม่ได้")

    person["money"] -= weapon["price"]
    person["equipment"] = weapon["name"]
    person["power"] += gun["bonus"]
    return{"status": True,"message": "ไอนี้มีของ"}

# ทดสอบเฉพาะไฟล์ตัวเอง: พิมพ์  python -m weapon_shop.equip_item
# if __name__ == "__main__":
    # vito = {"name": "Vito", "money": 60000, "power": 5, "equipment": "ไม่มี"}
    # gun = {"name": "ปืนพก 9mm", "price": 50000, "bonus": 5}

    # print(equip_item(vito, gun))   # ต้องได้ status True
    # print(vito)                    # เงินเหลือ 10000, power เป็น 10, equipment เป็นปืน
    # print(equip_item(vito, gun))   # ครั้งที่สองต้องได้ "มีอาวุธอยู่แล้ว"
