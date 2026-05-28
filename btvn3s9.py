order_list = ["GE001", "GE002", "GE003"] 
while True: 
    print("""
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Thêm đơn hàng mới
3. Xóa đơn hàng theo mã
4. Thoát chương trình 
          """)
    choose = int(input("Mời bạn nhập lựa chọn(1-4): "))
    if choose < 1 or choose > 4:
        print("Lựa chọn không hợp lệ, vui lòng chọn từ 1-5")
        continue

    match choose: 
        case 4: 
            print("Thoát chương trình (pái paiiiii nhóoooooo)")
            break 
        case 1: 
            if len(order_list) == 0 : 
                print("Danh sách rỗng ")
            else: 
                print("Danh sách đơn hàng hiện tại")
                for i in range(len(order_list)): 
                    print(f"{i +1}. {order_list[i]}")
        case 2: 
            new_order = input("Nhập mã đơn hàng mới(ví dụ: GE004.... ): ").strip().upper()
            order_list.append(new_order) 
            print(order_list) 
        case 3: 
            delete_order = input("Nhập mã đơn hàng cần xóa: ").strip().upper() 
            if delete_order in order_list: 
                order_list.remove(delete_order) 
                print(order_list)
            else: 
                print("Không tìm thấy đơn hàng cần xóa") 
        case _ : 
            print("Vui lòng nhập lại lựa chọn")
            
