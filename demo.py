branch_names = ["Highlands Nhà Thờ", "Highlands Bà Triệu", "Highlands Nguyễn Du", "Highlands Landmark 81", "Highlands Trần Hưng Đạo"]
daily_revenues = [15500000, 28000000, 9200000, 45000000, 11000000] 
target_achieved = [True, True, False, True, False] 

while True: 
    print("""
===== HỆ THỐNG QUẢN LÝ DOANH THU HIGHLANDS =====
1. Hiển thị báo cáo doanh thu tổng hợp
2. Thống kê chi nhánh Cao nhất / Thấp nhất
3. Lọc danh sách cơ sở kém (Không đạt chỉ tiêu)
4. Thoát chương trình
================================================  """)
    
    choice = int(input("Nhập lựa chọn của bạn (1-4): "))
    if choice < 1 or choice > 4:
        print("Lựa chọn không hợp lệ, vui lòng chọn từ 1-4")
        continue
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")  
        continue 

    match choice:
          case 4: 
              print("Thoát chương trình xin chào và hẹn gặp lại! (pái paiiiiiiiii)")
              break 
          case 1: 
              print("---- BÁO CÁO DOANH THU TÔNG HỢP ----")
              print(f"{'Tên Chi Nhánh':<25} | {'Doanh Thu (VNĐ)':<15} | {'Trạng Thái':<12}")
              for i in range(len(branch_names)): 
                    status = "Đạt" if target_achieved[i] else "Không đạt" 
                    print(f"{branch_names[i]:<25} | {daily_revenues[i]:>15} | {status:<12}") 
              total_revenue = sum(daily_revenues)
              print("=> Tổng doanh thu toàn vùng: ", total_revenue) 

          case 2: 
              max_revenue = max(daily_revenues)
              min_revenue = min(daily_revenues)

              max_index = daily_revenues.index(max_revenue)
              min_index = daily_revenues.index(min_revenue)

              print(f"Doanh thu cao nhất: {branch_names[max_index]} với {max_revenue}")
              print(f"Doanh thu cao nhất: {branch_names[min_index]} với {min_revenue}")
              
          case 3: 
              failed_branches = []
              for i in range(len(target_achieved)): 
                   if target_achieved[i] == False : 
                       failed_branches.append(branch_names[i])
              print("--- Danh sách cơ sở cần hỗ trợ tra cứu được ---")
              print(failed_branches)          
          case _ : 
              print("Hãy nhập lại lựa chọn") 



