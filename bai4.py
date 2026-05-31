# Danh sách sản phẩm ban đầu
product_list = [
    {"product_id": "SP001", "product_name": "Áo polo nam", "price": 299000, "quantity": 20, "sold": 5},
    {"product_id": "SP002", "product_name": "Quần kaki nam", "price": 399000, "quantity": 8, "sold": 3},
    {"product_id": "SP003", "product_name": "Váy công sở nữ", "price": 459000, "quantity": 3, "sold": 7}
]

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")

    choice = input("Chọn chức năng (1-5): ")

    if choice == "1":
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            for i in range(len(product_list)):
                p = product_list[i]
                if p["quantity"] == 0:
                    status = "Hết hàng"
                elif p["quantity"] <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"
                print(f"{i+1}. Mã SP: {p['product_id']} | Tên: {p['product_name']} | Giá: {p['price']} | Tồn kho: {p['quantity']} | Đã bán: {p['sold']} | Trạng thái: {status}")

    elif choice == "2":
        product_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
        found = False
        for p in product_list:
            if p["product_id"] == product_id:
                found = True
                qty_input = input("Nhập số lượng khách mua: ")
                if qty_input.isdigit():
                    qty = int(qty_input)
                    if qty > 0:
                        if qty <= p["quantity"]:
                            p["quantity"] -= qty
                            p["sold"] += qty
                            total_price = qty * p["price"]
                            print("Bán hàng thành công. Khách cần thanh toán:", total_price)
                        else:
                            print("Số lượng trong kho không đủ để bán")
                    else:
                        print("Số lượng mua không hợp lệ")
                else:
                    print("Số lượng mua không hợp lệ")
                break
        if not found:
            print("Không tìm thấy sản phẩm cần bán")

    elif choice == "3":
        product_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
        found = False
        for p in product_list:
            if p["product_id"] == product_id:
                found = True
                qty_input = input("Nhập số lượng nhập thêm: ")
                if qty_input.isdigit():
                    qty = int(qty_input)
                    if qty > 0:
                        p["quantity"] += qty
                        print("Nhập kho thành công")
                    else:
                        print("Số lượng nhập kho không hợp lệ")
                else:
                    print("Số lượng nhập kho không hợp lệ")
                break
        if not found:
            print("Không tìm thấy sản phẩm cần nhập kho")

    elif choice == "4":
        if all(p["sold"] == 0 for p in product_list):
            print("Chưa có doanh thu phát sinh.")
        else:
            print("===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
            total_revenue = 0
            best_seller = None
            max_sold = 0
            for i in range(len(product_list)):
                p = product_list[i]
                revenue = p["price"] * p["sold"]
                total_revenue += revenue
                print(f"{i+1}. {p['product_name']} | Đã bán: {p['sold']} | Doanh thu: {revenue}")
                if p["sold"] > max_sold:
                    max_sold = p["sold"]
                    best_seller = p["product_name"]
            print("Tổng doanh thu:", total_revenue)
            print("Sản phẩm bán chạy nhất:", best_seller)

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
