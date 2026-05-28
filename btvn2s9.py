express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]
express_orders.append("GE104")
express_orders.insert(0, "GE100-FAST")
express_orders[2] = "GE102-UPDATED"
express_orders.remove("GE103-CANCEL")
current_order = express_orders.pop(0)

print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order) 


# lỗi: dòng express_orders[1] = "GE102-UPDATED" sửa nhầm đơn hàng "GE101" Sau khi chèn "GE100-FAST", "GE102-WRONG" 
# Lý do sai: Sau khi chèn "GE100-FAST" vào đầu, vị trí index của các phần tử cũ tăng lên 1 đơn vị. Lúc này, "GE101" đã chuyển sang nắm giữ index 1. 
# Lệnh express_orders[1] vô tình đè lên dữ liệu của "GE101".


