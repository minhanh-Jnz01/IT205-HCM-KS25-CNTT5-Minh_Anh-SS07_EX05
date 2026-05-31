# Phân tích Input/Output:
# - Input:
#   + Lựa chọn menu từ 1 đến 4.
#   + 2 số cuối serial cần tìm.
#   + Dữ liệu lô hàng raw_batch (string).
#
# - Output:
#   + Hiển thị dữ liệu gốc.
#   + Báo cáo kiểm kê đã giải mã.
#   + Kết quả tìm kiếm sản phẩm.
#   + Thông báo lỗi nếu nhập sai.

# Đề xuất giải pháp:
# - Dùng while True để tạo menu.
# - Dùng match-case xử lý từng chức năng.
# - Dùng split(";") để tách từng sản phẩm.
# - Dùng strip() để xóa khoảng trắng thừa.
# - Dùng upper() để chuẩn hóa dữ liệu.
# - Dùng split("-") để tách mã sản phẩm.
# - Dùng isdigit() để kiểm tra serial hợp lệ.
# - Dùng f-string để in bảng.
# - Dùng strip() khi nhập serial tìm kiếm.
# - Dùng vòng lặp for để duyệt từng sản phẩm.

raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 "

while True:
    print("""
===== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG =====
1. Hiển thị chuỗi mã vạch gốc
2. Giải mã, làm sạch và in báo cáo kiểm kê
3. Tra cứu nhanh theo đuôi Serial
4. Thoát chương trình
""")

    choice = input("Nhập lựa chọn của bạn (1-4): ")

    if not choice.isdigit():
        print("Chức năng không tồn tại, vui lòng nhập số từ 1-4!")
        continue

    choice = int(choice)

    match choice:
        case 1:
            print(raw_batch)

        case 2:
            products = raw_batch.split(";")

            valid_count = 0
            total_count = 0

            print(f"{'MÃ SP':<10}{'XUẤT XỨ':<10}{'NĂM SX':<10}{'SERIAL':<10}{'TRẠNG THÁI'}")

            for product in products:
                product = product.strip().upper()

                if product == "":
                    continue

                total_count += 1

                parts = product.split("-")

                product_type = parts[0]
                country = parts[1]
                year = "20" + parts[2]
                serial = parts[3]

                if serial.isdigit():
                    status = "Pass"
                    valid_count += 1
                else:
                    status = "Lỗi Serial - Reject"

                print(
                    f"{product_type:<10}"
                    f"{country:<10}"
                    f"{year:<10}"
                    f"{serial:<10}"
                    f"{status}"
                )

            print(
                f"Đã giải mã thành công {valid_count} sản phẩm hợp lệ / Tổng số {total_count} sản phẩm."
            )

        case 3:
            serial_search = input("Nhập 2 số cuối Serial: ")
            serial_search = serial_search.strip()

            found = False

            products = raw_batch.split(";")

            for product in products:
                product = product.strip().upper()

                if product == "":
                    continue

                parts = product.split("-")
                serial = parts[3]

                if serial[-2:] == serial_search:
                    print("Tìm thấy:", product)
                    found = True

            if not found:
                print("Không tìm thấy sản phẩm phù hợp")

        case 4:
            print("Đóng ca kiểm kho. Chào tạm biệt!")
            break

        case _:
            print("Chức năng không tồn tại, vui lòng nhập số từ 1-4!")