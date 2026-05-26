raw_input = "   nGuyen vaN aN  ;  2004   "

while True:
    print("Hệ Thống Xử Lý Thành Viên")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")

    choice = int(input("Nhập lựa chọn của bạn (1-4): "))

    match choice:
        case 1:
            print(raw_input)
        case 2:
            parts = raw_input.strip().split(";")
            full_name = parts[0].strip().title()
            birth_year = parts[1].strip()
            age = 2026 - int(birth_year)
            print("Kết quả chuẩn hóa dữ liệu:")
            print(f"Họ và tên: {full_name}")
            print(f"Tuổi hiện tại: {age} tuổi")
        case 3:
            parts = raw_input.strip().split(";")
            full_name = parts[0].strip().title()
            birth_year = parts[1].strip()
            name_parts = full_name.split()
            ho = name_parts[0]
            ten = name_parts[-1]
            ten_dem = " ".join(name_parts[1:-1])
            email = (ho[0] + ten_dem[0] + ten).lower() + "@company.com"
            member_id = ten.upper() + birth_year[-2:]
            print("=" * 35)
            print(f"{'THẺ THÀNH VIÊN':^35}")
            print("=" * 35)
            print(f"{'Họ:':<12}{ho}")
            print(f"{'Tên đệm:':<12}{ten_dem}")
            print(f"{'Tên chính:':<12}{ten}")
            print(f"{'Năm sinh:':<12}{birth_year}")
            print(f"{'Email:':<12}{email}")
            print(f"{'Mã ID:':<12}{member_id}")
            print("=" * 35)
        case 4:
            print("Kết thúc chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ")