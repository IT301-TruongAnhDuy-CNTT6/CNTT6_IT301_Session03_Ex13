# PHÂN TÍCH – Bài 13: Đếm số cách ghép thẻ quà

> Lưu ý học thuật: đề bài quy định AI-0 (tự làm, không dùng AI). Tệp này là tài liệu tham khảo được tạo hỗ trợ; cần tự kiểm tra, hiểu và tuân thủ quy định của giảng viên trước khi nộp.

## 1. Phân tích Input/Output

### `clean_values(values)`
- **Input:** iterable/list các giá trị mệnh giá.
- **Output:** list tăng dần, chỉ gồm số nguyên dương; mỗi mệnh giá xuất hiện một lần.
- **Bẫy:** `[50, 20, 10, 20]` → `[10, 20, 50]`; `[0, -10, 20, 30]` → `[20, 30]`. Giá trị không phải số nguyên và `bool` cũng bị loại.

### `count_pay_ways_v1(amount, values)` và `count_pay_ways_v2(amount, values)`
- **Input:** `amount` là số nguyên nghìn đồng; `values` là danh sách mệnh giá.
- **Output:** số nguyên không âm, là số cách chọn các thẻ không phân biệt thứ tự.
- `amount < 0` → `0`; `amount == 0` → `1` (không chọn thẻ nào); amount dương không ghép được → `0`.
- Mệnh giá trùng chỉ tính một lần; mệnh giá 0/âm bị loại trước khi tính.
- Với amount không phải số nguyên, hai hàm trả `0`.

### `pay_ways_message(amount, values)`
- **Input:** số tiền và danh sách mệnh giá.
- **Output:** chuỗi thông báo; amount không phải số nguyên hoặc `amount <= 0` → `Số tiền không hợp lệ.`; không có cách ghép → thông báo không ghép được; có cách ghép → số cách và danh sách mệnh giá đã làm sạch, tăng dần.

## 2. Các giải pháp

### Giải pháp 1 – Đệ quy có ghi nhớ (top-down)

**Ý tưởng:** Xử lý lần lượt từng mệnh giá. Với mệnh giá hiện tại, thử dùng 0, 1, 2, … thẻ sao cho không vượt số tiền còn lại, rồi đệ quy sang mệnh giá kế tiếp. Cache kết quả theo cặp `(index, remaining)` để không tính lại cùng bài toán con.

**Minh họa:** Với 100 và `[10, 20, 50]`, xét số thẻ 10 có thể dùng (0 đến 10); với mỗi lựa chọn, xét số thẻ 20; phần còn lại được tạo bằng thẻ 50. Cộng số kết quả hợp lệ của các nhánh.

**Mã giả:**
```text
COUNT(index, remaining):
    nếu remaining = 0: trả 1
    nếu index = số_mệnh_giá: trả 0
    nếu (index, remaining) đã cache: trả cache
    total = 0
    coin = coins[index]
    với used từ 0 đến remaining // coin:
        total += COUNT(index + 1, remaining - used * coin)
    cache[(index, remaining)] = total
    trả total
```

**Ba câu hỏi kiểm tra đệ quy (Lesson 01):**
1. Điều kiện dừng là gì? `remaining == 0` (đã tạo đúng tổng) hoặc đã hết mệnh giá.
2. Mỗi lời gọi tiến gần điều kiện dừng thế nào? Mỗi lần gọi tăng `index` lên 1; vì vậy sau tối đa `n` bước sẽ hết mệnh giá.
3. Kết quả bài toán lớn được tạo từ bài toán nhỏ nào? Tổng kết quả của mọi lựa chọn số lượng thẻ ở mệnh giá hiện tại, gọi tiếp với các mệnh giá sau.

**Độ sâu call stack lớn nhất:** `n + 1` lời gọi (tối đa 7 với 6 mệnh giá), không phụ thuộc amount; không có nguy cơ đạt độ sâu 1.000 trong bài này. Cache có tối đa O(n × amount) trạng thái. Số lần gọi hàm thực tế gồm cả cache hit; số trạng thái được tính mới không vượt O(n × amount).

### Giải pháp 2 – Quy hoạch động bottom-up

**Ý tưởng:** Tạo mảng `dp` với `dp[x]` là số cách tạo tổng `x`; khởi tạo `dp[0] = 1`. Với từng mệnh giá, cập nhật các tổng tăng dần từ mệnh giá đó đến amount, nhờ đó cho phép dùng lại mệnh giá hiện tại và không phân biệt thứ tự thẻ.

**Minh họa:** Với 100 và `[10, 20, 50]`, bắt đầu `dp[0]=1`; cập nhật toàn bộ các tổng bằng thẻ 10, sau đó dùng thẻ 20 cập nhật tiếp, cuối cùng dùng thẻ 50. Giá trị `dp[100]` sau lượt cuối là 10.

**Mã giả:**
```text
dp[0..amount] = 0
dp[0] = 1
với mỗi coin trong coins:
    với total từ coin đến amount:
        dp[total] += dp[total - coin]
trả dp[amount]
```

## 3. Chạy tay: amount = 40, mệnh giá [10, 20]

### Giải pháp 1 – đệ quy có ghi nhớ

Các trạng thái được xét theo thứ tự (mỗi trạng thái chỉ tính mới một lần nhờ cache):
1. `COUNT(0, 40)`: thử dùng 0, 1, 2, 3, 4 thẻ 10.
2. `COUNT(1, 40)` → `COUNT(1, 20)` → `COUNT(1, 0)`.
3. `COUNT(1, 30)` → `COUNT(1, 10)`.
4. Các nhánh còn lại tại `COUNT(0,40)` tiếp tục gọi `COUNT(1,30)`, `COUNT(1,20)`, `COUNT(1,10)`, `COUNT(1,0)`; đây là các bài toán con trùng đã được cache.
5. Có 3 cách: `20+20`, `10+10+20`, `10+10+10+10`.

Trong đệ quy thuần không cache, các trạng thái `COUNT(1,30)`, `COUNT(1,20)`, `COUNT(1,10)` và `COUNT(1,0)` bị gọi/tính lại từ nhiều nhánh.

### Giải pháp 2 – bottom-up

Khởi tạo `dp[0..40] = 0`, `dp[0] = 1`.

- Sau khi xử lý coin 10: `dp[0]=1`, `dp[10]=1`, `dp[20]=1`, `dp[30]=1`, `dp[40]=1` (các ô bội 10; các ô khác bằng 0).
- Sau khi xử lý coin 20, cập nhật theo thứ tự tăng:
  - `dp[20] = dp[20] + dp[0] = 2`
  - `dp[30] = dp[30] + dp[10] = 2`
  - `dp[40] = dp[40] + dp[20] = 3`
- Kết quả `dp[40] = 3`.

## 4. Đo thời gian bằng `timeit`

- Python: **3.13.5**
- Máy đo: **Linux-6.18.64-x86_64-with-glibc2.41**
- CPU: **Không cung cấp thông tin CPU**
- Dữ liệu: `[1, 2, 5, 10, 20, 50]`; mỗi dòng là thời gian trung bình một lần gọi. v1 chạy 100 lần/mức, v2 chạy 1.000 lần/mức. Thời gian có thể thay đổi theo máy và tải hệ thống.

| Amount (nghìn đồng) | v1 đệ quy + cache (ms/lần) | v2 bottom-up (ms/lần) |
|---:|---:|---:|
| 50 | 0.160017 | 0.008812 |
| 100 | 0.523748 | 0.021244 |
| 150 | 1.055222 | 0.033420 |
| 200 | 1.635605 | 0.043782 |

### Đếm lời gọi đệ quy

`count_pay_ways_v1` dùng `functools.lru_cache`. Có thể xem `cache_info()` bằng cách đưa hàm đệ quy có cache ra phạm vi kiểm thử; trong bản triển khai hàm cache là hàm nội bộ nên không xuất cache statistics ra giao diện công khai. Số trạng thái được tính mới tối đa là `(số mệnh giá + 1) × (amount + 1)`; cache hit là các lời gọi lặp được phục vụ từ cache.

### Số lời gọi và cache của giải pháp đệ quy

Đếm trên đúng recurrence top-down của v1 (một lần gọi cho mỗi lần truy cập hàm cache):

| Amount | Lượt gọi tổng | Cache hits | Cache misses | Trạng thái lưu |
|---:|---:|---:|---:|---:|
| 50 | 307 | 1003 | 307 | 307 |
| 100 | 607 | 4182 | 607 | 607 |
| 150 | 907 | 9540 | 907 | 907 |
| 200 | 1207 | 17069 | 1207 | 1207 |

`cache_info()` phân biệt cache hit/miss; số trạng thái thực sự tính mới chính là cache misses. Các lần gọi trùng được tính là cache hits và không chạy lại phần thân hàm.

## 5. So sánh và lựa chọn

| Tiêu chí | v1: đệ quy + ghi nhớ | v2: bottom-up |
|---|---|---|
| Thời gian (Big-O) | O(n × A × A/c_min) cận trên đơn giản do thử nhiều số lượng thẻ ở mỗi trạng thái | O(n × A) |
| Bộ nhớ phụ (kể cả call stack) | O(n × A) cache + O(n) call stack | O(A), không dùng call stack đệ quy |
| Kết quả đo | Xem bảng timeit; thường chậm hơn do overhead gọi hàm và cache | Xem bảng timeit; thường nhanh hơn |
| Dễ đọc, bảo trì | Thể hiện rõ tư duy chia bài toán; cần hiểu cache và đệ quy | Vòng lặp và mảng DP trực quan, dễ kiểm soát |
| Phù hợp bối cảnh | Đạt độ sâu an toàn do chỉ đệ quy theo số mệnh giá; phù hợp minh họa top-down | Rất phù hợp màn hình cần phản hồi nhanh tới A=1.000 |

**Lựa chọn:** `pay_ways_message` sử dụng v2. V2 có thời gian O(n × A), bộ nhớ O(A), không phụ thuộc giới hạn call stack và phù hợp yêu cầu phản hồi trong 2 giây với amount tới 1.000. V1 vẫn được giữ để so sánh hai cách tiếp cận và trả cùng kết quả.

## 6. Kiểm tra kịch bản

Chạy:
```bash
python the_qua.py
python kiem_tra.py
```
