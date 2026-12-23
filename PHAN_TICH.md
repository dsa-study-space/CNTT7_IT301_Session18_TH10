# Phân tích và thiết kế: xếp hạng cửa hàng Thế Giới Di Động

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xếp hạng theo tiêu chí | Chuỗi tiêu chí cách nhau bởi dấu phẩy (`str`) | Danh sách cửa hàng đã xếp hạng dạng `STT. Mã \| Tỉnh \| Doanh thu triệu \| Số đơn đơn \| Điểm điểm` | `Lỗi: Tiêu chí không hợp lệ: <tc>`, `Lỗi: Tiêu chí bị lặp: <tc>`, `Lỗi: Cần ít nhất một tiêu chí` |
| 2. Xem k cửa hàng dẫn đầu | Chuỗi tiêu chí (`str`), số cửa hàng `k` (`str`) | `k` dòng đầu tiên của bảng xếp hạng | Báo lỗi tiêu chí trước (giống chức năng 1); nếu tiêu chí hợp lệ nhưng `k` sai: `Lỗi: Số cửa hàng phải từ 1 đến <n>` |
| 3. Cập nhật số liệu cửa hàng | Mã cửa hàng (`str`), doanh thu mới (`str`), số đơn mới (`str`) | `Đã cập nhật <MÃ>` | Báo mã không có trước: `Lỗi: Không có cửa hàng <mã>`; sau đó `Lỗi: Doanh thu phải là số nguyên từ 0 đến 100000 (triệu đồng)` hoặc `Lỗi: Số đơn phải là số nguyên từ 0 đến 100000` |
| 4. Đo bản cũ và bản mới | Không có | Bảng `n \| bản cũ (ms) \| bản mới (ms)` cho `n = 250, 500, 1000` | Không có |
| 5. Thoát | Lựa chọn menu `5` | `Tạm biệt!` và kết thúc chương trình | Nhập menu ngoài `1-5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `report = Report(make_stores())`.
2. Lặp vô hạn:
   - In menu chính (`show_menu()`).
   - Đọc lựa chọn `choice = input("Chọn chức năng (1-5): ").strip()`.
   - Trong khối `try ... except ValueError as error`:
     - `1`: in danh sách `ALLOWED`, đọc chuỗi tiêu chí, gọi `show_rows(report.rank(criteria_text))`.
     - `2`: đọc chuỗi tiêu chí và `k`, gọi `show_rows(report.top(criteria_text, k_text))`.
     - `3`: đọc mã, doanh thu, số đơn, gọi `report.update(...)`, in `Đã cập nhật <MÃ>`.
     - `4`: in tiêu đề bảng và gọi `benchmark()`, in từng dòng `{n} | {old_ms:.1f} | {new_ms:.1f}`.
     - `5`: in `Tạm biệt!` và `break`.
     - Khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.
   - Nếu bắt được `ValueError`, in `Lỗi: <thông báo>` và quay lại menu.

## 3. Bản cũ: số phép so sánh, vì sao đúng, vì sao chậm

- Trong `SlowReport.rank`, với `c` tiêu chí người dùng nhập và thêm `"mã tăng"` ở cuối, tổng số lượt Bubble sort là `c + 1`.
- Mỗi lượt Bubble sort trên `n` cửa hàng thực hiện:
  $$\sum_{i=0}^{n-2} (n - 1 - i) = \frac{n(n - 1)}{2}$$
  phép so sánh.
- Tổng số phép so sánh là:
  $$(c + 1) \cdot \frac{n(n - 1)}{2} \in O(c \cdot n^2)$$
- **Vì sao bản cũ đúng thứ tự:** Bubble sort là thuật toán sắp xếp **ổn định** (chỉ đổi chỗ khi phần tử trước kém ưu tiên hơn hẳn phần tử sau, không đổi chỗ khi bằng nhau). Bản cũ duyệt `reversed(criteria)` nên xếp từ tiêu chí phụ nhất (`mã tăng`) lên tiêu chí chính nhất. Khi xếp theo tiêu chí chính, các cửa hàng bằng nhau vẫn giữ nguyên thứ tự đã xếp ở các tiêu chí phụ trước đó.
- **Vì sao chậm:** Độ phức tạp thời gian là $O(c \cdot n^2)$; khi `n` tăng gấp đôi thì thời gian tăng khoảng 4 lần.

## 4. Thiết kế Report và Big-O

- **Khóa tuple:**
  - Gọi `parse_criteria(criteria_text)` để chuẩn hóa và kiểm tra lỗi giống hệt bản cũ.
  - Chuyển từng tiêu chí thành cặp `(index, sign)` với `sign = -1` nếu `"giảm"`, `sign = 1` nếu `"tăng"`.
  - Với mỗi cửa hàng `s`, hàm `make_key(s)` tạo tuple gồm `-s[idx]` (cho tiêu chí số giảm) hoặc `s[idx]` (cho tiêu chí tăng, kể cả chuỗi `tỉnh`), và đặt **`s[0]` (mã cửa hàng)** ở cuối tuple.
  - Vì Python so sánh tuple theo thứ tự từ điển (từ trái sang phải), nên khi các tiêu chí chính bằng nhau, các tiêu chí sau sẽ được so tiếp; nếu tất cả tiêu chí đều bằng nhau thì mã cửa hàng nhỏ hơn sẽ đứng trước — cho cùng kết quả với `SlowReport`.
  - Nhờ chỉ đổi dấu trường số, cách này xử lý tự nhiên trường hợp trộn chiều tăng và giảm (`tỉnh tăng, doanh thu giảm`).
- **Bản chép:** Trả về `[s[:] for s in sorted(self.stores, key=make_key)]` để mỗi dòng kết quả là một list mới; sửa dữ liệu trả về không làm thay đổi `self.stores`.
- **Big-O:**
  - `Report.rank`: `parse_criteria` tốn $O(c)$, Timsort (`sorted`) với khóa tuple tốn $O(n \log n)$ (so sánh khóa tối đa $c + 1$ phần tử), sao chép list tốn $O(n)$. Tổng: **$O(c \cdot n \log n)$** (với `c <= 4` coi như $O(n \log n)$).
  - `Report.top`: $O(n \log n)$ do gọi `rank`, kiểm tra `k` tốn $O(1)$, cắt `rows[:k]` tốn $O(k)$.
  - `Report.update`: tìm tuyến tính theo mã trong `self.stores` tốn $O(n)$, kiểm tra và cập nhật tốn $O(1)$.

## 5. Số đo

Phiên bản Python: `Python 3.11.9` (Windows).

| n | bản cũ (ms) | bản mới (ms) |
|---|---|---|
| 250 | 8.2 | 0.3 |
| 500 | 35.6 | 0.4 |
| 1000 | 147.5 | 0.8 |

Nhận xét:
- Với bản cũ (`SlowReport`): `35.6 / 8.2 ≈ 4.34` lần (250 → 500), `147.5 / 35.6 ≈ 4.14` lần (500 → 1000) — khớp lý thuyết $O(n^2)$ tăng ~4 lần khi `n` gấp đôi.
- Với bản mới (`Report`): thời gian tăng rất chậm (`0.3 → 0.4 → 0.8 ms`, ~1.3–2.0 lần khi `n` gấp đôi), khớp lý thuyết $O(n \log n)$.

## 6. Nghiên cứu mở rộng: key và cmp_to_key

- Cơ chế `sorted(..., key=...)` sử dụng mô hình **decorate – sort – undecorate**: mỗi phần tử trong danh sách chỉ được gọi hàm `key` đúng **1 lần** để tạo khóa, sau đó Timsort so sánh trực tiếp các khóa đã tính bằng C, cuối cùng trả về danh sách phần tử gốc.
- `functools.cmp_to_key` bọc hàm so sánh 2 tham số thành một đối tượng khóa có các phương thức `__lt__`, `__gt__`, ... nên hàm so sánh bị gọi ở **mỗi bước so sánh** trong quá trình sắp xếp (và chịu thêm overhead gọi hàm Python).
- Kết quả chạy `nghien_cuu.py` với `n = 10.000` cửa hàng (Python 3.11.9):
  - `key`: **10.000** lần gọi hàm khóa, **5.91 ms**
  - `cmp_to_key`: **119.808** lần gọi hàm so sánh, **18.01 ms**
- Nguồn tham khảo:
  - Python Documentation — *Sorting Techniques*: https://docs.python.org/3/howto/sorting.html
  - Python Documentation — `functools.cmp_to_key`: https://docs.python.org/3/library/functools.html#functools.cmp_to_key
