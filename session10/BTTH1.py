cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    choice = int(input("""
===== SHOPEE CART MANAGEMENT =====
1. Xem giỏ hàng
2. Thêm sản phẩm
3. Cập nhật số lượng
4. Xóa sản phẩm
5. Thoát
mời bạn nhập lựa chọn(1-5): 
"""))

    
        

    if choice < 1 or choice > 5:
            print("Lựa chọn không hợp lệ.")
            continue

    if choice == 1:

        if len(cart_items) == 0:
            print("Giỏ hàng đang trống.")
            continue

        total_quantity = 0
        total_price = 0

        print(f"""
{'Ma SP':<10}
{'Ten San Pham':<30}
{'So Luong':<15}
{'Don Gia':<15}
{'Thanh Tien'}
""")

        for item in cart_items:
            product_id = item[0]
            product_name = item[1]
            quantity = item[2]
            price = item[3]

            item_total = quantity * price

            total_quantity += quantity
            total_price += item_total

            print(
                f"{product_id:<10}"
                f"{product_name:<30}"
                f"{quantity:<15}"
                f"{price:<15,}"
                f"{item_total:,}"
            )

        print(f"\nTong so luong san pham: {total_quantity}")
        print(f"Tong tien: {total_price:,} VND")

    elif choice == 2:

        product_id = input("Nhập mã sản phẩm: ").strip().upper()
        product_name = input("Nhập tên sản phẩm: ").strip()

        try:
            quantity = int(input("Nhập số lượng: "))
            price = int(input("Nhập đơn giá: "))

        except:
            print("Số lượng và đơn giá phải là số.")
            continue

        if quantity <= 0 or price < 0:
            print("Số lượng hoặc đơn giá không hợp lệ.")
            continue

        found = False

        for item in cart_items:

            if item[0] == product_id:
                item[2] += quantity
                found = True

                print("Sản phẩm đã tồn tại. Đã cộng dồn số lượng.")
                break

        if found == False:
            cart_items.append([
                product_id,
                product_name,
                quantity,
                price
            ])

            print("Đã thêm sản phẩm mới.")

    elif choice == 3:

        product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()

        try:
            new_quantity = int(input("Nhập số lượng mới: "))

        except:
            print("Số lượng phải là số.")
            continue

        if new_quantity <= 0:
            print("Số lượng phải lớn hơn 0.")
            continue

        found = False

        for item in cart_items:

            if item[0] == product_id:
                item[2] = new_quantity
                found = True

                print("Cập nhật số lượng thành công.")
                break

        if found == False:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == 4:

        product_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()

        found = False

        for item in cart_items:

            if item[0] == product_id:
                cart_items.remove(item)

                found = True

                print("Đã xóa sản phẩm khỏi giỏ hàng.")
                break

        if found == False:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == 5:
        print("Thoát chương trình.")
        break