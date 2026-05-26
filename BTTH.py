branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] 
target_achieved = [True, True, False, True, False] #(True là Đạt chỉ tiêu, False là Không đạt)



while True:
    choice = (input("""
    ===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
    1. Hiển thị báo cáo doanh thu tổng hợp
    2. Thống kê chi nhánh Cao nhất / Thấp nhất
    3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
    4. Thoát chương trình
    ================================================
    Nhập lựa chọn của bạn (1-4): """))

    if not choice.isdigit():
        print("Lựa chọn phải nhập số (1-5): ")
        continue

    choice = int(choice)

    match choice:
        case 1:
            print(f'{"Tên cơ sở":<30}| {"Doanh thu":<15}| {"Trạng thái":<10}')
            print("-"*60)
            for i in range(len(branch_names)):
                print(f"{branch_names[i]:<30}| {daily_revenues[i]:<15}| {"Đạt" if target_achieved[i] else "Không đạt" :<10}")

            print("-"*60)
            print(f"=> TỔNG DOANH THU TOÀN VÙNG: {sum(daily_revenues):,} VND")
        case 2:
            max_index = daily_revenues.index(max(daily_revenues))
            min_index = daily_revenues.index(min(daily_revenues))
            print("--- THỐNG KÊ CƠ SỞ NỔI BẬT ---")
            print(f"- Cơ sở có doanh thu CAO NHẤT: {branch_names[max_index]} ({daily_revenues[max_index]:,} VND)")
            print(f"- Cơ sở có doanh thu NHỎ NHẤT: {branch_names[min_index]} ({daily_revenues[min_index]:,} VND)")
        case 3:
            failed_branches = []

            for i in range(len(branch_names)):
                if target_achieved[i] == False:
                    failed_branches.append(branch_names[i])
            
            print("--- DANH SÁCH CƠ SỞ CẦN HỖ TRỢ TRA CỨU ĐƯỢC ---")
            print(failed_branches)

        case 4:
            print("\nHệ thống ghi nhậ dữ liệu hoàn tất. Tạm biệt...")
            break
        case _:
            print("[Lỗi] Lựa chọn không hợp lệ! Vui lòng nhập lại (1-4): ")