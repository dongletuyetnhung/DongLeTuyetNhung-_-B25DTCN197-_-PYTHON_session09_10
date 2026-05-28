order_list = ["GE001", "GE002", "GE003"]
while True :
    choice = int(input("""
    ===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
    1. Hiển thị danh sách đơn hàng
    2. Thêm đơn hàng mới
    3. Xóa đơn hàng theo mã
    4. Thoát chương trình 

    mời bạn nhập lựa chọn:              
    """))
    if choice == 4 : 
        print("thoát chương trình")
        break
    if choice == 1 :
        for index, order in enumerate(order_list, start=1) :
            print(f"{index}. {order}")
    if choice == 2 :
        more_order = input("nhập mã đơn hàng mới: ")
        more_order = more_order. strip().upper()
        order_list. append(more_order)
        print(order_list) 
    if choice == 3 :
        remove_order = input("nhập mã đơn cần xóa: ")
        if remove_order not in order_list :
            print("Không tìm thấy mã đơn hàng cần xóa.")
            continue
        else :
            order_list.remove(remove_order)
            print(f"Sẽ xóa đơn hàng: {remove_order}")
            print(f"danh sách đơn hàng hiện tại là: {order_list}")
    if choice <=1 or choice >=4 :
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
    