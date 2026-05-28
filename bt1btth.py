cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]
def show_cart():
    if len(cart_items) == 0:
        print("\nGiỏ hàng đang trống.")
        return
    print("\n===== CHI TIẾT GIỎ HÀNG =====")
    print(
        f"{'STT':<5}"
        f"{'Mã SP':<10}"
        f"{'Tên sản phẩm':<25}"
        f"{'SL':<8}"
        f"{'Đơn giá':<15}"
        f"{'Thành tiền'}"
    )
    total_quantity = 0
    total_money = 0
    for index, item in enumerate(cart_items, start=1):
        product_id = item[0]
        product_name = item[1]
        quantity = item[2]
        price = item[3]
        subtotal = quantity * price
        total_quantity += quantity
        total_money += subtotal
        print(
            f"{index:<5}"
            f"{product_id:<10}"
            f"{product_name:<25}"
            f"{quantity:<8}"
            f"{price:<15,}"
            f"{subtotal:,}"
        )
    print("\nTổng số lượng sản phẩm:", total_quantity)
    print("TỔNG TIỀN THANH TOÁN:", format(total_money, ","), "đ")
def add_product():
    product_id = input("Nhập mã sản phẩm: ")
    product_name = input("Nhập tên sản phẩm: ")
    try:
        quantity = int(input("Nhập số lượng: "))
        price = int(input("Nhập đơn giá: "))
        # Kiểm tra dữ liệu âm
        if quantity <= 0 or price < 0:
            print("Lỗi: Số lượng hoặc đơn giá không hợp lệ.")
            return
    except:
        print("Lỗi: Vui lòng nhập số.")
        return
    # Kiểm tra sản phẩm đã tồn tại chưa
    for item in cart_items:
        if item[0] == product_id:
            item[2] += quantity
            print("Đã cộng dồn số lượng sản phẩm.")
            return
    # Nếu chưa tồn tại -> thêm mới
    cart_items.append([product_id, product_name, quantity, price])
    print("Thêm sản phẩm thành công.")
def update_quantity():
    product_id = input("Nhập mã sản phẩm cần cập nhật: ")
    try:
        new_quantity = int(input("Nhập số lượng mới: "))
        if new_quantity <= 0:
            print("Lỗi: Số lượng phải lớn hơn 0.")
            return
    except:
        print("Lỗi: Vui lòng nhập số.")
        return
    # Tìm sản phẩm
    for item in cart_items:
        if item[0] == product_id:
            item[2] = new_quantity
            print("Cập nhật số lượng thành công.")
            return
    print("Mã sản phẩm không tồn tại trong giỏ hàng.")
def delete_product():
    product_id = input("Nhập mã sản phẩm cần xóa: ")

    for item in cart_items:
        if item[0] == product_id:
            cart_items.remove(item)
            print("Xóa sản phẩm thành công.")
            return
    print("Mã sản phẩm không tồn tại trong giỏ hàng.")
while True:
    print("\n==============================")
    print(" SHOPEE CART MANAGEMENT SYSTEM ")
    print("==============================")
    print("1. Xem chi tiết giỏ hàng")
    print("2. Thêm sản phẩm")
    print("3. Cập nhật số lượng")
    print("4. Xóa sản phẩm")
    print("5. Thoát")
    choice = input("Mời bạn chọn chức năng (1-5): ")
    if choice == "1":
        show_cart()

    elif choice == "2":
        add_product()

    elif choice == "3":
        update_quantity()

    elif choice == "4":
        delete_product()

    elif choice == "5":
        print("Đã thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1-5.")