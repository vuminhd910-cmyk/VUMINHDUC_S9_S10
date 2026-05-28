order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING", 
    "GE003 - CANCELLED"
]

while True: 
    print("""
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Cập nhật danh sách đơn hàng
3. Thống kê đơn hàng theo trạng thái
4. Thoát chương trình 
          """)
    
    choice_input = input("Hãy nhập lựa chọn của bạn (1-4): ").strip()
    if not choice_input.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
        
    choice = int(choice_input)

    match choice: 
        case 4: 
            print("Thoát chương trình")
            break
            
        case 1: 
            if len(order_list) == 0: 
                print("Danh sách đơn hàng hiện đang trống.")
            else: 
                print("Danh sách đơn hàng hiện tại:")
                for index, order in enumerate(order_list, start=1):
                    print(f"{index}. {order}") 
                    
        case 2: 
            while True:
                print("""
            ----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----
            1. Thêm đơn hàng mới
            2. Sửa đơn hàng theo vị trí
            3. Xóa đơn hàng theo vị trí
            4. Quay lại menu chính 
                      """)
                
                extra_choice_input = input("Nhập lựa chọn của bạn (1-4): ").strip()
                if not extra_choice_input.isdigit():
                    print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
                    continue
                    
                extra_choice = int(extra_choice_input)
                
                if extra_choice == 1: 
                    print("--- Thêm đơn hàng mới ---") 
                    order_code = input("Nhập mã đơn hàng mới: ").strip().upper() 
                    status = input("Nhập trạng thái (PENDING/DELIVERING/COMPLETED/CANCELLED): ").strip().upper()
                    new_order = f"{order_code} - {status}" 
                    order_list.append(new_order) 
                    print("Thêm đơn hàng thành công!")
                    
                elif extra_choice == 2: 
                    print("--- Sửa đơn hàng theo vị trí ---")
                    index_update = input("Nhập vị trí đơn hàng cần sửa: ").strip()

                    if not index_update.isdigit(): 
                        print("Vị trí không hợp lệ!")
                        continue 
                        
                    index_update = int(index_update)

                    if index_update < 1 or index_update > len(order_list): 
                        print("Không tồn tại đơn hàng ở vị trí này!")
                        continue 
                        
                    update_code = input("Nhập mã đơn hàng mới: ").strip().upper()
                    update_status = input("Nhập trạng thái mới (PENDING/DELIVERING/COMPLETED/CANCELLED): ").strip().upper()
                    
                    order_list[index_update - 1] = f"{update_code} - {update_status}"
                    print("Cập nhật đơn hàng thành công!")

                elif extra_choice == 3: 
                    print("--- Xóa đơn hàng theo vị trí ---")
                    index_delete = input("Nhập vị trí đơn hàng cần xóa: ").strip()
                    
                    if not index_delete.isdigit():
                        print("Vị trí không hợp lệ!")
                        continue
                        
                    index_delete = int(index_delete)
                    
                    if index_delete < 1 or index_delete > len(order_list):
                        print("Không tồn tại đơn hàng ở vị trí này!")
                        continue
                    
                    removed_order = order_list.pop(index_delete - 1)
                    print(f"Đã xóa thành công đơn hàng: {removed_order}")

                elif extra_choice == 4:
                    break
                else:
                    print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

        case 3: 
            stats = {
                "PENDING": 0,
                "DELIVERING": 0,
                "COMPLETED": 0,
                "CANCELLED": 0
            }
            
            for order in order_list:
                parts = order.split(" - ")
                if len(parts) == 2:
                    status = parts[1].strip()
                    if status in stats:
                        stats[status] += 1
            
            # Hiển thị kết quả thống kê
            print("===== THỐNG KÊ ĐƠN HÀNG =====")
            print(f"PENDING: {stats['PENDING']}")
            print(f"DELIVERING: {stats['DELIVERING']}")
            print(f"COMPLETED: {stats['COMPLETED']}")
            print(f"CANCELLED: {stats['CANCELLED']}")
            print(f"Tổng số đơn hàng: {len(order_list)}")
            
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!") 