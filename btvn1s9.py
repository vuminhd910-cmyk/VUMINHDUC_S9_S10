delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

delivery_orders.append("GE004")

delivery_orders.insert(0, "GE000")

delivery_orders[2] = "GE002-UPDATED"

delivery_orders.remove("GE003-CANCEL")

transferred_order = delivery_orders.pop()

print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)

# lỗi 1: do việc thêm phần tử ge004 vào cuối , và tiếp tục thêm phần tử ge000 vào vị trí index 0 
# nên khi việc cập nhật delivery_orders[1] = "GE002-UPDATED" sửa sai đơn hàng cần cập nhật
# lỗi 2: delivery_orders.remove(3) sai vì rong danh sách của chúng ta chỉ toàn các chuỗi ký tự (String) như "GE001", "GE002", không hề có số 3 nào cả.
#  Vì vậy Python đã quăng lỗi ValueError: list.remove(x): x not in list.   