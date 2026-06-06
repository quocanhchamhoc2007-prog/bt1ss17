du_lieu_log_tho = []
du_lieu_log_da_xu_ly = []


def xu_ly_log():
    """
    Chương trình xử lý log hệ thống.
    """

    global du_lieu_log_tho
    global du_lieu_log_da_xu_ly

    while True:
        try:
            print("\n============= SECURITY LOG ANALYZER =============")
            print("1. Nhập và làm sạch dữ liệu Log thô")
            print("2. Lọc các Log cảnh báo mức độ cao")
            print("3. Mã hóa địa chỉ IP")
            print("4. Đóng hệ thống")
            print("=================================================")

            lua_chon = input("Chọn chức năng (1-4): ")

            if lua_chon == "1":
                print("\n--- NẠP DỮ LIỆU LOG ---")

                chuoi_log = input(
                    "Nhập chuỗi log thô (cách nhau bởi dấu ;): "
                )

                bang_xoa = str.maketrans('', '', '!@#$')

                chuoi_sach = chuoi_log.translate(bang_xoa)

                du_lieu_log_tho = [
                    dong.strip()
                    for dong in chuoi_sach.split(';')
                    if dong.strip() != ''
                ]

                print(
                    f"Đã làm sạch và lưu {len(du_lieu_log_tho)} dòng log vào hệ thống."
                )

            elif lua_chon == "2":
                print("\n--- LỌC CẢNH BÁO ---")

                if len(du_lieu_log_tho) == 0:
                    print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
                    continue

                du_lieu_log_da_xu_ly = [
                    dong
                    for dong in du_lieu_log_tho
                    if "ERROR" in dong.upper()
                    or "CRITICAL" in dong.upper()
                ]

                if len(du_lieu_log_da_xu_ly) == 0:
                    print("Không có cảnh báo nguy hiểm.")
                else:
                    print(
                        f"Tìm thấy {len(du_lieu_log_da_xu_ly)} cảnh báo nguy hiểm:"
                    )

                    for dong in du_lieu_log_da_xu_ly:
                        print("-", dong)

            elif lua_chon == "3":
                print("\n--- MÃ HÓA IP ---")

                if len(du_lieu_log_tho) == 0:
                    print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1")
                    continue

                print("Báo cáo log an toàn:")

                for i in range(len(du_lieu_log_da_xu_ly)):
                    cac_tu = du_lieu_log_da_xu_ly[i].split()

                    for j in range(len(cac_tu)):
                        if "." in cac_tu[j]:
                            ip = cac_tu[j].split('.')

                            if len(ip) == 4:
                                cac_tu[j] = '.'.join(ip[:2]) + '.*.*'

                    dong_moi = ' '.join(cac_tu)

                    print(f"{i + 1}. {dong_moi}")

            elif lua_chon == "4":
                print("Đóng hệ thống thành công.")
                break

            else:
                print("Vui lòng nhập từ 1 đến 4.")

        except Exception as loi:
            print("Lỗi:", loi)


xu_ly_log()