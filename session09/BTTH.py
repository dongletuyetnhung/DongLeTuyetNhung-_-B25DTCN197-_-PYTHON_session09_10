branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000]
target_achieved = [True, True, False, True, False]

while True : 
    choice = int(input("""
          ===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
        1. Hiển thị báo cáo doanh thu tổng hợp
        2. Thống kê chi nhánh Cao nhất / Thấp nhất
        3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
        4. Thoát chương trình
        ================================================
        Nhập lựa chọn của bạn (1-4): _     
          """))
    
    if choice == 1 :
        print("Tên cơ sở               | Doanh thu      | Trạng Thái" )
        print("-----------------------------------------------------")
        total_price = 0
        for index,values in enumerate(branch_names) :
            total_price += daily_revenues[index]
            if target_achieved[index] == True :
                status = " Đạt "
            else :
                status = " không đạt "
            print(
                 f"{branch_names[index]:<30}"
                 f"{daily_revenues[index]:<15}"
                 f"{status}"
                )   
        print("-----------------------------------------------------")
        print(f"=> TỔNG DOANH THU TOÀN VÙNG: {total_price} ")
        
    if choice == 2 :
        daily_revenues. sort()
        print(f"- cơ sở có danh thu CAO NHẤT là: {daily_revenues[4]}\n- cơ sở có doanh thu THẤP NHẤT là: {daily_revenues[0]}")
    if choice == 3 : 
        fail_branches = []
        for index, values in enumerate(branch_names) :
            if target_achieved[index] == False :
                fail_branches. append(branch_names[index])
        print(f"Danh sách cơ sở không đạt chỉ tiêu: {fail_branches}")
    if choice == 4 :
        print("Thoát chuong trình!")
        break
    if choice <1 or choice > 4 :
        print("[LỖI] lựa chọn không hợp lệ, vui lòng nhập lại số từ 1-4!")
        continue
    