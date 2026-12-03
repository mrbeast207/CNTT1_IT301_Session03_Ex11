# Phân tích và thiết kế: đọc số tiền người dùng nhập

## 1. Input / Output

- `digits_value(digits)`: nhận vào chuỗi `str`. Nếu toàn chữ số thì trả về số nguyên `int` (như `"007"` -> `7`, `"0"` -> `0`). Nếu rỗng `""` hoặc dính chữ/dấu lạ (`"12a"`, `"-5"`) thì trả về `None`.
- `parse_amount(text)`: nhận vào chuỗi `str`. Hợp lệ thì trả về số tiền `int` (`" 20.000 đ "` -> `20000`, `"0"` -> `0`). Gặp mấy ca bẫy như rỗng `""`, mỗi chữ `"đ"`, sai nhóm dấu chấm (`"1.23.456"`, `"1234.567"`, `".500"`, `"1.000."`, `"1..000"`) hay ký tự lạ (`"12a"`, `"-5.000"`, `"5,000"`) thì đều trả `None`.
- `total_amounts(texts)`: nhận list chuỗi `list[str]`. Trả về tuple `(tổng tiền hợp lệ, số dòng sai)`. Dòng nào lỗi thì bỏ qua và cộng 1 vào số dòng sai chứ không làm sập app (ví dụ `["120.000đ", "85.500", "abc", "1.000.000đ"]` -> `(1205500, 1)`, list rỗng `[]` -> `(0, 0)`).

## 2. Ba câu hỏi kiểm tra

**Với `digits_value`:**
- Cơ sở: chuỗi rỗng thì trả `None`, chuỗi 1 ký tự thì lấy vị trí trong `DIGITS` (không có trong `DIGITS` thì trả `None`).
- Phần ghép: gọi đệ quy cho phần đầu `digits[:-1]`, nếu kết quả ra `None` hoặc ký tự cuối không phải số thì trả `None`, còn không thì lấy `kết_quả_trước * 10 + chữ_số_cuối`.
- Tiến về cơ sở: mỗi lần cắt bớt 1 ký tự cuối nên chuỗi ngắn dần về độ dài 1.

**Với `total_amounts`:**
- Cơ sở: list rỗng thì trả về `(0, 0)`.
- Phần ghép: gọi đệ quy cho `texts[1:]` được `(tổng_sau, lỗi_sau)`, rồi parse `texts[0]`. Nếu `None` thì trả `(tổng_sau, lỗi_sau + 1)`, hợp lệ thì cộng tiền vào `tổng_sau`.
- Tiến về cơ sở: mỗi lần bỏ phần tử đầu `texts[1:]` nên list ngắn dần về rỗng.

## 3. Chạy tay `digits_value("305")`; `None` được truyền lên thế nào

Chạy tay `"305"`:
- `digits_value("305")` gọi `digits_value("30")`, giữ lại `'5'`.
- `digits_value("30")` gọi `digits_value("3")`, giữ lại `'0'`.
- `digits_value("3")` chạm cơ sở, trả về `3`.
- Quay ngược lên `"30"`: `3 * 10 + 0 = 30`.
- Quay ngược lên `"305"`: `30 * 10 + 5 = 305`.

Khi gặp ký tự lạ (như `'a'`): nếu nó nằm ở tầng cơ sở hoặc là ký tự cuối thì hàm trả `None` luôn. Tầng trên nhận được `prefix_value is None` nên cũng trả `None` thẳng lên trên mà không nhân cộng gì nữa.

## 4. Các bước của `parse_amount`

1. Cắt khoảng trắng hai đầu bằng `strip()`, rỗng thì bỏ luôn.
2. Nếu cuối chuỗi có `'đ'` thì cắt `'đ'` đi rồi cắt tiếp khoảng trắng trước nó (`rstrip()`), rỗng thì trả `None`.
3. Kiểm tra không có dấu phẩy/dấu trừ, rồi tách theo dấu chấm `.` để check từng nhóm: nhóm đầu 1-3 chữ số, mấy nhóm sau phải đúng 3 chữ số, tất cả đều nằm trong `DIGITS`.
4. Nối các nhóm lại và gọi `digits_value` để đổi ra số.

Phải dọn khoảng trắng với chữ `'đ'` trước rồi mới check nhóm dấu chấm, vì nếu check nhóm trước thì chuỗi hợp lệ kiểu `" 20.000 đ "` sẽ bị loại oan do dính dấu cách và chữ `'đ'`. Còn bước check nhóm dấu chấm phải làm trước `digits_value` vì `digits_value` chỉ đọc chuỗi thuần số.

## 5. Bỏ chữ số cuối và bỏ chữ số đầu

Bỏ chữ số cuối (`digits[:-1]`) tiện hơn vì cứ lấy kết quả nhỏ hơn nhân 10 rồi cộng số cuối là xong. Nếu làm kiểu bỏ chữ số đầu (`digits[1:]`) thì phải biết thêm độ dài của phần đuôi còn lại để nhân chữ số đầu với $10^{\text{độ dài đuôi}}$, hơi lằng nhằng hơn, nhất là khi có mấy số `0` đứng đầu như `"007"`.

## 6. Độ phức tạp & Bộ dữ liệu thử

**Độ phức tạp:**
- `digits_value`: chạy $d$ lần đệ quy, mỗi lần cắt chuỗi mất $O(d)$ nên tổng là $O(d^2)$ (tính theo số lần gọi hàm thì là $O(d)$).
- `total_amounts`: chạy $n$ lần đệ quy cho $n$ dòng, mỗi dòng xử lý mất $O(d^2)$ nên tổng là $O(n \cdot d^2)$.

**Dữ liệu thử:**
- `""` -> mong đợi `None`, chạy thật ra `None`
- `"đ"` -> mong đợi `None`, chạy thật ra `None`
- `"0"` -> mong đợi `0`, chạy thật ra `0`
- `" 20.000 đ "` -> mong đợi `20000`, chạy thật ra `20000`
- `"1.23.456"` -> mong đợi `None`, chạy thật ra `None`
- `"12a"` -> mong đợi `None`, chạy thật ra `None`