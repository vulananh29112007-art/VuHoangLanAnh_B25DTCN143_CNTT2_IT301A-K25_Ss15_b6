# Phân tích lỗi: dải Giá tốt

## 1. Chạy tay k = 3

Danh sách ban đầu: `[259, 99, 149, 389, 129, 99, 459, 75, 199]` (gồm 9 phần tử, chỉ số `0..8`).

| Lượt | `min_index` | List sau lượt |
|---|---|---|
| Lượt 1 (`i = 0`) | `7` (giá trị `75`, đổi chỗ với `prices[0] = 259`) | `[75, 99, 149, 389, 129, 99, 459, 259, 199]` |
| Lượt 2 (`i = 1`) | `1` (giá trị `99`, không có phần tử nào nhỏ hơn hẳn) | `[75, 99, 149, 389, 129, 99, 459, 259, 199]` |
| Lượt 3 (`i = 2`) | `5` (giá trị `99`, đổi chỗ với `prices[2] = 149`) | `[75, 99, 99, 389, 129, 149, 459, 259, 199]` |

- **Kết quả trả về:** `prices[:3]` là `[75, 99, 99]` — **đúng** 3 giá thấp nhất theo thứ tự tăng dần.
- **Vì sao trang shop vẫn bị lỗi:** Hàm đã hoán đổi trực tiếp trên tham số `prices` truyền vào. Sau khi gọi `cheapest_k(prices, 3)`, danh sách gốc của trang shop bị biến đổi từ `[259, 99, 149, 389, 129, 99, 459, 75, 199]` thành `[75, 99, 99, 389, 129, 149, 459, 259, 199]`, làm đảo lộn thứ tự hiển thị sản phẩm đang đăng bán trên trang chính.

## 2. Lỗi đổi list gốc

- **Dòng gây lỗi:**
  ```python
  prices[i], prices[min_index] = prices[min_index], prices[i]
  ```
  Do `prices` trong Python là tham chiếu đến chính đối tượng `list` ở bên ngoài, phép gán hoán đổi này sửa trực tiếp nội dung của list gốc.
- **Cách sửa mà vẫn giữ đúng giải thuật:** Tạo một bản sao nông ngay đầu hàm (sau khi kiểm tra điều kiện biên), chẳng hạn `data = list(prices)` hoặc `data = prices[:]`, rồi thực hiện toàn bộ các lượt Selection sort và cắt lát `data[:limit]` trên bản sao `data`. Nhờ đó giải thuật Selection sort `k` lượt giữ nguyên hoàn toàn, còn list `prices` gốc không bị thay đổi.

## 3. Lỗi với k âm

- Với `k = -2`:
  - Vòng `for i in range(-2):` chạy **0 lượt** (vì `range(-2)` rỗng trong Python).
  - Sau vòng lặp, biểu thức trả về `prices[:-2]` thực hiện cắt lát với chỉ số âm, trả về **7 phần tử đầu tiên và bỏ 2 phần tử cuối** (ví dụ với list 9 phần tử `[259, 99, 149, 389, 129, 99, 459, 75, 199]`, `prices[:-2]` trả về `[259, 99, 149, 389, 129, 99, 459]`), hoàn toàn sai so với mong đợi `[]`.
- **Vì sao `k = 0` lại tình cờ đúng:**
  - `for i in range(0):` cũng chạy 0 lượt, và `prices[:0]` cắt từ đầu đến chỉ số `0` nên trả về `[]`. Đây chỉ là sự trùng hợp của cú pháp slice `[:0]`, không phải vì hàm đã xử lý đúng `k <= 0`.

## 4. Lỗi khi k lớn hơn số món

Với list 4 món `[120, 80, 95, 60]` (chỉ số hợp lệ `0..3`) và `k = 10`:
- Các lượt `i = 0, 1, 2, 3` vẫn chạy bình thường (lần lượt đưa `60, 80, 95, 120` về đầu).
- **Lỗi `IndexError` xảy ra ở lượt `i = 4`** tại dòng:
  ```python
  prices[i], prices[min_index] = prices[min_index], prices[i]
  ```
- **Nguyên nhân:** Vòng `for i in range(10)` vẫn tiếp tục tăng `i` lên `4` dù list chỉ có 4 phần tử (`len(prices) == 4`). Khi `i = 4`, `min_index = 4`, vòng `for j in range(5, 4)` không chạy lượt nào, và đến dòng hoán đổi `prices[4]` thì vượt quá chỉ số hợp lệ (`0..3`), gây ra `IndexError: list index out of range`.

## 5. Số phép so sánh của k lượt

Khi chạy `k` lượt Selection sort trên `n` món (với `k < n`):
- Lượt 1 (`i = 0`): so sánh `n - 1` lần.
- Lượt 2 (`i = 1`): so sánh `n - 2` lần.
- ...
- Lượt `k` (`i = k - 1`): so sánh `n - k` lần.

Tổng số phép so sánh:
$$(n - 1) + (n - 2) + \dots + (n - k) = k \cdot n - \frac{k(k + 1)}{2}$$

Tính cụ thể cho `n = 2000, k = 5`:
- **Chạy 5 lượt Selection sort:**
  $$5 \cdot 2000 - \frac{5 \cdot 6}{2} = 10000 - 15 = 9985 \text{ phép so sánh}$$
  (tức `1999 + 1998 + 1997 + 1996 + 1995 = 9985`).
- **Xếp cả list (`n - 1` lượt Selection sort):**
  $$\frac{n(n - 1)}{2} = \frac{2000 \cdot 1999}{2} = 1\,999\,000 \text{ phép so sánh}$$
- **So sánh:** Chạy `k = 5` lượt chỉ tốn `9985` phép so sánh, ít hơn gần `200` lần (tiết kiệm `1\,989\,015` phép so sánh, giảm khoảng `99.5%`) so với xếp toàn bộ list.

## 6. Khi nào chạy k lượt

- **Nên chạy `k` lượt Selection sort** khi `k` nhỏ hơn rất nhiều so với `n` (`k << n`, chẳng hạn lấy top `5` hoặc `10` sản phẩm giá tốt trong shop có hàng nghìn sản phẩm), và chỉ cần lấy đúng `k` phần tử nhỏ nhất mà không cần sắp xếp toàn bộ danh sách. Khi đó độ phức tạp thời gian là `O(k * n)` thay vì `O(n^2)` (hoặc `O(n log n)` nếu dùng thuật toán khác) và dễ cài đặt tại chỗ.
- **Hai cách tốn số phép so sánh như nhau** khi `k >= n - 1` (vì sau `n - 1` lượt, phần tử cuối cùng tự động đúng vị trí; khi giới hạn bởi `limit = min(k, n)`, chạy `n` lượt hay `n - 1` lượt đều thực hiện đúng `n(n - 1)/2` phép so sánh do lượt cuối `i = n - 1` có `range(n, n)` rỗng nên tốn `0` phép so sánh).

## 7. Bộ nhớ phụ

- **Bộ nhớ phụ sau khi sửa:** `O(n)` theo kích thước `n` của `prices`, vì câu lệnh `data = list(prices)` tạo một bản sao mới chứa đầy đủ `n` phần tử của danh sách đầu vào (ngoài ra các biến đếm `limit`, `i`, `j`, `min_index` chỉ tốn `O(1)`).
- **Ý tưởng giữ list gốc mà không chép cả list:**
  - Duy trì một danh sách kết quả (hoặc min-heap / mảng nhỏ) kích thước tối đa `k`, hoặc theo dõi tập `k` chỉ số đã chọn (`used_indices`) bằng một cấu trúc kích thước `O(k)`: ở mỗi lượt trong `k` lượt, quét qua `prices` (chỉ đọc, không ghi đè) để tìm giá trị nhỏ nhất chưa nằm trong các chỉ số đã chọn và thêm giá trị đó vào danh sách kết quả. Khi `k << n`, bộ nhớ phụ giảm xuống còn `O(k)` mà list `prices` gốc vẫn giữ nguyên.

## 8. Bộ dữ liệu thử

| Trường hợp | Dữ liệu (`prices, k`) | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|---|
| List rỗng | `([], 3)` | `[]` | `[]` |
| `k = 0` | `([259, 99, 149], 0)` | `[]` | `[]` |
| `k` âm | `([259, 99, 149, 389], -2)` | `[]` | `[]` |
| `k` lớn hơn số món | `([120, 80, 95, 60], 10)` | `[60, 80, 95, 120]` | `[60, 80, 95, 120]` |
| Giá trùng nhau | `([99, 149, 99, 75, 99], 3)` | `[75, 99, 99]` | `[75, 99, 99]` |
