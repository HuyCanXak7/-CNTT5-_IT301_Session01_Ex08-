1. Tính số trang
Công thức làm tròn lên, chỉ dùng phép tính số nguyên:
(n_orders + size - 1) // size
2. Lỗi vị trí trang và trang 0:
start = (page - 1) * size
3. Bộ nhớ của cách làm cũ:
orders[::-1] tạo danh sách mới có toàn bộ số đơn. Với 50.000 đơn, nó tạo thêm 50.000 phần tử tham chiếu. Vì vậy, bộ nhớ phụ của get_page hiện tại là O(n); lát cắt trang còn tạo thêm tối đa size phần tử nữa.  
4. Lấy trang mà không sao chép toàn bộ danh sách:
start_index = len(orders) - 1 - (page - 1) * size