# =====================================================
#  main.py — ศูนย์กลางของระบบ (งานของหัวหน้ากลุ่ม!)
#
#  เมนู 1 และ 2 เขียนให้ดูเป็นตัวอย่างแล้ว
#  หน้าที่ของหัวหน้า: เขียนเมนู 3-6 โดยเรียกใช้ฟังก์ชันที่เพื่อนเขียน
#  pattern เดียวกันทุกเมนู:  รับ input -> เรียกฟังก์ชัน -> print ผลลัพธ์
# =====================================================
from data import weapons_catalog
from personnel.add_member import add_member
from personnel.show_members import show_members
from personnel.search_member import search_member
from personnel.remove_member import remove_member
from weapon_shop.show_catalog import show_catalog
from weapon_shop.equip_item import equip_item
from missions.send_mission import send_mission

def main():
    while True:
        print("\n=== MAFIA MANAGEMENT SYSTEM ===")
        print("1. รับลูกน้องใหม่")
        print("2. ดูรายชื่อแก๊ง")
        print("3. ค้นหาประวัติ")
        print("4. สั่งเก็บลูกน้อง")
        print("5. คลังอาวุธ")
        print("6. ส่งไปทำภารกิจ")
        print("7. ออกจากระบบ")

        choice = input("เลือกคำสั่ง (1-7): ")

        # ---------- เมนู 1 (ตัวอย่าง เขียนให้ดูแล้ว) ----------
        if choice == '1':
            print("\n--- เพิ่มลูกน้องใหม่ ---")
            name = str(input("ชื่อ: "))
            age = int(input("อายุ: "))
            power = int(input("ความโหด (1-10): "))
            money = float(input("เงินส่วย: "))

            new_member = add_member(name, age, power, money)

            if new_member is None:
                print("!! add_member ยังไม่ถูกเขียน (ไปเขียนใน personnel/add_member.py)")
            else:
                print(f"เพิ่ม {new_member['name']} ในตำแหน่ง {new_member['role']} เรียบร้อยแล้ว")

        # ---------- เมนู 2 (ตัวอย่าง เขียนให้ดูแล้ว) ----------
        elif choice == '2':
            print("\n--- รายชื่อลูกน้องทั้งหมด ---")
            show_members()

        # ---------- เมนู 3 (TODO) ----------
        elif choice == '3':
            print("\n--- ค้นหาประวัติ ---")
            name = str(input("กรุณากรอกชื่อที่ต้องการค้นหา: "))
            member = search_member(name)
            if member is None:
                print("ไม่พบรายชื่อลูกน้องคนนี้")
            else:
                print("ผลการค้นหา:")
                for key, value in member.items():
                    print(f"{key}: {value}")

        # ---------- เมนู 4 (TODO) ----------
        elif choice == '4':
            print("\n--- สั่งเก็บลูกน้อง ---")
            name = str(input("กรอกชื่อเพื่อเก็บลูกน้อง: "))
            removed = remove_member(name)
            if removed:
                print("สั่งเก็บเรียบร้อย")
            else:
                print("ไม่พบชื่อในระบบ")

        # ---------- เมนู 5 (TODO) ----------
        elif choice == '5':
            print("\n=== คลังอาวุธ ===")
            show_catalog()
            item_code = int(input("กรุณากรอกรหัสอาวุธ: "))
            item = weapons_catalog.get(item_code)
            if item is None:
                print("ไม่มีสินค้านี้ในระบบ")
            else:
                name = str(input("กรุณากรอกชื่อลูกน้องที่จะสวมอาวุธ: "))
                member = search_member(name)
                if member is None:
                    print("ไม่พบรายชื่อลูกน้องคนนี้")
                else:
                    result = equip_item(member, item)
                    print(result.get("message", ""))
                    if result.get("status"):
                        print(f"ค่าพลังใหม่ของ {member['name']} คือ {member.get('power', '-')}")

        # ---------- เมนู 6 (TODO ของหัวหน้า — OPTIONAL) ----------
        elif choice == '6':
            print("\n--- ส่งไปทำภารกิจ ---")
            name = str(input("กรุณากรอกชื่อลูกน้อง: "))
            member = search_member(name)
            if member is None:
                print("ไม่พบรายชื่อลูกน้องคนนี้ในระบบ")
            else:
                result = send_mission(member)
                if result.get("status"):
                    reward = result.get("reward", 0)
                    current_money = member.get("money", 0)
                    print(f"ภารกิจสำเร็จ ได้รับเงินรางวัล {reward} บาท ยอดเงินปัจจุบัน {current_money} บาท")
                else:
                    remove_member(member["name"])
                    print("ภารกิจล้มเหลว ถูกลบออกจากแฟมิลี่")

        elif choice == '7':
            print("ปิดระบบ...")
            break
        else:
            print("คำสั่งไม่ถูกต้อง")

# if __name__ == "__main__":
#     main()
