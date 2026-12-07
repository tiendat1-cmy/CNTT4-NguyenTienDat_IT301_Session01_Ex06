def split_batches(n_orders, capacity):
    # chỗ sửa cần phải kiểm tra cấu hình sức chứa trước k được bé hơn 0 
    if capacity <= 0:
        return None
    batch = n_orders
    splits = 0
    # đạt đúng sức chứa thì dừng 
    while batch > capacity:
        batch = (batch + 1) // 2
        splits += 1
    return splits, batch
# big-O thời gian theo n (số đơn)
COMPLEXITY = "O(log n)"


print("10.000 đơn, lô tối đa 500:", split_batches(10000, 500))
print("1.000 đơn, lô tối đa 500:", split_batches(1000, 500))
print("300 đơn, lô tối đa 500:", split_batches(300, 500))
print("1.000.000 đơn, lô tối đa 500:", split_batches(1000000, 500))
print("Big-O ghi trong tài liệu:", COMPLEXITY)
print("Cấu hình lỗi, lô tối đa 0:", split_batches(100, 0))