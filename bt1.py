

# # mẫu gốc 
# # Danh sách đơn hàng ban đầu
# delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# # Thêm đơn hàng mới vào cuối danh sách
# delivery_orders.append("GE004")

# # Chèn đơn hàng hỏa tốc vào đầu danh sách
# delivery_orders.insert(0, "GE000")

# # Sửa mã đơn hàng GE002 thành GE002-UPDATED
# delivery_orders[1] = "GE002-UPDATED"

# # Xóa đơn hàng bị khách hủy
# delivery_orders.remove(3)

# # Lấy đơn hàng cuối cùng ra để bàn giao cho tài xế khác
# delivery_orders.pop()

# print("Danh sách đơn hàng còn lại:", delivery_orders)
# print("Đơn hàng được bàn giao:", transferred_order)


# phân tích lỗi: 
# sau khi chạy câu lệnh delivery_orders đó sẽ thay thành GE00 vào vị trí đầu tiên do 0 là vị trí đầu list
# sai cật nhập cần gọi ra 1 lần để thoả mãn điều kiện đó nó không tự thay dữ liệu 
# sai do lỗi cú pháp do nó đang cần tìm dữ liệu chứ ko phải số 
# phương thức remove theo giá trị  
# muốn xoá hàng thì cần cả xoá sau đó in ra 
# chương trình pop : xoá theo chỉ số dữ liệu 
# bởi transferred_order chưa được khai báo lần nào nên lỗi 
#  lưu đơn pop() thì cứ print là ra 

# sửa code 

# Danh sách đơn hàng ban đầu
delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]

# Thêm đơn hàng mới vào cuối danh sách
delivery_orders.append("GE004")
print(delivery_orders)

# Chèn đơn hàng hỏa tốc vào đầu danh sách
delivery_orders.insert(0, "GE000")
print(delivery_orders)

# Sửa mã đơn hàng GE002 thành GE002-UPDATED
delivery_orders[2] = "GE002-UPDATED"
print(delivery_orders)

# Xóa đơn hàng bị khách hủy
delivery_orders.remove('GE003-CANCEL')
print(delivery_orders)

# Lấy đơn hàng cuối cùng ra để bàn giao cho tài xế khác
transferred_order = delivery_orders.pop()


print("Danh sách đơn hàng còn lại:", delivery_orders)
print("Đơn hàng được bàn giao:", transferred_order)
