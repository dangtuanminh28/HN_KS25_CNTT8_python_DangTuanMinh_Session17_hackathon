student_list = [
    {
        "id": "SV001",
        "name": "Nguyen Van A",
        "toan": 8.5,
        "ly": 7.0,
        "hoa": 9.0,
        "renuven": 8.17,
        "status": "Giỏi"
    }
]

def check_status(score):
    if score < 5.0:
        return "Yếu"
    elif score < 7.0:
        return "Trung bình"
    elif score < 8.0:
        return "Khá"
    else:
        return "Giỏi"

def display_students(student_list):
    if student_list == []:
        print("Danh sách trống!")
    else:
        print("DANH SÁCH HỌC SINH")
        for students in student_list:
            print(f"Mã SV: {students['id']}\n"
                  f"Họ và tên: {students['name']}\n"
                  f"Điểm Toán: {students['toan']}\n"
                  f"Điểm Lý: {students['ly']}\n"
                  f"Điểm Hóa: {students['hoa']}\n"
                  f"Điểm trung bình: {students['renuven']}\n"
                  f"Xếp loại học lực: {students['status']}")
            print("---------------------------------------------")

def add_student(student_list):
    check_id = input("Nhập mã sinh viên để thêm: ").strip().upper()
    if check_id == '':
        print("Vui lòng không để trống!")
        return

    is_same = False
    for students in student_list:
        if check_id == students["id"]:
            is_same = True
            break
    
    if is_same:
        print("Mã sinh viên đã tồn tại!")
        return

    add_name = input("Nhập họ và tên để thêm: ").strip().title()
    if add_name == '':
        print("Tên không được để trống!")
        return

    toan_raw = input("Nhập điểm toán để thêm: ").strip()
    if toan_raw == '':
        print("Điểm toán không được để trống!")
        return
    if not toan_raw.replace('.', '').isdigit():
        print("Điểm toán phải là số!")
        return
    add_toan = float(toan_raw)
    if add_toan < 0 or add_toan > 10:
        print("Điểm toán phải từ 0 đến 10!")
        return

    ly_raw = input("Nhập điểm lý để thêm: ").strip()
    if ly_raw == '':
        print("Điểm lý không được để trống!")
        return
    if not ly_raw.replace('.', '').isdigit():
        print("Điểm lý phải là số!")
        return
    add_ly = float(ly_raw)
    if add_ly < 0 or add_ly > 10:
        print("Điểm lý phải từ 0 đến 10!")
        return

    hoa_raw = input("Nhập điểm hóa để thêm: ").strip()
    if hoa_raw == '':
        print("Điểm hóa không được để trống!")
        return
    if not hoa_raw.replace('.', '').isdigit():
        print("Dữ liệu nhập vào phải là số!")
        return
    add_hoa = float(hoa_raw)
    if add_hoa < 0 or add_hoa > 10:
        print("Điểm hóa phải từ 0 đến 10!")
        return

    new_renuven = (add_toan + add_ly + add_hoa) / 3
    new_status = check_status(new_renuven)
    new_student = {
        "id": check_id,
        "name": add_name,
        "toan": add_toan,
        "ly": add_ly,
        "hoa": add_hoa,
        "renuven": round(new_renuven, 2),
        "status": new_status
    }
    student_list.append(new_student)
    print("Thêm sinh viên thành công!")

def update_student(student_list):
    check_id = input("Nhập mã sinh viên để cập nhật: ").strip().upper()
    if check_id == '':
        print("Vui lòng không để trống!")
        return

    target_student = None
    for students in student_list:
        if check_id == students["id"]:
            target_student = students
            break

    if target_student is None:
        print("Mã sinh viên ko tồn tại")
        return

    toan_raw = input("Nhập điểm toán để cập nhật: ").strip()
    if toan_raw == '':
        print("Điểm toán không được để trống!")
        return
    if not toan_raw.replace('.', '').isdigit():
        print("Điểm toán phải là số!")
        return
    add_toan = float(toan_raw)
    if add_toan < 0 or add_toan > 10:
        print("Điểm toán phải từ 0 đến 10!")
        return

    ly_raw = input("Nhập điểm lý để cập nhật: ").strip()
    if ly_raw == '':
        print("Điểm lý không được để trống!")
        return
    if not ly_raw.replace('.', '').isdigit():
        print("Điểm lý phải là số!")
        return
    add_ly = float(ly_raw)
    if add_ly < 0 or add_ly > 10:
        print("Điểm lý phải từ 0 đến 10!")
        return

    hoa_raw = input("Nhập điểm hóa để cập nhật: ").strip()
    if hoa_raw == '':
        print("Điểm hóa không được để trống!")
        return
    if not hoa_raw.replace('.', '').isdigit():
        print("Dữ liệu nhập vào phải là số!")
        return
    add_hoa = float(hoa_raw)
    if add_hoa < 0 or add_hoa > 10:
        print("Điểm hóa phải từ 0 đến 10!")
        return

    new_renuven = (add_toan + add_ly + add_hoa) / 3
    new_status = check_status(new_renuven)

    target_student["toan"] = add_toan
    target_student["ly"] = add_ly
    target_student["hoa"] = add_hoa
    target_student["renuven"] = round(new_renuven, 2)
    target_student["status"] = new_status
    print("Cập nhật sinh viên thành công!")

def delete_student(student_list):
    check_id = input("Nhập mã sinh viên để xóa: ").strip().upper()
    if check_id == '':
        print("Vui lòng không để trống!")
        return

    for index, students in enumerate(student_list):
        if check_id == students["id"]:
            print(f"Tìm thấy sinh viên: {students['name']}")
            confirm = input("Bạn có chắc muốn xóa sinh viên này không? (Y/N): ").strip().upper()
            if confirm == 'Y':
                del student_list[index]
                print("Xóa thành công!")
            else:
                print("Đã hủy thao tác xóa.")
            break
    else:
        print("Mã sinh viên không tồn tại!")

def search_student(student_list):
    print("1. Tìm chính xác theo mã sinh viên")
    print("2. Tìm gần đúng theo tên sinh viên")
    search_type = input("Nhập lựa chọn (1-2): ").strip()
    
    results = []
    if search_type == '1':
        search_id = input("Nhập mã sinh viên cần tìm: ").strip().upper()
        for student in student_list:
            if student["id"] == search_id:
                results.append(student)
                break
    elif search_type == '2':
        search_name = input("Nhập tên sinh viên cần tìm: ").strip().lower()
        for student in student_list:
            if search_name in student["name"].lower():
                results.append(student)
    else:
        print("Lựa chọn không hợp lệ!")
        return

    if results == []:
        print("Không tìm thấy sinh viên phù hợp!")
    else:
        print("STT | Mã SV | Họ và Tên | Toán | Lý | Hóa | ĐTB | Xếp loại")
        for idx, student in enumerate(results, start=1):
            print(f"{idx} | {student['id']} | {student['name']} | {student['toan']} | {student['ly']} | {student['hoa']} | {student['renuven']} | {student['status']}")

def show_statistics(student_list):
    if student_list == []:
        print("Danh sách trống!")
    else:
        count_gioi = 0
        count_kha = 0
        count_trung = 0
        count_yeu = 0
        print("DANH SÁCH SỐ LƯỢNG HỌC SINH")
        for students in student_list:
            if students["status"] == "Giỏi":
                count_gioi += 1
            elif students["status"] == "Khá":
                count_kha += 1
            elif students["status"] == "Trung bình":
                count_trung += 1
            elif students["status"] == "Yếu":
                count_yeu += 1
        print(f"Giỏi: {count_gioi}\n"
              f"Khá: {count_kha}\n"
              f"Trung bình: {count_trung}\n"
              f"Yếu: {count_yeu}\n")
        print("---------------------------------------------")

while True:
    print("""
--- CHỨC NĂNG HỆ THỐNG ---
1. Hiển thị danh sách sinh viên
2. Tiếp nhận sinh viên
3. Cập nhật kết quả học tập
4. Xóa sinh viên
5. Tìm kiếm sinh viên
6. Thống kê điểm TB
7. Thoát
""")
    choice = input("Nhập lựa chọn (1-7):").strip()
    if choice == '1':
        display_students(student_list)
    elif choice == '2':
        add_student(student_list)
    elif choice == '3':
        update_student(student_list)
    elif choice == '4':
        delete_student(student_list)
    elif choice == '5':
        search_student(student_list)
    elif choice == '6':
        show_statistics(student_list)
    elif choice == '7':
        print("Thoát chương trình!")
        break
    else:
        print("Vui lòng nhập lại!")