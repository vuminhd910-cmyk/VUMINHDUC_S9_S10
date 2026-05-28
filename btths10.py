
cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print("\n" + "="*20 + " SHOPEE CART MANAGEMENT CLI " + "="*20)
    print("1. Xem chi tiết giỏ hàng và Tổng tiền")
    print("2. Thêm sản phẩm mới hoặc Tăng số lượng")
    print("3. Cập nhật số lượng sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")
    print("="*68)
    
    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()
    
    match choice:
        
        case "1":
            if len(cart_items) == 0:
                print("\n[THÔNG BÁO] Giỏ hàng của bạn đang trống.")
            else:
                print("\n" + "="*70)
                print(f"{'MÃ SP':<10}{'TÊN SẢN PHẨM':<25}{'SỐ LƯỢNG':<10}{'ĐƠN GIÁ (VND)':<15}{'THÀNH TIỀN':<15}")
                print("-" * 70)
                
                total_quantity = 0
                total_amount = 0
                
                for item in cart_items:
                    product_id = item[0]
                    product_name = item[1]
                    quantity = item[2]
                    price = item[3]
                    
                    subtotal = quantity * price
                    total_quantity += quantity
                    total_amount += subtotal
                    
                    print(f"{product_id:<10}{product_name:<25}{quantity:<10}{price:<15}{subtotal}")
                    
                print("-" * 70)
                print(f"-> TỔNG SỐ LƯỢNG: {total_quantity} sản phẩm")
                print(f"-> TỔNG TIỀN THANH TOÁN: {total_amount} VND")
                print("="*70)

    
        case "2":
            print("\n--- THÊM SẢN PHẨM / TĂNG SỐ LƯỢNG ---")
            product_id = input("Nhập mã sản phẩm: ").strip().upper()
            
            if product_id == "":
                print("[LỖI] Mã sản phẩm không được để trống.")
                continue
                
            quantity_str = input("Nhập số lượng: ").strip()
            # Bẫy dữ liệu 1: Kiểm tra số lượng phải là số nguyên dương (> 0)
            if not quantity_str.isdigit() or quantity_str == "0":
                print("[LỖI] Số lượng sản phẩm phải là số nguyên lớn hơn 0.")
                continue
            quantity = int(quantity_str)
            
        
            is_exist = False
            for item in cart_items:
                if item[0] == product_id:
                    item[2] += quantity  
                    is_exist = True
                    print(f"[THÀNH CÔNG] Mã {product_id} đã tồn tại. Đã cộng dồn thêm {quantity} vào giỏ hàng.")
                    break
                    
            if not is_exist:
                product_name = input("Nhập tên sản phẩm mới: ").strip()
                if product_name == "":
                    print("[LỖI] Tên sản phẩm không được để trống.")
                    continue
                    
                price_str = input("Nhập đơn giá (VND): ").strip()
                if not price_str.isdigit():
                    print("[LỖI] Đơn giá không hợp lệ (phải là số nguyên không âm).")
                    continue
                price = int(price_str)
                
                
                cart_items.append([product_id, product_name, quantity, price])
                print(f"[THÀNH CÔNG] Đã thêm mới sản phẩm {product_id} vào giỏ hàng.")

        case "3":
            print("\n--- CẬP NHẬT SỐ LƯỢNG SẢN PHẨM ---")
            product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
            
           
            found_index = -1
            for i in range(len(cart_items)):
                if cart_items[i][0] == product_id:
                    found_index = i
                    break
                    
            if found_index == -1:
                print(f"[LỖI] Mã sản phẩm {product_id} không tồn tại trong giỏ hàng.")
                continue
                
            quantity_str = input(f"Nhập số lượng mới cho {cart_items[found_index][1]}: ").strip()
            # Bẫy dữ liệu 1: Kiểm tra tính hợp lệ của số lượng mới
            if not quantity_str.isdigit() or quantity_str == "0":
                print("[LỖI] Số lượng cập nhật phải là số nguyên lớn hơn 0.")
                continue
                
            cart_items[found_index][2] = int(quantity_str)
            print(f"[THÀNH CÔNG] Đã cập nhật số lượng sản phẩm {product_id} thành {quantity_str}.")

        case "4":
            print("\n--- XÓA SẢN PHẨM KHỎI GIỎ HÀNG ---")
            product_id = input("Nhập mã sản phẩm muốn xóa: ").strip().upper()
            
            found_index = -1
            for i in range(len(cart_items)):
                if cart_items[i][0] == product_id:
                    found_index = i
                    break
                    
            if found_index == -1:
                print(f"[LỖI] Mã sản phẩm {product_id} không tồn tại trong giỏ hàng.")
                continue
                
            removed_item = cart_items.pop(found_index)
            print(f"[THÀNH CÔNG] Đã xóa hoàn toàn sản phẩm [{removed_item[1]}] khỏi giỏ hàng.")

       
        case "5":
            print("\n[CẢM ƠN] Đã sử dụng hệ thống Shopee Cart Management. Hẹn gặp lại!")
            break
        case _:
            print("[LỖI] Lựa chọn không hợp lệ! Vui lòng chỉ nhập số từ 1 đến 5.") 