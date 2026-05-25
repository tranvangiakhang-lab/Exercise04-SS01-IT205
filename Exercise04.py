def chuan_hoa_du_lieu():
    print("===== TIẾP NHẬN VÀ CHUẨN HÓA SINH HIỆU =====")

    ma_benh_nhan = input("Nhập mã bệnh nhân: ")
    nhiet_do = input("Nhập nhiệt độ cơ thể: ")
    nhip_tim = input("Nhập nhịp tim: ")

    nhiet_do = float(nhiet_do)
    nhip_tim = int(nhip_tim)

    print("\n===== KẾT QUẢ CHUẨN HÓA DỮ LIỆU =====")
    print(f"Mã bệnh nhân: {ma_benh_nhan}")

    print(f"Nhiệt độ cơ thể: {nhiet_do} độ C")
    print("=> Kiểu dữ liệu hệ thống ghi nhận:", type(nhiet_do))

    print(f"Nhịp tim: {nhip_tim} nhịp/phút")
    print("=> Kiểu dữ liệu hệ thống ghi nhận:", type(nhip_tim))

    print("\nThông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối!")


chuan_hoa_du_lieu()