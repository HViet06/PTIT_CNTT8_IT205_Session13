employee_list = []
next_id = 101

while True:
    print("\n===== STAFF MANAGER =====")
    print("1. Them nhan vien moi")
    print("2. Hien thi danh sach nhan vien")
    print("3. Xoa nhan vien")
    print("4. Thoat")
    choice = input("Nhap lua chon: ").strip()
    if choice == "1":
        while True:
            name = input("Nhap ten nhan vien: ").strip()
            if name =="":
                print("Khong duoc de trong")
            else:
                break
        while True:
            try:
                salary_input = input("Nhap muc luong: ").strip()
                if salary_input =="":
                    print("Luong khong duoc de trong")
                    continue
                salary = float(salary_input)
                if salary<= 0:
                    print("Luong phai lon hon 0")
                else:
                    break
            except ValueError:
                print("Luong khong hop le")
        employee = {"id": next_id,"name": name,"salary": salary}
        employee_list.append(employee)
        print("Them nhan vien thanh cong")
        next_id +=1
    elif choice == "2":
        if len(employee_list) == 0:
            print("Danh sach dang trong")
        else:
            for emp in employee_list:
                print((emp["id"],emp["name"],emp["salary"]))
    elif choice == "3":
        try:
            delete_id = int(input("Nhap ID nhan vien can xoa: "))
            found = False
            for emp in employee_list:
                if emp["id"] == delete_id:
                    employee_list.remove(emp)
                    found = True
                    break
            if not found:
                print("Khong tim thay nhan vien")
        except ValueError:
            print("ID khong hop le")
    elif choice == "4":
        print("Thoat")
        break
    else:
        print("Lua chon khong hop le")