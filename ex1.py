from datetime import datetime

parking_lot = []
next_id = 1
while True:
    print("\n===== SMART PARKING SYSTEM =====")
    print("1. Check-in")
    print("2. Bao cao ton kho")
    print("3. Tim kiem xe")
    print("4. Check-out")
    print("5. Thoat")
    try:
        choice = int(input("Nhap lua chon: "))
    except:
        print("ERR-01: Lua chon khong hop le!")
        continue
    if choice == 1:
        print("\n=== CHECK-IN ===")
        plate = input("Nhap bien so xe: ").strip()
        while plate == "":
            print("ERR-02: Bien so khong duoc de trong!")
            plate = input("Nhap bien so xe: ").strip()
        trung_bien = False
        for xe in parking_lot:
            if xe["plate"].lower() == plate.lower():
                trung_bien = True
                break
        if trung_bien:
            print("ERR-03: Bien so da ton tai trong bai xe!")
            continue
        while True:
            try:
                vehicle_type = int(input("Loai xe (1-Xe may, 2-O to): "))
                if vehicle_type == 1 or vehicle_type == 2:
                    break
                else:
                    print("ERR-02: Loai xe khong hop le!")
            except:
                print("ERR-02: Vui long nhap so!")

        entry_time = datetime.now().strftime("%H")
        xe = {"id": next_id,"plate": plate,"type": vehicle_type,"entry_time": int(entry_time)}
        parking_lot.append(xe)
        next_id += 1
        print("Check-in thanh cong!")
    elif choice == 2:
        print("\n=== BAO CAO TON KHO ===")

        if len(parking_lot) == 0:
            print("ERR-05: Bai xe hien dang trong!")
        else:
            print("-" * 55)
            print(f"{'ID':<5}{'BIEN SO':<15}{'LOAI XE':<15}{'GIO VAO':<10}")
            print("-" * 55)

            for xe in parking_lot:
                loai_xe = "Xe may"
                if xe["type"] == 2:
                    loai_xe = "O to"
                print(f"{xe['id']:<5}"f"{xe['plate']:<15}"f"{loai_xe:<15}"f"{xe['entry_time']:<10}")
            print("-" * 55)
    elif choice == 3:
        print("\n=== TIM KIEM XE ===")
        plate = input("Nhap bien so can tim: ").strip()
        while plate == "":
            print("ERR-02: Bien so khong duoc de trong!")
            plate = input("Nhap bien so can tim: ").strip()
        tim_thay = False
        for xe in parking_lot:
            if xe["plate"].lower() == plate.lower():
                print("Thong tin xe:")
                print(xe)
                tim_thay = True
                break
        if not tim_thay:
            print("ERR-04: Khong tim thay xe!")
    elif choice == 4:
        print("\n=== CHECK-OUT ===")

        plate = input("Nhap bien so xe: ").strip()

        while plate == "":
            print("ERR-02: Bien so khong duoc de trong!")
            plate = input("Nhap bien so xe: ").strip()
        vi_tri = -1
        for i in range(len(parking_lot)):
            if parking_lot[i]["plate"].lower() == plate.lower():
                vi_tri = i
                break
        if vi_tri == -1:
            print("ERR-04: Khong tim thay xe!")
        else:
            xe = parking_lot[vi_tri]
            while True:
                try:
                    exit_time = int(input("Nhap gio ra (0-23): "))

                    if exit_time < xe["entry_time"]:
                        print("ERR-06: Gio ra phai lon hon hoac bang gio vao!")
                    else:
                        break
                except:
                    print("ERR-02: Vui long nhap so!")

            so_gio_gui = exit_time - xe["entry_time"]
            if so_gio_gui == 0:
                so_gio_gui = 1
            if xe["type"] == 1:
                fee = so_gio_gui * 5000
                loai_xe = "Xe may"
            else:
                fee = so_gio_gui * 20000
                loai_xe = "O to"

            print("\n=== HOA DON ===")
            print(f"Bien so : {xe['plate']}")
            print(f"Loai xe : {loai_xe}")
            print(f"Gio vao : {xe['entry_time']}")
            print(f"Gio ra  : {exit_time}")
            print(f"Phi gui : {fee:,} VND")
            parking_lot.pop(vi_tri)
            print("Check-out thanh cong!")
    elif choice == 5:
        print("Tam biet")
        break
    else:
        print("Lua chon khong hop le")