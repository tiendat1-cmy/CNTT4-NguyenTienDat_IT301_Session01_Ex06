# Phân tích bài 6 - chia lô đơn hàng 
# 1. phép - `batch / 2` cho kiểu dữ liệu
vì python nếu mà / thì kết quả là float còn // thì là lấy phần nguyên xuống 
Để chia đôi ta có biểu thức 
   batch = (batch + 1) // 2

Ví dụ với 625 đơn:
    (625 + 1) // 2 = 313

Lô lớn có 313 đơn, lô nhỏ có 312 đơn.
Tổng vẫn là 625 đơn, không bị mất đơn.
# 2. 
với 1000 đơn với capacity  = 500 
- bị chia thêm một lần vì :
Ban đầu batch = 1000, điều kiện batch >= 500 là đúng nên chương trình thực hiện chia đôi.
Sau lần chia đầu tiên, batch = 500. Lúc này lô đã bằng đúng sức chứa nhưng điều kiện batch >= 500 vẫn đúng nên chương trình tiếp tục chia thêm một lần nữa.
- sửa điều kiện while batch > capacity: như vậy vòng lặp 500 dừng k chia nữa 
# 3.- `capacity = 0`, lập bảng vài lượt đầu của `batch`
Khi capacity = 0, chương trình sẽ không dừng vì sau mỗi lần chia đôi, batch sẽ giảm dần nhưng khi còn 1 thì phép chia làm tròn lên vẫn cho kết quả bằng 1
Khi batch = 1, phép chia nguyên làm tròn lên vẫn ra 1. Vì capacity = 0 nên điều kiện batch > capacity luôn đúng.
Nếu sử dụng /, batch sẽ tiếp tục giảm dần về 0 nhưng không đạt chính xác 0 nên vòng lặp vẫn không dừng.
Cần kiểm tra dùng if capacity <= 0:
    return None
# 4.
Từ 1.000 lên 10.000 đơn, số lần chia tăng thêm 4 lần.
Từ 10.000 lên 100.000 đơn, số lần chia tăng thêm 3 lần.
Từ 100.000 lên 1.000.000 đơn, số lần chia tăng thêm 3 lần.
Như vậy khi số đơn tăng lên gấp 10 lần thì số lần chia chỉ tăng thêm khoảng 3 đến 4 lần, không tăng theo số lượng đơn ban đầu.
# 5. - Big-O của hàm là O(log n) chứ không phải O(n)
do mỗi lần lặp của vòng số đơn của lô sẽ giảm đi 1 nửa , mỗi lần lặp đều chia đôi số đơn nên số lần lặp phụ thuộc vào logarit của n.
Do đó độ phức tạp thời gian của hàm là:
O(log n)
Không phải O(n) vì chương trình không cần duyệt qua từng đơn hàng mà chỉ chia đôi số đơn sau mỗi lần lặp.
Tài liệu không gần ghi cơ số log bởi vì khi thay đổi chỉ khác nhau một hệ số hằng số .
# 6. - 8.000.000 đơn
Với 8.000.000 đơn và capacity = 500:
lấy 8.000.000 / 2 mũ 13 = 976,.. lớn hơn 500 lại chia tiếp 8.000.000 / 2^14 = 488,.. Lúc này số đơn của lô lớn nhất không vượt quá 500 nên dừng lại.
Vì vậy dự kiến chương trình cần 14 lần chia 
kiểm trứng thì chạy print(split_batches(8000000, 500))