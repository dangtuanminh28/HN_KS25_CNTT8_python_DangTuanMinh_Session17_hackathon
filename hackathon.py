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

def check_status(score) :
    if score < 5.0 :
        return "Yếu"
    elif score >= 5.0 and score < 7.0 :
        return "Trung bình"
    elif score >= 7.0 and score < 8.0 :
        return "Khá"
    elif score >= 8.0 and score <= 10.0 :
        return "Giỏi"


while True :
    print("""
--- CHỨC NĂNG HỆ THỐNG ---
1. Hiển thị danh sách sinh viên
2. Tiếp nhận sinh viên
3. Cập nhật kết quả học tập
4. Xóa sinh viên
5. Tìm kiếm sinh viên
6. Thống kê điểm TB
7. Phân loại học lực
8. Thoát
""")
    choice = input("Nhập lựa chọn (1-8):").strip()
    if choice == '1':
        if student_list == [] :
            print("Danh sách trống!")
        else :
            print("DANH SÁCH HỌC SINH")
            for students in student_list:
                print(f"Mã SV: {students["id"]}\n"
                    f"Họ và tên: {students["name"]}\n"
                    f"Điểm Toán: {students["toan"]}\n"
                    f"Điểm Lý: {students["ly"]}\n"
                    f"Điểm Hóa: {students["hoa"]}\n"
                    f"Điểm trung bình: {students["renuven"]}\n"
                    f"Xếp loại học lực: {students["status"]}")
                print("---------------------------------------------")
    
    elif choice == '2':
        check_id = input("Nhập mã sinh viên để thêm: ").strip().upper()
        
        if check_id == '':
            print("Vui lòng không để trống!")
        else:
            is_same = False
            for students in student_list:
                if check_id == students["id"]:
                    is_same = True
                    break
            
            if is_same:
                print("Mã sinh viên đã tồn tại!")
            else:
                add_name = input("Nhập họ và tên để thêm: ").strip().title()
                if add_name == '':
                    print("Tên không được để trống!")
                else:
                    # Nhập điểm toán 
                    toan_raw = input("Nhập điểm toán để thêm: ").strip()
                    if toan_raw == '':
                        print("Điểm toán không được để trống!")
                    elif not toan_raw.replace('.', '').isdigit():
                        print("Điểm toán phải là số!")
                    else:
                        add_toan = float(toan_raw)
                        if add_toan < 0 or add_toan > 10:
                            print("Điểm toán phải từ 0 đến 10!")
                        else:
                            # Nhập điểm lý
                            ly_raw = input("Nhập điểm lý để thêm: ").strip()
                            if ly_raw == '':
                                print("Điểm lý không được để trống!")
                            elif not ly_raw.replace('.', '').isdigit():
                                print("Điểm lý phải là số!")
                            else:
                                add_ly = float(ly_raw)
                                if add_ly < 0 or add_ly > 10:
                                    print("Điểm lý phải từ 0 đến 10!")
                                else:
                                    # Nhập điểm hóa
                                    hoa_raw = input("Nhập điểm hóa để thêm: ").strip()
                                    if hoa_raw == '':
                                        print("Điểm hóa không được để trống!")
                                    elif not hoa_raw.replace('.', '').isdigit():
                                        print("Dữ liệu nhập vào phải là số!")
                                    else:
                                        add_hoa = float(hoa_raw)
                                        if add_hoa < 0 or add_hoa > 10:
                                            print("Điểm hóa phải từ 0 đến 10!")
                                        else:
                                            new_renuven = (add_toan + add_ly + add_hoa) / 3
                                            new_status = check_status(new_renuven)
                                            new_student = {
                                                "id": check_id,
                                                "name": add_name,
                                                "toan": add_toan,
                                                "ly": add_ly,
                                                "hoa": add_hoa,
                                                "renuven": new_renuven,
                                                "status": new_status
                                            }
                                            student_list.append(new_student)
                                            print("Thêm sinh viên thành công!")
    elif choice == '3':
        check_id = input("Nhập mã sinh viên để cập nhật: ").strip().upper()
        if check_id == '' :
            print("Vui lòng không để trống!")
        else :
            is_same = False
            for students in student_list:
                if check_id != students["id"]:
                    is_same = True
                    break
            if is_same :
                print("Mã sinh viên ko tồn tại")
            else :
                # Nhập điểm toán
                toan_raw = input("Nhập điểm toán để cập nhật: ").strip()
                if toan_raw == '':
                    print("Điểm toán không được để trống!")
                elif not toan_raw.replace('.', '').isdigit():
                    print("Điểm toán phải là số!")
                else :
                    add_toan = float(toan_raw)
                    if add_toan < 0 or add_toan > 10:
                        print("Điểm toán phải từ 0 đến 10!")
                    else:
                        # Nhập điểm lý
                        ly_raw = input("Nhập điểm lý để cập nhật: ").strip()
                        if ly_raw == '':
                            print("Điểm lý không được để trống!")
                        elif not ly_raw.replace('.', '').isdigit():
                            print("Điểm lý phải là số!")
                        else:
                            add_ly = float(ly_raw)
                            if add_ly < 0 or add_ly > 10:
                                print("Điểm lý phải từ 0 đến 10!")
                            else:
                                # Nhập điểm hóa
                                hoa_raw = input("Nhập điểm hóa để cập nhật: ").strip()
                                if hoa_raw == '':
                                    print("Điểm hóa không được để trống!")
                                elif not hoa_raw.replace('.', '').isdigit():
                                    print("Dữ liệu nhập vào phải là số!")
                                else:
                                    add_hoa = float(hoa_raw)
                                    if add_hoa < 0 or add_hoa > 10:
                                        print("Điểm hóa phải từ 0 đến 10!")
                                    else:
                                        new_renuven = (add_toan + add_ly + add_hoa) / 3
                                        new_status = check_status(new_renuven)
                                        
                                        students["toan"] = add_toan
                                        students["ly"] = add_ly
                                        students["hoa"] = add_hoa
                                        students["renuven"] = new_renuven
                                        students["status"] = new_status
                                        print("Cập nhật sinh viên thành công!")

    elif choice == '4':
        check_id = input("Nhập mã sinh viên để xóa: ").strip().upper()
        if check_id == '':
            print("Vui lòng không để trống!")
        else:
            for i, students in enumerate(student_list):
                if check_id == students["id"]:
                    del student_list[i]
                    print("Xóa thành công!")
                    break
            else:
                print("Mã sinh viên không tồn tại!")
    elif choice == '6':
        if student_list == [] :
            print("Danh sách trống!")
        else :
            print("DANH SÁCH HỌC SINH")
            for students in student_list:
                print(f"Mã SV: {students["id"]}\n"
                    f"Họ và tên: {students["name"]}\n"
                    f"Điểm Toán: {students["toan"]}\n"
                    f"Điểm Lý: {students["ly"]}\n"
                    f"Điểm Hóa: {students["hoa"]}\n")
                print("---------------------------------------------")

    elif choice == '8':
        print("Thoát chương trình!")
        break
    else :
        print("Vui lòng nhập lại!")