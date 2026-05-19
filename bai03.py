full_name = input("Nhập họ và tên bệnh nhân: ")

if full_name == "" or full_name == " " :
    print("không để trống họ tên")
else:
    age = int(input("Tuổi của bệnh nhân: "))
    if age < 0 or age > 150:
        print("Tuổi không hợp lệ , chỉ trong khoảng 0-150")
    else:
        if age < 6:
            result = "UƯ TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi"
        elif age > 80:
            result = "UƯ TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyền phòng khám lão khoa"
        else:
            result = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh "

        print("=== PHIẾU KHÁM BỆNH ===")
        print("Họ tên:", full_name)
        print("Tuổi:", age)
        print("Kết quả:", result)