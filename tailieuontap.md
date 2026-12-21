# Danh sách 60 bài tập Python kèm thuật toán và lời giải chi tiết

Tổng hợp 60 bài tập thực hành Python được chia thành 4 chủ đề chính: **Cấu trúc điều khiển**, **List**, **Dictionary** và **String**. Mỗi bài bao gồm đề bài, ví dụ mẫu, **thuật toán (cấu trúc vận hành)** và **code giải thích chi tiết từng dòng**.

---

## Phần 1: Cấu trúc điều khiển (15 bài)

### Bài 1: Vé vào cổng công viên (`dk01`)

* **Đề bài:** Công viên nước bán vé theo độ tuổi: dưới 6 tuổi được **miễn phí** (giá 0); từ 6 đến 15 tuổi giá **30000**; từ 16 đến 59 tuổi giá **60000**; từ 60 tuổi trở lên giá **20000**. Nhập tuổi của khách, in ra giá vé.
* **Input:** Một số nguyên là tuổi của khách.
* **Output:** Một số nguyên là giá vé.
* **Ví dụ:** `10` $\rightarrow$ `30000` | `70` $\rightarrow$ `20000`
* **Thuật toán & Cấu trúc vận hành:**
  1. Đọc dữ liệu tuổi và ép kiểu sang số nguyên (`int`).
  2. Sử dụng cấu trúc rẽ nhánh bậc thang `if - elif - else` để kiểm tra tuần tự từ khoảng nhỏ nhất đến lớn nhất.
  3. Vì điều kiện trước đã loại bỏ các giá trị nhỏ hơn, nhánh `elif` tiếp theo chỉ cần kiểm tra cận trên (ví dụ: sau `tuoi < 6` thì `elif tuoi <= 15` tự động hiểu là $6 \le \text{tuoi} \le 15$).
  4. In biến `gia` sau khi thoát khỏi khối rẽ nhánh.

```python
tuoi = int(input())       # Nhập chuỗi từ bàn phím và ép kiểu sang số nguyên (tuổi)
if tuoi < 6:              # Nếu tuổi nhỏ hơn 6
    gia = 0               # Giá vé là 0 (miễn phí)
elif tuoi <= 15:          # Ngược lại (đã >= 6), nếu tuổi <= 15
    gia = 30000           # Giá vé là 30000
elif tuoi <= 59:          # Ngược lại (đã >= 16), nếu tuổi <= 59
    gia = 60000           # Giá vé là 60000
else:                     # Các trường hợp còn lại (từ 60 tuổi trở lên)
    gia = 20000           # Giá vé là 20000
print(gia)                # In ra giá vé
```

### Bài 2: Đèn giao thông (`dk02`)

* **Đề bài:** Hệ thống mô phỏng đèn giao thông nhận vào mã màu đèn: `X` (xanh), `V` (vàng), `D` (đỏ). In ra hành động tương ứng: `Di tiep`, `Giam toc do`, `Dung lai`. Nếu mã không hợp lệ, in `Ma den khong hop le`.
* **Input:** Một chuỗi là mã màu đèn.
* **Output:** Một dòng là hành động tương ứng.
* **Ví dụ:** `X` $\rightarrow$ `Di tiep` | `D` $\rightarrow$ `Dung lai`
* **Thuật toán & Cấu trúc vận hành:**
  1. Đọc chuỗi mã màu `ma` (giữ nguyên dạng chuỗi, không ép kiểu).
  2. So sánh bằng chính xác (`==`) lần lượt với `"X"`, `"V"`, `"D"` (phân biệt chữ hoa/thường).
  3. Mọi trường hợp không khớp sẽ rơi vào nhánh `else` cuối cùng để in thông báo lỗi.

```python
ma = input()                     # Nhập mã màu đèn (dạng chuỗi)
if ma == "X":                    # Kiểm tra nếu mã là "X" (phân biệt hoa/thường)
    print("Di tiep")             # In ra hành động tương ứng
elif ma == "V":                  # Ngược lại, kiểm tra nếu mã là "V"
    print("Giam toc do")         # In ra hành động tương ứng
elif ma == "D":                  # Ngược lại, kiểm tra nếu mã là "D"
    print("Dung lai")            # In ra hành động tương ứng
else:                            # Mọi trường hợp khác (sai mã, viết thường, thừa ký tự...)
    print("Ma den khong hop le") # In thông báo không hợp lệ
```

### Bài 3: Thử thách 10000 bước (`dk03`)

* **Đề bài:** Một ứng dụng sức khỏe ghi lại số bước chân mỗi ngày. Nhập số ngày `n`, sau đó nhập số bước của từng ngày (mỗi giá trị một dòng). In ra tổng số bước và số ngày đạt mục tiêu (từ 10000 bước trở lên), cách nhau một dấu cách.
* **Input:** Dòng 1: n. n dòng tiếp theo: số bước mỗi ngày.
* **Output:** Hai số nguyên: tổng số bước và số ngày đạt mục tiêu.
* **Ví dụ:** Input `3`, `8000`, `12000`, `10000` $\rightarrow$ Output `30000 2`
* **Thuật toán & Cấu trúc vận hành:**
  1. Khởi tạo hai biến tích lũy `tong = 0` (tổng bước) và `dem = 0` (số ngày đạt mục tiêu).
  2. Dùng vòng lặp `for` chạy đúng `n` lần vì đã biết trước số lượng ngày.
  3. Trong mỗi lượt lặp: đọc số bước `buoc`, cộng dồn vào `tong`, và kiểm tra điều kiện `buoc >= 10000` để tăng `dem`.
  4. Sau khi kết thúc vòng lặp, in `tong` và `dem`.

```python
n = int(input())          # Nhập số ngày n
tong = 0                  # Khởi tạo biến lưu tổng số bước bằng 0
dem = 0                   # Khởi tạo biến đếm số ngày đạt mục tiêu bằng 0
for i in range(n):        # Lặp n lần (từ 0 đến n-1) để nhập dữ liệu từng ngày
    buoc = int(input())   # Nhập số bước của ngày hiện tại
    tong += buoc          # Cộng dồn số bước vào biến tong (tương đương tong = tong + buoc)
    if buoc >= 10000:     # Nếu số bước đạt từ 10000 trở lên
        dem += 1          # Tăng biến đếm thêm 1
print(tong, dem)          # In ra tổng số bước và số ngày đạt mục tiêu, cách nhau 1 dấu cách
```

### Bài 4: Tam giác số (`dk04`)

* **Đề bài:** Để luyện vòng lặp lồng nhau, hãy in ra tam giác số gồm `n` dòng: dòng thứ `i` gồm các số từ 1 đến `i`, cách nhau một dấu cách.
* **Input:** Một số nguyên dương n.
* **Output:** n dòng tạo thành tam giác số.
* **Ví dụ:** Input `3` $\rightarrow$ Output: `1` / `1 2` / `1 2 3`
* **Thuật toán & Cấu trúc vận hành:**
  1. Sử dụng kỹ thuật **vòng lặp lồng nhau** (Nested Loop): vòng ngoài quản lý số dòng `i` (từ $1$ đến $n$), vòng trong quản lý các số `j` trên dòng đó (từ $1$ đến $i$).
  2. Tại mỗi dòng `i`, tạo chuỗi rỗng `dong` rồi nối dần `str(j) + " "`.
  3. Dùng `.strip()` để cắt bỏ dấu cách thừa ở cuối dòng trước khi in.

```python
n = int(input())                   # Nhập số dòng n
for i in range(1, n + 1):          # Vòng lặp ngoài chạy i từ 1 đến n (tương ứng từng dòng)
    dong = ""                      # Khởi tạo chuỗi rỗng để ghép các số của dòng thứ i
    for j in range(1, i + 1):      # Vòng lặp trong chạy j từ 1 đến i
        dong = dong + str(j) + " " # Chuyển j thành chuỗi, nối thêm dấu cách vào cuối
    print(dong.strip())            # Xóa dấu cách thừa ở cuối dòng bằng .strip() rồi in ra
```

### Bài 5: Đếm ngược phóng tàu (`dk05`)

* **Đề bài:** Trung tâm vũ trụ đếm ngược trước khi phóng tàu. Nhập số nguyên dương `n`, in ra các số từ `n` giảm dần về 1 trên cùng một dòng (cách nhau một dấu cách), sau đó in dòng `Phong!`.
* **Input:** Một số nguyên dương n.
* **Output:** Dòng 1: các số đếm ngược. Dòng 2: Phong!
* **Ví dụ:** Input `5` $\rightarrow$ Output: `5 4 3 2 1` / `Phong!`
* **Thuật toán & Cấu trúc vận hành:**
  1. Dùng vòng lặp `while` với điều kiện duy trì `n > 0`.
  2. Mỗi bước lặp ghép giá trị `n` hiện tại vào chuỗi `kq`, sau đó giảm `n` đi 1 (`n -= 1`) để tiến tới điều kiện dừng.
  3. Sau khi vòng lặp kết thúc (`n == 0`), in chuỗi đã cắt khoảng trắng thừa và in thêm dòng `"Phong!"`.

```python
n = int(input())                 # Nhập số nguyên dương n
kq = ""                          # Khởi tạo chuỗi rỗng để lưu dãy số đếm ngược
while n > 0:                     # Lặp khi n vẫn còn lớn hơn 0
    kq = kq + str(n) + " "       # Nối giá trị n hiện tại và dấu cách vào chuỗi kết quả
    n -= 1                       # Giảm n đi 1 sau mỗi lần lặp (tránh lặp vô hạn)
print(kq.strip())                # Xóa dấu cách thừa ở cuối và in dòng đếm ngược
print("Phong!")                  # In dòng chữ "Phong!" ở dòng thứ 2
```

### Bài 6: Số chữ số của mã khách hàng (`dk06`)

* **Đề bài:** Mã khách hàng là một số nguyên không âm. Hãy đếm xem mã có bao nhiêu chữ số bằng cách chia liên tiếp cho 10 (không chuyển sang chuỗi). Lưu ý: số 0 có 1 chữ số.
* **Input:** Một số nguyên không âm.
* **Output:** Một số nguyên là số chữ số.
* **Ví dụ:** `2026` $\rightarrow$ `4` | `0` $\rightarrow$ `1`
* **Thuật toán & Cấu trúc vận hành:**
  1. Xét trường hợp biên (Edge Case): nếu $n = 0$, in trực tiếp `1` vì vòng lặp `while n > 0` sẽ không thực thi lần nào.
  2. Với $n > 0$: dùng phép chia lấy nguyên cho 10 (`n = n // 10`) để cắt bỏ lần lượt từng chữ số hàng đơn vị.
  3. Mỗi lần cắt thành công thì tăng biến đếm `dem` lên 1 cho đến khi $n = 0$.

```python
n = int(input())          # Nhập mã khách hàng (số nguyên không âm)
if n == 0:                # Xử lý riêng trường hợp n = 0 (vì vòng lặp while n > 0 sẽ không chạy)
    print(1)              # Số 0 có 1 chữ số
else:                     # Trường hợp n > 0
    dem = 0               # Khởi tạo biến đếm số chữ số bằng 0
    while n > 0:          # Lặp khi n còn lớn hơn 0
        n = n // 10       # Chia lấy phần nguyên cho 10 để bỏ đi chữ số cuối cùng
        dem += 1          # Tăng biến đếm lên 1
    print(dem)            # In ra tổng số chữ số đếm được
```

### Bài 7: Cước taxi (`dk07`)

* **Đề bài:** Hãng taxi tính cước: km đầu tiên **15000** đồng, mỗi km tiếp theo **12000** đồng. Chuyến đi từ **20 km trở lên** được giảm 10% tổng cước (tính bằng `tien * 90 // 100`). Nhập số km (số nguyên dương), in ra số tiền phải trả.
* **Input:** Một số nguyên dương là số km.
* **Output:** Một số nguyên là số tiền phải trả.
* **Ví dụ:** `5` $\rightarrow$ `63000` | `20` $\rightarrow$ `218700`
* **Thuật toán & Cấu trúc vận hành:**
  1. Tính cước cơ bản theo công thức tuyến tính: $\text{tien} = 15000 + (\text{km} - 1) \times 12000$ (đúng với cả $\text{km} = 1$).
  2. Kiểm tra điều kiện khuyến mãi bằng `if km >= 20`: nếu đúng, cập nhật lại `tien = tien * 90 // 100` (dùng chia nguyên `//` để tránh sai số số thực `float`).
  3. In kết quả cuối cùng.

```python
km = int(input())                 # Nhập số km đã đi
tien = 15000 + (km - 1) * 12000   # Km đầu 15000, (km - 1) km còn lại mỗi km 12000
if km >= 20:                      # Nếu đi từ 20 km trở lên
    tien = tien * 90 // 100       # Giảm 10% (còn 90%), dùng // để giữ kiểu số nguyên
print(tien)                       # In ra số tiền phải trả
```

### Bài 8: Đăng nhập tối đa 3 lần (`dk08`)

* **Đề bài:** Hệ thống chỉ cho phép nhập mật khẩu tối đa 3 lần, mật khẩu đúng là `python2026`. Chương trình đọc lần lượt từng mật khẩu: nếu đúng ở lần thứ k thì in `Dang nhap thanh cong lan k` và dừng ngay (không đọc thêm). Nếu sai cả 3 lần thì in `Tai khoan bi khoa`.
* **Input:** Tối đa 3 dòng, mỗi dòng là một mật khẩu đã nhập.
* **Output:** Một dòng thông báo kết quả.
* **Ví dụ:** `python2026` $\rightarrow$ `Dang nhap thanh cong lan 1`
* **Thuật toán & Cấu trúc vận hành:**
  1. Dùng cấu trúc đặc trưng của Python là **`for ... else`** kết hợp với `break`.
  2. Vòng lặp chạy tối đa 3 lần (`lan` từ 1 đến 3). Nếu mật khẩu khớp, in thông báo thành công và gọi `break` để thoát sớm (khi gặp `break`, khối `else` sẽ bị bỏ qua).
  3. Nếu vòng lặp chạy hết cả 3 lần mà không hề gặp `break` (tức sai cả 3 lần), khối `else` sẽ tự động kích hoạt để in thông báo khóa tài khoản.

```python
for lan in range(1, 4):                       # Lặp 3 lần với biến lan nhận giá trị 1, 2, 3
    mk = input()                              # Nhập mật khẩu ở lần thử hiện tại
    if mk == "python2026":                    # Nếu nhập đúng mật khẩu
        print("Dang nhap thanh cong lan", lan)# In thông báo thành công kèm số lần
        break                                 # Thoát khỏi vòng lặp ngay lập tức (không đọc thêm)
else:                                         # Khối else của for chỉ chạy khi vòng lặp kết thúc mà KHÔNG gặp break
    print("Tai khoan bi khoa")                # Tức là sai cả 3 lần -> in thông báo khóa tài khoản
```

### Bài 9: Các năm nhuận (`dk09`)

* **Đề bài:** Một năm là năm nhuận nếu chia hết cho 400, hoặc chia hết cho 4 nhưng không chia hết cho 100. Nhập hai năm `a` và `b` ($a \le b$), in ra các năm nhuận từ a đến b trên một dòng (cách nhau một dấu cách). Nếu không có, in `Khong co nam nhuan`.
* **Input:** Dòng 1: a. Dòng 2: b.
* **Output:** Một dòng là các năm nhuận hoặc thông báo.
* **Ví dụ:** `2020`, `2030` $\rightarrow$ `2020 2024 2028` | `2021`, `2023` $\rightarrow$ `Khong co nam nhuan`
* **Thuật toán & Cấu trúc vận hành:**
  1. Duyệt toàn bộ các năm trong đoạn $[a, b]$ bằng `range(a, b + 1)`.
  2. Kiểm tra biểu thức logic ghép: `(nam % 400 == 0) or (nam % 4 == 0 and nam % 100 != 0)`.
  3. Nếu thỏa mãn thì nối vào chuỗi `kq`. Sau vòng lặp, kiểm tra `kq == ""` để biết có tìm thấy năm nhuận nào hay không.

```python
a = int(input())                                             # Nhập năm bắt đầu a
b = int(input())                                             # Nhập năm kết thúc b
kq = ""                                                      # Khởi tạo chuỗi rỗng lưu các năm nhuận
for nam in range(a, b + 1):                                  # Duyệt từng năm từ a đến b (bao gồm cả b)
    if nam % 400 == 0 or (nam % 4 == 0 and nam % 100 != 0):  # Kiểm tra điều kiện năm nhuận
        kq = kq + str(nam) + " "                             # Nếu đúng thì nối vào chuỗi kết quả
if kq == "":                                                 # Nếu chuỗi vẫn rỗng (không có năm nhuận nào)
    print("Khong co nam nhuan")                              # In thông báo không có
else:                                                        # Ngược lại
    print(kq.strip())                                        # Xóa dấu cách thừa ở cuối và in ra
```

### Bài 10: Heo đất nhân đôi (`dk10`)

* **Đề bài:** Bạn Minh nuôi heo đất: ngày đầu bỏ vào 1000 đồng, mỗi ngày sau bỏ vào gấp đôi ngày trước. Nhập số tiền mục tiêu `M`. In ra số ngày ít nhất để tổng tiền trong heo đất đạt ít nhất M và tổng tiền khi đó (cách nhau một dấu cách).
* **Input:** Một số nguyên dương M.
* **Output:** Hai số nguyên: số ngày và tổng tiền.
* **Ví dụ:** `10000` $\rightarrow$ `4 15000` | `1000` $\rightarrow$ `1 1000`
* **Thuật toán & Cấu trúc vận hành:**
  1. Vì chưa biết trước cần bao nhiêu ngày để đạt mục tiêu `M`, ta dùng vòng lặp `while tong < M`.
  2. Khởi tạo trạng thái ban đầu: `ngay = 0`, `tong = 0`, `tien_ngay = 1000`.
  3. Mỗi vòng lặp mô phỏng 1 ngày: cộng `tien_ngay` vào `tong`, tăng `ngay` lên 1, rồi nhân đôi `tien_ngay` cho ngày kế tiếp. Vòng lặp tự dừng ngay khi `tong >= M`.

```python
M = int(input())          # Nhập số tiền mục tiêu M
ngay = 0                  # Khởi tạo số ngày đã bỏ heo bằng 0
tong = 0                  # Khởi tạo tổng tiền trong heo bằng 0
tien_ngay = 1000          # Số tiền bỏ vào ngày đầu tiên là 1000
while tong < M:           # Lặp khi tổng tiền vẫn chưa đạt mục tiêu M
    tong += tien_ngay     # Cộng tiền ngày hôm nay vào tổng
    ngay += 1             # Tăng số ngày lên 1
    tien_ngay *= 2        # Nhân đôi số tiền chuẩn bị cho ngày hôm sau
print(ngay, tong)         # In ra số ngày ít nhất và tổng tiền đạt được
```

### Bài 11: Đếm số chẵn và số lẻ (`dk11`)

* **Đề bài:** Nhập số nguyên `n`, sau đó nhập n số nguyên (mỗi số một dòng). In ra số lượng số chẵn và số lượng số lẻ, cách nhau một dấu cách.
* **Input:** Dòng 1: n. n dòng tiếp theo: các số nguyên.
* **Output:** Hai số nguyên: số lượng số chẵn và số lượng số lẻ.
* **Ví dụ:** `4`, `1`, `2`, `3`, `4` $\rightarrow$ `2 2`
* **Thuật toán & Cấu trúc vận hành:**
  1. Khởi tạo hai bộ đếm `chan = 0` và `le = 0`.
  2. Lặp `n` lần để đọc từng số nguyên `x`.
  3. Dùng phép chia lấy dư `% 2`: nếu `x % 2 == 0` là số chẵn (kể cả số 0 và số âm chẵn), ngược lại là số lẻ. Cập nhật bộ đếm tương ứng.

```python
n = int(input())          # Nhập số lượng phần tử n
chan = 0                  # Biến đếm số chẵn
le = 0                    # Biến đếm số lẻ
for i in range(n):        # Lặp n lần
    x = int(input())      # Nhập từng số nguyên x
    if x % 2 == 0:        # Nếu x chia hết cho 2 (số dư bằng 0)
        chan += 1         # Tăng biến đếm số chẵn
    else:                 # Ngược lại (không chia hết cho 2)
        le += 1           # Tăng biến đếm số lẻ
print(chan, le)           # In số lượng số chẵn và số lẻ
```

### Bài 12: Đánh giá đơn hàng (`dk12`)

* **Đề bài:** Sau khi nhận hàng, khách chấm từ 1 đến 5 sao. Nhập số sao và in nhận xét tương ứng: 1 là `Rat te`, 2 là `Chua hai long`, 3 là `Binh thuong`, 4 là `Hai long`, 5 là `Tuyet voi`. Số sao khác 1–5 thì in `Khong hop le`.
* **Input:** Một số nguyên là số sao.
* **Output:** Một dòng là nhận xét.
* **Ví dụ:** `5` $\rightarrow$ `Tuyet voi` | `1` $\rightarrow$ `Rat te`
* **Thuật toán & Cấu trúc vận hành:**
  1. Đọc số nguyên `sao`.
  2. Ánh xạ trực tiếp từng giá trị từ 1 đến 5 sang chuỗi nhận xét tương ứng bằng chuỗi `if - elif - else`.
  3. Nhánh `else` bắt toàn bộ các giá trị nằm ngoài miền $[1, 5]$.

```python
sao = int(input())          # Nhập số sao đánh giá
if sao == 1:                # Nếu là 1 sao
    print("Rat te")
elif sao == 2:              # Nếu là 2 sao
    print("Chua hai long")
elif sao == 3:              # Nếu là 3 sao
    print("Binh thuong")
elif sao == 4:              # Nếu là 4 sao
    print("Hai long")
elif sao == 5:              # Nếu là 5 sao
    print("Tuyet voi")
else:                       # Mọi giá trị khác ngoài 1..5
    print("Khong hop le")
```

### Bài 13: Bảng nhân (`dk13`)

* **Đề bài:** Nhập số nguyên `n`, in bảng nhân của n với các số từ 1 đến 9, mỗi phép nhân trên một dòng theo dạng `n x i = ket_qua`.
* **Input:** Một số nguyên n.
* **Output:** 9 dòng theo dạng `n x i = ket_qua`.
* **Ví dụ:** Input `7` $\rightarrow$ Output: `7 x 1 = 7` ... `7 x 9 = 63`
* **Thuật toán & Cấu trúc vận hành:**
  1. Đọc số nguyên `n`.
  2. Cho vòng lặp `for` chạy biến `i` từ $1$ đến $9$ (`range(1, 10)`).
  3. Ở mỗi bước, tận dụng tính năng mặc định của hàm `print()` (tự chèn 1 dấu cách giữa các tham số) để in đúng định dạng `n x i = n * i`.

```python
n = int(input())                    # Nhập số nguyên n
for i in range(1, 10):              # Lặp i từ 1 đến 9 (range dừng trước 10)
    print(n, "x", i, "=", n * i)    # In từng dòng phép nhân, print tự thêm dấu cách giữa các đối số
```

### Bài 14: Số lớn nhất không dùng max (`dk14`)

* **Đề bài:** Nhập số nguyên `n` ($n \ge 1$), sau đó nhập n số nguyên (mỗi số một dòng). Không dùng hàm `max()` và không dùng List, hãy tìm và in số lớn nhất.
* **Input:** Dòng 1: n. n dòng tiếp theo: các số nguyên.
* **Output:** Một số nguyên là số lớn nhất.
* **Ví dụ:** `4`, `3`, `9`, `2`, `7` $\rightarrow$ `9`
* **Thuật toán & Cấu trúc vận hành:**
  1. Áp dụng thuật toán **lính canh (Sentinel / Running Maximum)**: đọc phần tử đầu tiên và gán làm `lon_nhat` (không gán bằng `0` vì nếu dãy toàn số âm kết quả sẽ sai).
  2. Lặp `n - 1` lần cho các phần tử còn lại; mỗi khi gặp `x > lon_nhat` thì cập nhật lại `lon_nhat = x`.
  3. Sau vòng lặp, `lon_nhat` chắc chắn giữ giá trị lớn nhất của cả dãy với bộ nhớ $O(1)$.

```python
n = int(input())              # Nhập số lượng số n (n >= 1)
lon_nhat = int(input())       # Nhập số đầu tiên và giả sử nó là số lớn nhất (tránh sai khi toàn số âm)
for i in range(n - 1):        # Lặp n - 1 lần cho các số còn lại
    x = int(input())          # Nhập số tiếp theo
    if x > lon_nhat:          # Nếu số vừa nhập lớn hơn kỷ lục hiện tại
        lon_nhat = x          # Cập nhật lại số lớn nhất
print(lon_nhat)               # In ra số lớn nhất tìm được
```

### Bài 15: Hai tuyến xe buýt (`dk15`)

* **Đề bài:** Tuyến xe A cứ `a` phút xuất bến một chuyến, tuyến xe B cứ `b` phút xuất bến một chuyến. Lúc 0 phút hai xe cùng xuất bến. Dùng vòng lặp while để tìm số phút ít nhất (lớn hơn 0) mà hai tuyến lại cùng xuất bến.
* **Input:** Dòng 1: a. Dòng 2: b (số nguyên dương).
* **Output:** Một số nguyên là số phút.
* **Ví dụ:** `10`, `15` $\rightarrow$ `30` | `4`, `6` $\rightarrow$ `12`
* **Thuật toán & Cấu trúc vận hành:**
  1. Bản chất bài toán là tìm **Bội chung nhỏ nhất (BCNN)** của `a` và `b`.
  2. Thay vì tăng `t` từng 1 đơn vị, ta khởi tạo `t = a` và mỗi lần cộng thêm `a` (`t += a`). Cách này đảm bảo `t` luôn chia hết cho `a`, giúp giảm số lần lặp.
  3. Vòng lặp `while t % b != 0` dừng lại ngay ở bội đầu tiên của `a` mà cũng chia hết cho `b`.

```python
a = int(input())          # Nhập chu kỳ tuyến A (phút)
b = int(input())          # Nhập chu kỳ tuyến B (phút)
t = a                     # Bắt đầu thử thời điểm t từ bội đầu tiên của a (chính là a)
while t % b != 0:         # Khi t chưa chia hết cho b
    t += a                # Tăng t thêm a để luôn đảm bảo t chia hết cho a
print(t)                  # Khi thoát vòng lặp, t chia hết cho cả a và b (BCNN) -> in ra
```

---

## Phần 2: List (15 bài)

### Bài 16: Giỏ trái cây (`list01`)

* **Đề bài:** Nhập số nguyên `n`, sau đó nhập tên `n` loại trái cây (mỗi tên một dòng) và lưu vào một List. In ra List, số phần tử, phần tử đầu tiên và phần tử cuối cùng (mỗi giá trị trên một dòng).
* **Input:** Dòng 1: n ($n \ge 1$). n dòng tiếp theo: tên trái cây.
* **Output:** 4 dòng: List, số phần tử, phần tử đầu, phần tử cuối.
* **Ví dụ:** `3`, `tao`, `cam`, `xoai` $\rightarrow$ `['tao', 'cam', 'xoai']`, `3`, `tao`, `xoai`
* **Thuật toán & Cấu trúc vận hành:**
  1. Khởi tạo danh sách rỗng `gio = []`.
  2. Dùng vòng lặp `for` chạy `n` lần, mỗi lần đọc 1 dòng và nối vào cuối danh sách bằng `.append()`.
  3. Truy xuất các thuộc tính cơ bản của List: độ dài bằng `len()`, phần tử đầu bằng chỉ mục `0`, và phần tử cuối bằng chỉ mục âm `-1`.

```python
n = int(input())            # Nhập số lượng trái cây n
gio = []                    # Khởi tạo một List rỗng
for i in range(n):          # Lặp n lần
    gio.append(input())     # Nhập tên trái cây và thêm vào cuối List bằng .append()
print(gio)                  # Dòng 1: In toàn bộ List
print(len(gio))             # Dòng 2: In số phần tử của List bằng hàm len()
print(gio[0])               # Dòng 3: In phần tử đầu tiên (chỉ mục 0)
print(gio[-1])              # Dòng 4: In phần tử cuối cùng (chỉ mục -1)
```

### Bài 17: Những ngày nắng nóng (`list02`)

* **Đề bài:** Nhập nhiệt độ các ngày trên một dòng (số nguyên, cách nhau một dấu cách). Tạo List mới chứa các nhiệt độ từ 35 độ trở lên (giữ nguyên thứ tự) và in ra List đó, sau đó in số ngày nắng nóng.
* **Input:** Một dòng gồm các số nguyên.
* **Output:** Dòng 1: List nhiệt độ $\ge 35$. Dòng 2: số ngày.
* **Ví dụ:** `33 36 38 34 35` $\rightarrow$ `[36, 38, 35]` và `3`
* **Thuật toán & Cấu trúc vận hành:**
  1. Áp dụng mẫu **lọc danh sách (Filtering)**: tách chuỗi đầu vào bằng `.split()` để có List các chuỗi số.
  2. Duyệt tuần tự từng phần tử, ép kiểu sang `int`, nếu thỏa điều kiện `t >= 35` thì đưa vào List kết quả `nong`.
  3. Thứ tự gốc được bảo toàn tự nhiên theo chiều duyệt vòng lặp.

```python
ds = input().split()        # Nhập 1 dòng và tách thành List các chuỗi theo khoảng trắng
nong = []                   # Khởi tạo List rỗng để chứa nhiệt độ >= 35
for x in ds:                # Duyệt từng phần tử chuỗi x trong ds
    t = int(x)              # Chuyển chuỗi x thành số nguyên t
    if t >= 35:             # Nếu nhiệt độ từ 35 trở lên
        nong.append(t)      # Thêm vào List nong
print(nong)                 # Dòng 1: In List các ngày nắng nóng
print(len(nong))            # Dòng 2: In số lượng ngày nắng nóng
```

### Bài 18: Đảo ngược hàng chờ (`list03`)

* **Đề bài:** Nhân viên quầy thu ngân muốn phục vụ khách theo thứ tự ngược lại. Nhập một dòng gồm tên các khách (cách nhau một dấu cách), lưu vào List, dùng phương thức đảo ngược List rồi in các tên trên một dòng, cách nhau một dấu cách.
* **Input:** Một dòng gồm các tên.
* **Output:** Một dòng gồm các tên theo thứ tự ngược lại.
* **Ví dụ:** `An Binh Chi` $\rightarrow$ `Chi Binh An`
* **Thuật toán & Cấu trúc vận hành:**
  1. Tách chuỗi đầu vào thành List bằng `.split()`.
  2. Gọi `.reverse()` để đảo ngược các phần tử **tại chỗ (in-place)** mà không cần tạo List mới.
  3. Dùng `" ".join(ds)` để ghép toàn bộ phần tử trong List thành một chuỗi duy nhất ngăn cách bởi dấu cách.

```python
ds = input().split()        # Nhập dòng tên các khách và tách thành List
ds.reverse()                # Đảo ngược thứ tự các phần tử trực tiếp trên List ds
print(" ".join(ds))         # Nối các phần tử trong ds thành 1 chuỗi, ngăn cách bởi dấu cách rồi in ra
```

### Bài 19: Khách VIP được ưu tiên (`list04`)

* **Đề bài:** Dòng thứ nhất là danh sách khách đang xếp hàng (tên cách nhau một dấu cách), dòng thứ hai là tên một khách VIP. Hãy chèn khách VIP lên đầu hàng, sau đó in List và tổng số khách.
* **Input:** Dòng 1: danh sách khách. Dòng 2: tên khách VIP.
* **Output:** Dòng 1: List sau khi chèn. Dòng 2: số khách.
* **Ví dụ:** `An Binh`, `Vy` $\rightarrow$ `['Vy', 'An', 'Binh']` và `3`
* **Thuật toán & Cấu trúc vận hành:**
  1. Đọc danh sách khách hiện tại thành List `hang` và đọc chuỗi `vip`.
  2. Dùng phương thức `.insert(0, vip)` để chèn vào chỉ mục `0`; các phần tử cũ sẽ tự động dịch sang phải 1 vị trí.
  3. In List đã cập nhật và độ dài mới.

```python
hang = input().split()      # Nhập danh sách khách đang xếp hàng thành List
vip = input()               # Nhập tên khách VIP
hang.insert(0, vip)         # Chèn khách VIP vào vị trí đầu tiên (chỉ mục 0)
print(hang)                 # Dòng 1: In List sau khi chèn
print(len(hang))            # Dòng 2: In tổng số khách
```

### Bài 20: Biểu quyết của lớp (`list05`)

* **Đề bài:** Lớp biểu quyết một đề xuất, mỗi phiếu là `co` hoặc `khong`. Nhập một dòng gồm các phiếu, đếm số phiếu mỗi loại (dùng phương thức đếm của List). In số phiếu co, số phiếu khong (cách nhau một dấu cách), và dòng thứ hai in `Thong qua` nếu số phiếu co nhiều hơn số phiếu khong, ngược lại in `Khong thong qua`.
* **Input:** Một dòng gồm các phiếu.
* **Output:** Dòng 1: hai số nguyên. Dòng 2: kết quả.
* **Ví dụ:** `co khong co co` $\rightarrow$ `3 1` và `Thong qua`
* **Thuật toán & Cấu trúc vận hành:**
  1. Tách dòng phiếu thành List `phieu`.
  2. Gọi phương thức `.count()` hai lần để thống kê số lượng `"co"` và `"khong"`.
  3. So sánh `co > khong` để rẽ nhánh in kết quả biểu quyết (trường hợp hòa `co == khong` rơi vào nhánh `else`).

```python
phieu = input().split()         # Nhập các phiếu và tách thành List
co = phieu.count("co")          # Đếm số lần xuất hiện của "co" trong List
khong = phieu.count("khong")    # Đếm số lần xuất hiện của "khong" trong List
print(co, khong)                # Dòng 1: In số phiếu co và khong
if co > khong:                  # Nếu số phiếu co nhiều hơn số phiếu khong
    print("Thong qua")          # In Thong qua
else:                           # Ngược lại (ít hơn hoặc bằng)
    print("Khong thong qua")    # In Khong thong qua
```

### Bài 21: Huy chương vàng và bạc (`list06`)

* **Đề bài:** Nhập điểm của các vận động viên trên một dòng (số nguyên, các điểm khác nhau, ít nhất 2 vận động viên). Sắp xếp List điểm giảm dần, in ra điểm huy chương vàng (cao nhất) và huy chương bạc (cao thứ hai), cách nhau một dấu cách.
* **Input:** Một dòng gồm các số nguyên khác nhau.
* **Output:** Hai số nguyên: điểm vàng và điểm bạc.
* **Ví dụ:** `85 92 78 88` $\rightarrow$ `92 88`
* **Thuật toán & Cấu trúc vận hành:**
  1. Chuyển toàn bộ các chuỗi số đầu vào sang `int` và lưu vào List `diem` (bắt buộc ép kiểu số để sắp xếp theo giá trị toán học, tránh sắp xếp theo thứ tự từ điển).
  2. Gọi `diem.sort(reverse=True)` để sắp xếp giảm dần tại chỗ.
  3. Lấy trực tiếp hai phần tử đầu tiên ở chỉ mục `0` và `1`.

```python
diem = []                       # Khởi tạo List rỗng lưu điểm
for x in input().split():       # Tách dòng nhập vào và duyệt từng phần tử
    diem.append(int(x))         # Chuyển sang số nguyên và thêm vào List diem
diem.sort(reverse=True)         # Sắp xếp List diem theo thứ tự giảm dần
print(diem[0], diem[1])         # In điểm cao nhất (chỉ mục 0) và cao thứ hai (chỉ mục 1)
```

### Bài 22: Gỡ sản phẩm hết hàng (`list07`)

* **Đề bài:** Dòng thứ nhất là danh sách mã sản phẩm đang bày bán, dòng thứ hai là mã sản phẩm vừa hết hàng. Nếu mã có trong List thì xóa mã đó (lần xuất hiện đầu tiên) và in List còn lại; nếu không có thì in `Khong tim thay`.
* **Input:** Dòng 1: danh sách mã. Dòng 2: mã cần gỡ.
* **Output:** List sau khi xóa hoặc `Khong tim thay`.
* **Ví dụ:** `SP1 SP2 SP3`, `SP2` $\rightarrow$ `['SP1', 'SP3']`
* **Thuật toán & Cấu trúc vận hành:**
  1. Đọc danh sách `ds` và mã cần xóa `ma`.
  2. **Kiểm tra tồn tại trước khi xóa** bằng toán tử `in` để tránh lỗi `ValueError` khi gọi `.remove()` trên phần tử không tồn tại.
  3. Nếu có, gọi `ds.remove(ma)` (mặc định chỉ xóa lần xuất hiện đầu tiên) và in `ds`.

```python
ds = input().split()            # Nhập danh sách mã sản phẩm thành List
ma = input()                    # Nhập mã sản phẩm cần gỡ
if ma in ds:                    # Kiểm tra mã có tồn tại trong List không (tránh lỗi ValueError)
    ds.remove(ma)               # Xóa lần xuất hiện đầu tiên của mã khỏi List
    print(ds)                   # In List còn lại
else:                           # Nếu mã không có trong List
    print("Khong tim thay")     # In thông báo không tìm thấy
```

### Bài 23: Giá sau khuyến mãi (`list08`)

* **Đề bài:** Siêu thị giảm 10% tất cả mặt hàng. Nhập giá các mặt hàng trên một dòng (số nguyên), tạo List giá mới với mỗi giá được tính bằng `gia * 90 // 100`. In List giá mới và tổng tiền nếu mua mỗi mặt hàng một cái.
* **Input:** Một dòng gồm các số nguyên.
* **Output:** Dòng 1: List giá mới. Dòng 2: tổng tiền.
* **Ví dụ:** `10000 25000 9999` $\rightarrow$ `[9000, 22500, 8999]` và `40499`
* **Thuật toán & Cấu trúc vận hành:**
  1. Áp dụng mẫu **biến đổi danh sách (Mapping)**: duyệt từng phần tử trong dòng nhập, chuyển sang `int`, áp dụng công thức giảm giá `int(x) * 90 // 100` rồi đưa vào List mới `gia_moi`.
  2. Dùng hàm dựng sẵn `sum(gia_moi)` để tính tổng toàn bộ phần tử trong một dòng lệnh.

```python
gia_moi = []                                # Khởi tạo List rỗng lưu giá mới
for x in input().split():                   # Duyệt từng giá gốc (dạng chuỗi)
    gia_moi.append(int(x) * 90 // 100)      # Đổi sang int, tính giá giảm 10% rồi thêm vào List
print(gia_moi)                              # Dòng 1: In List giá mới
print(sum(gia_moi))                         # Dòng 2: Dùng hàm sum() tính tổng tiền và in ra
```

### Bài 24: Ghép hai nhóm học tập (`list09`)

* **Đề bài:** Hai nhóm học tập được ghép thành một lớp. Dòng thứ nhất là tên thành viên nhóm 1, dòng thứ hai là tên thành viên nhóm 2. Nối nhóm 2 vào cuối nhóm 1, sắp xếp theo thứ tự bảng chữ cái, in List và tổng số thành viên.
* **Input:** Dòng 1: nhóm 1. Dòng 2: nhóm 2.
* **Output:** Dòng 1: List đã sắp xếp. Dòng 2: số thành viên.
* **Ví dụ:** `Tuan An`, `Binh` $\rightarrow$ `['An', 'Binh', 'Tuan']` và `3`
* **Thuật toán & Cấu trúc vận hành:**
  1. Đọc 2 dòng thành 2 List riêng biệt `nhom1` và `nhom2`.
  2. Dùng `nhom1.extend(nhom2)` để trải phẳng và nối từng phần tử của `nhom2` vào cuối `nhom1` (khác với `.append()` sẽ tạo List lồng nhau).
  3. Gọi `.sort()` để sắp xếp theo bảng mã ASCII/bảng chữ cái, sau đó in List và độ dài.

```python
nhom1 = input().split()     # Nhập danh sách thành viên nhóm 1
nhom2 = input().split()     # Nhập danh sách thành viên nhóm 2
nhom1.extend(nhom2)         # Nối toàn bộ phần tử của nhom2 vào cuối nhom1
nhom1.sort()                # Sắp xếp danh sách tăng dần theo thứ tự bảng chữ cái
print(nhom1)                # Dòng 1: In List đã sắp xếp
print(len(nhom1))           # Dòng 2: In tổng số thành viên
```

### Bài 25: Tìm màu áo trong kho (`list10`)

* **Đề bài:** Dòng thứ nhất là danh sách màu áo trong kho (cách nhau một dấu cách), dòng thứ hai là màu khách cần tìm. In ra vị trí đầu tiên của màu đó (đánh số từ 1) và số áo có màu đó, cách nhau một dấu cách. Nếu không có, in `0 0`.
* **Input:** Dòng 1: danh sách màu. Dòng 2: màu cần tìm.
* **Output:** Hai số nguyên.
* **Ví dụ:** `do xanh vang xanh`, `xanh` $\rightarrow$ `2 2`
* **Thuật toán & Cấu trúc vận hành:**
  1. Kiểm tra `mau in ds` trước để bảo vệ hàm `.index()` khỏi lỗi `ValueError` khi không tìm thấy.
  2. Nếu tìm thấy: cộng thêm `1` vào `ds.index(mau)` để chuyển từ hệ chỉ mục bắt đầu từ 0 sang vị trí bắt đầu từ 1, đồng thời gọi `ds.count(mau)` để đếm số lượng.
  3. Nếu không tìm thấy, in `0 0`.

```python
ds = input().split()                        # Nhập danh sách màu áo thành List
mau = input()                               # Nhập màu cần tìm
if mau in ds:                               # Kiểm tra màu có trong kho không
    print(ds.index(mau) + 1, ds.count(mau)) # Vị trí đầu tiên (+1 vì đếm từ 1) và số lượng áo
else:                                       # Nếu không có
    print(0, 0)                             # In 0 0
```

### Bài 26: Biên độ giá cổ phiếu (`list11`)

* **Đề bài:** Nhập giá đóng cửa của một cổ phiếu trong các ngày trên một dòng (số nguyên, cách nhau một dấu cách) vào List. In giá cao nhất, giá thấp nhất và biên độ (cao nhất trừ thấp nhất), mỗi giá trị trên một dòng.
* **Input:** Một dòng gồm các số nguyên.
* **Output:** 3 dòng: giá cao nhất, giá thấp nhất, biên độ.
* **Ví dụ:** `25 27 24 30 28` $\rightarrow$ `30`, `24`, `6`
* **Thuật toán & Cấu trúc vận hành:**
  1. Đọc và chuyển đổi toàn bộ dữ liệu sang List số nguyên `gia`.
  2. Sử dụng hai hàm tổng hợp dựng sẵn `max(gia)` và `min(gia)` để tìm cực đại và cực tiểu.
  3. Tính biên độ bằng hiệu `max(gia) - min(gia)`.

```python
gia = []                        # Khởi tạo List rỗng lưu giá cổ phiếu
for x in input().split():       # Duyệt từng giá nhập vào
    gia.append(int(x))          # Chuyển sang số nguyên và thêm vào List
print(max(gia))                 # Dòng 1: In giá cao nhất bằng hàm max()
print(min(gia))                 # Dòng 2: In giá thấp nhất bằng hàm min()
print(max(gia) - min(gia))      # Dòng 3: In biên độ (cao nhất trừ thấp nhất)
```

### Bài 27: Ba khách đầu tiên (`list12`)

* **Đề bài:** Quán cà phê tặng quà cho 3 khách đến sớm nhất. Nhập danh sách khách theo thứ tự đến (cách nhau một dấu cách). Dùng cắt lát List để in List 3 khách đầu tiên (hoặc ít hơn nếu không đủ 3 khách) và số khách còn lại không nhận quà.
* **Input:** Một dòng gồm tên các khách.
* **Output:** Dòng 1: List khách nhận quà. Dòng 2: số khách còn lại.
* **Ví dụ:** `An Binh Chi Dung Em` $\rightarrow$ `['An', 'Binh', 'Chi']` và `2`
* **Thuật toán & Cấu trúc vận hành:**
  1. Tận dụng tính an toàn của kỹ thuật **cắt lát (Slicing)** trong Python: `ds[:3]` tự động lấy tối đa 3 phần tử đầu mà không báo lỗi `IndexError` kể cả khi List có ít hơn 3 phần tử.
  2. Phần còn lại `ds[3:]` sẽ trả về List rỗng `[]` nếu độ dài List $\le 3$, do đó `len(ds[3:])` luôn cho kết quả chính xác là `0`.

```python
ds = input().split()        # Nhập danh sách khách thành List
print(ds[:3])               # Cắt lát lấy tối đa 3 phần tử đầu (chỉ mục 0, 1, 2)
print(len(ds[3:]))          # Cắt lát lấy phần còn lại từ chỉ mục 3 đến hết và đếm số lượng
```

### Bài 28: Loại bỏ email trùng (`list13`)

* **Đề bài:** Danh sách email đăng ký nhận tin có một số email bị nhập trùng. Nhập danh sách email trên một dòng, tạo List mới chỉ giữ lần xuất hiện đầu tiên của mỗi email (giữ nguyên thứ tự). In List mới và số email trùng đã bị loại.
* **Input:** Một dòng gồm các email.
* **Output:** Dòng 1: List không trùng. Dòng 2: số email bị loại.
* **Ví dụ:** `a@x.vn b@x.vn a@x.vn` $\rightarrow$ `['a@x.vn', 'b@x.vn']` và `1`
* **Thuật toán & Cấu trúc vận hành:**
  1. Áp dụng thuật toán **khử trùng lặp giữ nguyên thứ tự (Order-preserving Deduplication)**: không dùng `set()` vì `set` làm xáo trộn thứ tự.
  2. Duyệt từng phần tử `e` trong `ds`; chỉ thêm vào `moi` khi `e not in moi`.
  3. Số phần tử bị loại chính là hiệu độ dài `len(ds) - len(moi)`.

```python
ds = input().split()            # Nhập danh sách email ban đầu
moi = []                        # Khởi tạo List mới không chứa email trùng
for e in ds:                    # Duyệt từng email e trong danh sách ban đầu
    if e not in moi:            # Nếu email e chưa có trong List moi
        moi.append(e)           # Thêm e vào List moi (giữ nguyên thứ tự lần đầu)
print(moi)                      # Dòng 1: In List không trùng
print(len(ds) - len(moi))       # Dòng 2: Số email bị loại = tổng ban đầu - tổng sau khi lọc
```

### Bài 29: Lợi nhuận trung bình (`list14`)

* **Đề bài:** Nhập lợi nhuận (triệu đồng) của các tháng trên một dòng, có tháng lãi (số dương) và tháng lỗ (số âm hoặc 0). Tạo List các tháng có lãi, in List đó và lợi nhuận trung bình của các tháng có lãi (lấy 2 chữ số thập phân). Nếu không có tháng nào lãi, in `[]` và `Khong co thang lai`.
* **Input:** Một dòng gồm các số nguyên.
* **Output:** Dòng 1: List các tháng có lãi. Dòng 2: trung bình hoặc thông báo.
* **Ví dụ:** `10 -5 20 0 15` $\rightarrow$ `[10, 20, 15]` và `15.00`
* **Thuật toán & Cấu trúc vận hành:**
  1. Lọc các số dương (`int(x) > 0`) vào List `lai`.
  2. Kiểm tra điều kiện rỗng `len(lai) == 0` trước khi thực hiện phép chia để tránh lỗi chia cho 0 (`ZeroDivisionError`).
  3. Nếu có ít nhất 1 tháng lãi, tính trung bình `sum(lai) / len(lai)` và định dạng 2 chữ số thập phân bằng f-string `:.2f`.

```python
lai = []                                # Khởi tạo List rỗng lưu các tháng có lãi
for x in input().split():               # Duyệt từng tháng
    if int(x) > 0:                      # Nếu lợi nhuận là số dương (có lãi)
        lai.append(int(x))              # Thêm vào List lai
print(lai)                              # Dòng 1: In List các tháng có lãi
if len(lai) == 0:                       # Nếu không có tháng nào lãi (tránh lỗi chia cho 0)
    print("Khong co thang lai")         # In thông báo
else:                                   # Ngược lại
    print(f"{sum(lai) / len(lai):.2f}") # Tính trung bình và định dạng 2 chữ số thập phân
```

### Bài 30: Chồng hồ sơ cần duyệt (`list15`)

* **Đề bài:** Hồ sơ được xếp chồng lên nhau: hồ sơ đặt vào sau cùng nằm trên cùng và được lấy ra duyệt trước. Dòng thứ nhất là danh sách mã hồ sơ theo thứ tự đặt vào, dòng thứ hai là số hồ sơ k cần duyệt (k không vượt quá số hồ sơ). Dùng phương thức lấy và xóa phần tử cuối để lấy k hồ sơ, in mã từng hồ sơ được duyệt (mỗi mã một dòng), sau đó in List hồ sơ còn lại.
* **Input:** Dòng 1: danh sách mã hồ sơ. Dòng 2: k.
* **Output:** k dòng: mã hồ sơ được duyệt. Dòng cuối: List còn lại.
* **Ví dụ:** `HS1 HS2 HS3 HS4`, `2` $\rightarrow$ `HS4`, `HS3`, `['HS1', 'HS2']`
* **Thuật toán & Cấu trúc vận hành:**
  1. Mô phỏng cấu trúc dữ liệu **Ngăn xếp (Stack - LIFO: Last In, First Out)** bằng List.
  2. Lặp `k` lần, mỗi lần gọi `ds.pop()` để vừa lấy ra giá trị ở đỉnh ngăn xếp (cuối List) vừa xóa nó khỏi List.
  3. Sau vòng lặp, in phần còn lại của ngăn xếp.

```python
ds = input().split()        # Nhập danh sách mã hồ sơ thành List
k = int(input())            # Nhập số hồ sơ k cần duyệt
for i in range(k):          # Lặp đúng k lần
    print(ds.pop())         # .pop() lấy ra và xóa phần tử cuối cùng (trên cùng của chồng) rồi in ra
print(ds)                   # Dòng cuối: In List hồ sơ còn lại
```

---

## Phần 3: Dictionary (15 bài)

### Bài 31: Hồ sơ sinh viên (`dict01`)

* **Đề bài:** Nhập mã sinh viên, họ tên và lớp (mỗi giá trị một dòng). Tạo một Dictionary với các khóa `'mssv'`, `'ho_ten'`, `'lop'` theo đúng thứ tự trên và in Dictionary đó, sau đó in số khóa của Dictionary.
* **Input:** 3 dòng: mã sinh viên, họ tên, lớp.
* **Output:** Dòng 1: Dictionary. Dòng 2: số khóa.
* **Ví dụ:** `SV001`, `Nguyen An`, `47K21` $\rightarrow$ `{'mssv': 'SV001', 'ho_ten': 'Nguyen An', 'lop': '47K21'}` và `3`
* **Thuật toán & Cấu trúc vận hành:**
  1. Đọc 3 trường thông tin tương ứng vào 3 biến chuỗi.
  2. Khởi tạo trực tiếp Dictionary literal `{key: value}` theo đúng thứ tự khóa (từ Python 3.7+, Dictionary bảo toàn thứ tự chèn).
  3. Dùng `len(sv)` để đếm số cặp khóa - giá trị.

```python
mssv = input()                                              # Nhập mã sinh viên
ho_ten = input()                                            # Nhập họ tên
lop = input()                                               # Nhập lớp
sv = {'mssv': mssv, 'ho_ten': ho_ten, 'lop': lop}           # Tạo Dictionary đúng thứ tự khóa yêu cầu
print(sv)                                                   # Dòng 1: In Dictionary
print(len(sv))                                              # Dòng 2: In số lượng khóa của Dictionary
```

### Bài 32: Tra giá món ăn (`dict02`)

* **Đề bài:** Quán ăn lưu thực đơn trong một Dictionary (key là tên món, value là giá). Nhập số món `n`, sau đó n lần nhập tên món và giá (mỗi giá trị một dòng). Dòng cuối là tên món khách hỏi: in giá của món đó, nếu không có in `Khong co mon nay`.
* **Input:** Dòng 1: n. Sau đó n lần: tên món; giá. Dòng cuối: món cần tra.
* **Output:** Giá món hoặc thông báo.
* **Ví dụ:** `2`, `pho`, `45000`, `bun`, `40000`, `bun` $\rightarrow$ `40000`
* **Thuật toán & Cấu trúc vận hành:**
  1. Xây dựng bảng băm (Dictionary) `menu` bằng vòng lặp `n` lần: mỗi cặp dòng tạo một mục `menu[ten] = gia`.
  2. Dùng phương thức **tra cứu an toàn** `menu.get(mon, default)` để lấy giá trong thời gian $O(1)$ mà không bị lỗi `KeyError` nếu món không tồn tại.

```python
n = int(input())                                # Nhập số lượng món n
menu = {}                                       # Khởi tạo Dictionary rỗng lưu thực đơn
for i in range(n):                              # Lặp n lần
    ten = input()                               # Nhập tên món (key)
    menu[ten] = int(input())                    # Nhập giá (value) và gán vào Dictionary
mon = input()                                   # Nhập tên món khách hỏi
print(menu.get(mon, "Khong co mon nay"))        # Lấy giá theo khóa, nếu không có trả về chuỗi mặc định
```

### Bài 33: Thống kê trái cây đã bán (`dict03`)

* **Đề bài:** Cửa hàng trái cây ghi lại từng lượt bán. Nhập số lượt `n`, sau đó n dòng mỗi dòng là tên loại trái cây đã bán. Dùng Dictionary đếm số lượt bán của từng loại (thứ tự khóa theo lần xuất hiện đầu tiên) và in Dictionary đó.
* **Input:** Dòng 1: n. n dòng tiếp theo: tên trái cây.
* **Output:** Một dòng là Dictionary.
* **Ví dụ:** `4`, `cam`, `tao`, `cam`, `cam` $\rightarrow$ `{'cam': 3, 'tao': 1}`
* **Thuật toán & Cấu trúc vận hành:**
  1. Áp dụng mẫu **Đếm tần suất (Frequency Counter)** bằng Dictionary.
  2. Với mỗi tên trái cây đọc được, cập nhật `dem[ten] = dem.get(ten, 0) + 1`: nếu `ten` chưa có trong `dem`, `.get()` trả về `0` rồi cộng `1`; nếu đã có, lấy số cũ cộng `1`.

```python
n = int(input())                        # Nhập số lượt bán n
dem = {}                                # Khởi tạo Dictionary rỗng để đếm
for i in range(n):                      # Lặp n lần
    ten = input()                       # Nhập tên loại trái cây
    dem[ten] = dem.get(ten, 0) + 1      # Lấy số đếm hiện tại (mặc định 0 nếu chưa có) rồi cộng thêm 1
print(dem)                              # In ra Dictionary thống kê
```

### Bài 34: Quy đổi điểm chữ (`dict04`)

* **Đề bài:** Bảng quy đổi điểm chữ được cho sẵn: `{'A': 'Gioi', 'B': 'Kha', 'C': 'Trung binh', 'D': 'Yeu', 'F': 'Kem'}`. Nhập số môn `n`, sau đó n dòng mỗi dòng là một điểm chữ. Với mỗi điểm, in ra xếp loại tương ứng; nếu không có trong bảng, in `Khong hop le`.
* **Input:** Dòng 1: n. n dòng tiếp theo: điểm chữ.
* **Output:** n dòng: xếp loại tương ứng.
* **Ví dụ:** `3`, `A`, `C`, `F` $\rightarrow$ `Gioi`, `Trung binh`, `Kem`
* **Thuật toán & Cấu trúc vận hành:**
  1. Sử dụng kỹ thuật **Bảng tra cứu (Lookup Table)** bằng Dictionary thay cho chuỗi `if-elif` dài dòng.
  2. Lặp `n` lần, mỗi lần tra trực tiếp điểm chữ qua `bang.get(diem, "Khong hop le")` và in ra ngay.

```python
bang = {'A': 'Gioi', 'B': 'Kha', 'C': 'Trung binh', 'D': 'Yeu', 'F': 'Kem'} # Bảng quy đổi cho sẵn
n = int(input())                            # Nhập số môn n
for i in range(n):                          # Lặp n lần
    diem = input()                          # Nhập điểm chữ
    print(bang.get(diem, "Khong hop le"))   # Tra xếp loại, không có trong bảng thì in "Khong hop le"
```

### Bài 35: Nhập thêm hàng vào kho (`dict05`)

* **Đề bài:** Kho hàng lưu số lượng tồn trong Dictionary. Nhập số mặt hàng `n` và n lần (tên hàng; số lượng). Sau đó nhập tên một mặt hàng và số lượng nhập thêm: nếu đã có thì cộng dồn, nếu chưa có thì thêm mới. In Dictionary sau khi cập nhật.
* **Input:** Dòng 1: n. Sau đó n lần: tên hàng; số lượng. Tiếp theo: tên hàng nhập thêm; số lượng nhập thêm.
* **Output:** Một dòng là Dictionary.
* **Ví dụ:** `2`, `gao`, `10`, `muoi`, `5`, `gao`, `3` $\rightarrow$ `{'gao': 13, 'muoi': 5}`
* **Thuật toán & Cấu trúc vận hành:**
  1. Khởi tạo dữ liệu tồn kho ban đầu vào Dictionary `kho`.
  2. Đọc mặt hàng nhập thêm (`ten`, `sl`).
  3. Dùng công thức gộp cả 2 trường hợp (cập nhật cũ và thêm mới): `kho[ten] = kho.get(ten, 0) + sl`.

```python
n = int(input())                        # Nhập số mặt hàng hiện có trong kho
kho = {}                                # Khởi tạo Dictionary kho
for i in range(n):                      # Lặp n lần để nhập tồn kho ban đầu
    ten = input()                       # Nhập tên hàng
    kho[ten] = int(input())             # Nhập số lượng tồn
ten = input()                           # Nhập tên mặt hàng nhập thêm
sl = int(input())                       # Nhập số lượng nhập thêm
kho[ten] = kho.get(ten, 0) + sl         # Cộng dồn vào số cũ (nếu chưa có thì lấy 0 + sl)
print(kho)                              # In Dictionary sau khi cập nhật
```

### Bài 36: Bảng điểm cuối kỳ (`dict06`)

* **Đề bài:** Nhập số sinh viên `n` và n lần (tên; điểm là số nguyên), lưu vào Dictionary. Duyệt Dictionary bằng phương thức trả về các cặp khóa - giá trị, in mỗi sinh viên trên một dòng theo dạng `ten - diem`. Dòng cuối in số sinh viên có điểm từ 5 trở lên.
* **Input:** Dòng 1: n. Sau đó n lần: tên; điểm.
* **Output:** n dòng: tên - điểm. Dòng cuối: số sinh viên đạt.
* **Ví dụ:** `3`, `An`, `7`, `Binh`, `4`, `Chi`, `5` $\rightarrow$ `An - 7`, `Binh - 4`, `Chi - 5`, `2`
* **Thuật toán & Cấu trúc vận hành:**
  1. Nạp danh sách sinh viên và điểm vào Dictionary `bang` (nếu trùng tên, điểm sau tự ghi đè điểm trước).
  2. Dùng `.items()` kết hợp giải nén tuple (`for ten, diem in bang.items():`) để truy cập đồng thời cả khóa và giá trị.
  3. Vừa in từng dòng vừa đếm số sinh viên có `diem >= 5`.

```python
n = int(input())                        # Nhập số sinh viên n
bang = {}                               # Khởi tạo Dictionary lưu bảng điểm
for i in range(n):                      # Lặp n lần
    ten = input()                       # Nhập tên sinh viên
    bang[ten] = int(input())            # Nhập điểm của sinh viên đó
dat = 0                                 # Biến đếm số sinh viên đạt (điểm >= 5)
for ten, diem in bang.items():          # Duyệt từng cặp (khóa, giá trị) bằng .items()
    print(ten, "-", diem)               # In theo định dạng ten - diem
    if diem >= 5:                       # Nếu điểm từ 5 trở lên
        dat += 1                        # Tăng biến đếm
print(dat)                              # Dòng cuối: In số sinh viên đạt
```

### Bài 37: Xóa tài khoản khách hàng (`dict07`)

* **Đề bài:** Hệ thống lưu khách hàng trong Dictionary (key là mã khách hàng, value là tên). Nhập n và n lần (mã; tên). Sau đó nhập mã cần xóa: dùng phương thức xóa có trả về giá trị để lấy tên khách bị xóa, nếu mã không tồn tại thì lấy giá trị mặc định `Khong ton tai`. In tên lấy được và số khách còn lại (mỗi giá trị một dòng).
* **Input:** Dòng 1: n. Sau đó n lần: mã; tên. Dòng cuối: mã cần xóa.
* **Output:** Dòng 1: tên khách bị xóa hoặc `Khong ton tai`. Dòng 2: số khách còn lại.
* **Ví dụ:** `2`, `KH1`, `An`, `KH2`, `Binh`, `KH1` $\rightarrow$ `An` và `1`
* **Thuật toán & Cấu trúc vận hành:**
  1. Lưu dữ liệu khách hàng vào Dictionary `kh`.
  2. Gọi `kh.pop(ma, "Khong ton tai")`: nếu `ma` tồn tại, nó bị xóa khỏi `kh` và hàm trả về tên tương ứng; nếu không tồn tại, `kh` giữ nguyên và hàm trả về chuỗi mặc định mà không phát sinh lỗi `KeyError`.
  3. In số khách còn lại bằng `len(kh)`.

```python
n = int(input())                            # Nhập số khách hàng n
kh = {}                                     # Khởi tạo Dictionary khách hàng
for i in range(n):                          # Lặp n lần
    ma = input()                            # Nhập mã khách hàng
    kh[ma] = input()                        # Nhập tên khách hàng
ma = input()                                # Nhập mã khách cần xóa
print(kh.pop(ma, "Khong ton tai"))          # Xóa khóa ma và in tên; nếu không có thì in "Khong ton tai"
print(len(kh))                              # In số lượng khách hàng còn lại
```

### Bài 38: Gộp bảng giá hai nhà cung cấp (`dict08`)

* **Đề bài:** Cửa hàng nhận bảng giá từ hai nhà cung cấp. Nhập n1 và n1 lần (tên hàng; giá) của bảng 1, sau đó nhập n2 và n2 lần (tên hàng; giá) của bảng 2. Dùng một phương thức của Dictionary để cập nhật bảng 1 bằng bảng 2 (giá ở bảng 2 ghi đè nếu trùng tên hàng). In bảng 1 sau khi cập nhật.
* **Input:** Dòng 1: n1; sau đó n1 lần: tên; giá. Tiếp theo: n2; sau đó n2 lần: tên; giá.
* **Output:** Một dòng là Dictionary bảng 1 sau khi cập nhật.
* **Ví dụ:** `2`, `but`, `5000`, `vo`, `12000`, `2`, `vo`, `11000`, `thuoc`, `7000` $\rightarrow$ `{'but': 5000, 'vo': 11000, 'thuoc': 7000}`
* **Thuật toán & Cấu trúc vận hành:**
  1. Đọc lần lượt hai bảng giá vào hai Dictionary `bang1` và `bang2`.
  2. Gọi `bang1.update(bang2)` để gộp trực tiếp tại chỗ (in-place): khóa mới sẽ được thêm vào cuối `bang1`, khóa trùng sẽ bị ghi đè bằng giá trị của `bang2`.

```python
bang1 = {}                              # Khởi tạo bảng giá 1
for i in range(int(input())):           # Nhập n1 và lặp n1 lần
    ten = input()                       # Nhập tên hàng
    bang1[ten] = int(input())           # Nhập giá
bang2 = {}                              # Khởi tạo bảng giá 2
for i in range(int(input())):           # Nhập n2 và lặp n2 lần
    ten = input()                       # Nhập tên hàng
    bang2[ten] = int(input())           # Nhập giá
bang1.update(bang2)                     # Cập nhật bang1 bằng bang2 (trùng khóa sẽ bị bang2 ghi đè)
print(bang1)                            # In bảng 1 sau khi gộp
```

### Bài 39: Sản phẩm đắt nhất (`dict09`)

* **Đề bài:** Nhập n và n lần (tên sản phẩm; giá), lưu vào Dictionary. In tên sản phẩm có giá cao nhất và giá của nó (cách nhau một dấu cách). Nếu nhiều sản phẩm cùng giá cao nhất, chọn sản phẩm được nhập trước.
* **Input:** Dòng 1: n ($n \ge 1$). Sau đó n lần: tên; giá.
* **Output:** Tên sản phẩm và giá cao nhất.
* **Ví dụ:** `3`, `laptop`, `15000000`, `chuot`, `200000`, `phim`, `500000` $\rightarrow$ `laptop 15000000`
* **Thuật toán & Cấu trúc vận hành:**
  1. Lưu danh sách sản phẩm vào Dictionary `sp`.
  2. Dùng `max(sp, key=sp.get)`: hàm `max()` duyệt các khóa của `sp` nhưng so sánh dựa trên giá trị trả về từ `sp.get(key)`.
  3. Theo cơ chế của Python, khi có nhiều khóa cùng đạt giá trị cực đại, `max()` luôn giữ khóa xuất hiện đầu tiên, thỏa mãn chính xác yêu cầu đề bài.

```python
n = int(input())                        # Nhập số sản phẩm n
sp = {}                                 # Khởi tạo Dictionary sản phẩm
for i in range(n):                      # Lặp n lần
    ten = input()                       # Nhập tên sản phẩm
    sp[ten] = int(input())              # Nhập giá sản phẩm
ten_max = max(sp, key=sp.get)           # Tìm khóa có giá trị (sp.get) lớn nhất; nếu bằng nhau lấy khóa đầu
print(ten_max, sp[ten_max])             # In tên sản phẩm đắt nhất và giá của nó
```

### Bài 40: Danh bạ tra ngược (`dict10`)

* **Đề bài:** Danh bạ lưu số điện thoại làm khóa và tên làm giá trị. Nhập n và n lần (số điện thoại; tên). Tạo Dictionary mới đảo ngược: key là tên, value là số điện thoại (nếu một tên có nhiều số thì giữ số nhập sau). In Dictionary mới, sau đó in danh sách tên đã sắp xếp tăng dần dưới dạng List.
* **Input:** Dòng 1: n. Sau đó n lần: số điện thoại; tên.
* **Output:** Dòng 1: Dictionary đảo ngược. Dòng 2: List tên đã sắp xếp.
* **Ví dụ:** `2`, `0905111222`, `An`, `0912333444`, `Binh` $\rightarrow$ `{'An': '0905111222', 'Binh': '0912333444'}` và `['An', 'Binh']`
* **Thuật toán & Cấu trúc vận hành:**
  1. Đọc dữ liệu vào `danh_ba` (sđt $\rightarrow$ tên).
  2. Duyệt `danh_ba.items()` và gán ngược lại vào `nguoc[ten] = sdt`. Nếu một tên xuất hiện nhiều lần, phép gán sau sẽ tự động ghi đè số điện thoại cũ.
  3. Gọi `sorted(nguoc)` để lấy List các khóa (tên) đã được sắp xếp tăng dần.

```python
n = int(input())                        # Nhập số liên hệ n
danh_ba = {}                            # Khởi tạo Dictionary danh bạ (sđt -> tên)
for i in range(n):                      # Lặp n lần
    sdt = input()                       # Nhập số điện thoại
    danh_ba[sdt] = input()              # Nhập tên
nguoc = {}                              # Khởi tạo Dictionary đảo ngược (tên -> sđt)
for sdt, ten in danh_ba.items():        # Duyệt từng cặp (sđt, tên)
    nguoc[ten] = sdt                    # Gán khóa là tên, giá trị là sđt (trùng tên tự ghi đè số mới)
print(nguoc)                            # Dòng 1: In Dictionary đảo ngược
print(sorted(nguoc))                    # Dòng 2: sorted() trên Dict trả về List các khóa đã sắp xếp
```

### Bài 41: Đếm ký tự trong mã giảm giá (`dict11`)

* **Đề bài:** Nhập một mã giảm giá (chuỗi không có khoảng trắng). Dùng Dictionary đếm số lần xuất hiện của từng ký tự (thứ tự khóa theo lần xuất hiện đầu tiên) và in Dictionary đó.
* **Input:** Một chuỗi là mã giảm giá.
* **Output:** Một dòng là Dictionary.
* **Ví dụ:** `SALE50` $\rightarrow$ `{'S': 1, 'A': 1, 'L': 1, 'E': 1, '5': 1, '0': 1}`
* **Thuật toán & Cấu trúc vận hành:**
  1. Vì chuỗi (String) trong Python là đối tượng khả duyệt (Iterable), ta dùng vòng lặp `for kt in ma:` để lấy lần lượt từng ký tự.
  2. Áp dụng công thức đếm tần suất `dem[kt] = dem.get(kt, 0) + 1`.

```python
ma = input()                            # Nhập chuỗi mã giảm giá
dem = {}                                # Khởi tạo Dictionary đếm ký tự
for kt in ma:                           # Duyệt trực tiếp từng ký tự kt trong chuỗi ma
    dem[kt] = dem.get(kt, 0) + 1        # Tăng số lần xuất hiện của ký tự kt lên 1
print(dem)                              # In Dictionary kết quả
```

### Bài 42: Tính tiền văn phòng phẩm (`dict12`)

* **Đề bài:** Bảng giá được cho sẵn: `gia = {'but': 5000, 'vo': 12000, 'thuoc': 7000, 'tay': 4000}`. Nhập n, sau đó n lần (tên món; số lượng). Tính tổng tiền các món có trong bảng giá; món không có trong bảng giá thì bỏ qua. In tổng tiền.
* **Input:** Dòng 1: n. Sau đó n lần: tên món; số lượng.
* **Output:** Một số nguyên là tổng tiền.
* **Ví dụ:** `2`, `but`, `3`, `vo`, `2` $\rightarrow$ `39000`
* **Thuật toán & Cấu trúc vận hành:**
  1. Khởi tạo bảng giá cố định `gia` và biến tích lũy `tong = 0`.
  2. Lặp `n` lần đọc `(mon, sl)`.
  3. Kiểm tra `if mon in gia:` để lọc bỏ các món không có trong danh mục, sau đó cộng `gia[mon] * sl` vào `tong`.

```python
gia = {'but': 5000, 'vo': 12000, 'thuoc': 7000, 'tay': 4000} # Bảng giá cho sẵn
n = int(input())                        # Nhập số món khách mua
tong = 0                                # Khởi tạo tổng tiền bằng 0
for i in range(n):                      # Lặp n lần
    mon = input()                       # Nhập tên món
    sl = int(input())                   # Nhập số lượng
    if mon in gia:                      # Kiểm tra món có trong bảng giá không
        tong += gia[mon] * sl           # Nếu có thì cộng đơn giá * số lượng vào tổng
print(tong)                             # In tổng tiền
```

### Bài 43: Tín chỉ học kỳ (`dict13`)

* **Đề bài:** Nhập n và n lần (tên học phần; số tín chỉ), lưu vào Dictionary. In List các học phần (theo thứ tự nhập), sau đó in tổng số tín chỉ của học kỳ.
* **Input:** Dòng 1: n. Sau đó n lần: tên học phần; số tín chỉ.
* **Output:** Dòng 1: List học phần. Dòng 2: tổng tín chỉ.
* **Ví dụ:** `3`, `CSLT`, `3`, `Toan`, `2`, `Anh van`, `3` $\rightarrow$ `['CSLT', 'Toan', 'Anh van']` và `8`
* **Thuật toán & Cấu trúc vận hành:**
  1. Lưu các học phần vào Dictionary `hk`.
  2. Trích xuất toàn bộ khóa bằng `hk.keys()` và ép kiểu sang `list()` để in đúng định dạng List.
  3. Trích xuất toàn bộ giá trị tín chỉ bằng `hk.values()` và tính tổng trực tiếp bằng `sum()`.

```python
n = int(input())                        # Nhập số học phần n
hk = {}                                 # Khởi tạo Dictionary học kỳ
for i in range(n):                      # Lặp n lần
    ten = input()                       # Nhập tên học phần
    hk[ten] = int(input())              # Nhập số tín chỉ
print(list(hk.keys()))                  # Dòng 1: Lấy tất cả khóa bằng .keys() và ép sang List để in
print(sum(hk.values()))                 # Dòng 2: Lấy tất cả giá trị bằng .values() và tính tổng
```

### Bài 44: Tra cứu phòng học (`dict14`)

* **Đề bài:** Nhà trường lưu Dictionary với key là mã phòng, value là số tầng. Nhập n và n lần (mã phòng; tầng). Sau đó nhập m và m mã phòng cần tra. Với mỗi mã, nếu có thì in `Phong <ma> o tang <tang>`, nếu không có thì in `Phong <ma> khong ton tai`.
* **Input:** Dòng 1: n. Sau đó n lần: mã phòng; tầng. Tiếp theo: m. m dòng cuối: mã phòng cần tra.
* **Output:** m dòng kết quả tra cứu.
* **Ví dụ:** `2`, `A101`, `1`, `B205`, `2`, `2`, `B205`, `C301` $\rightarrow$ `Phong B205 o tang 2`, `Phong C301 khong ton tai`
* **Thuật toán & Cấu trúc vận hành:**
  1. Chia làm 2 pha rõ rệt: Pha 1 nạp `n` phòng vào Dictionary `phong`; Pha 2 xử lý `m` truy vấn tra cứu.
  2. Ở mỗi truy vấn, dùng `if ma in phong:` để kiểm tra tồn tại trong $O(1)$ rồi in thông báo tương ứng.

```python
n = int(input())                                    # Nhập số phòng học n
phong = {}                                          # Khởi tạo Dictionary phòng học
for i in range(n):                                  # Lặp n lần
    ma = input()                                    # Nhập mã phòng
    phong[ma] = int(input())                        # Nhập số tầng
m = int(input())                                    # Nhập số lượng mã phòng cần tra cứu
for i in range(m):                                  # Lặp m lần
    ma = input()                                    # Nhập mã phòng cần tra
    if ma in phong:                                 # Nếu mã phòng tồn tại trong Dictionary
        print("Phong", ma, "o tang", phong[ma])     # In vị trí tầng
    else:                                           # Nếu không tồn tại
        print("Phong", ma, "khong ton tai")         # In thông báo không tồn tại
```

### Bài 45: Cộng điểm thưởng (`dict15`)

* **Đề bài:** Câu lạc bộ lưu điểm thành viên trong Dictionary (key là tên, value là điểm). Nhập n và n lần (tên; điểm), sau đó nhập số điểm thưởng b. Duyệt qua Dictionary để cộng b điểm cho tất cả thành viên, in Dictionary sau khi cộng và tổng điểm của câu lạc bộ.
* **Input:** Dòng 1: n. Sau đó n lần: tên; điểm. Dòng cuối: b.
* **Output:** Dòng 1: Dictionary sau khi cộng. Dòng 2: tổng điểm.
* **Ví dụ:** `2`, `An`, `10`, `Binh`, `20`, `5` $\rightarrow$ `{'An': 15, 'Binh': 25}` và `40`
* **Thuật toán & Cấu trúc vận hành:**
  1. Nạp dữ liệu vào Dictionary `diem` và đọc điểm thưởng `b`.
  2. Duyệt trực tiếp qua các khóa (`for ten in diem:`) để cập nhật giá trị tại chỗ bằng `diem[ten] += b`.
  3. In Dictionary sau khi cập nhật và tổng toàn bộ giá trị bằng `sum(diem.values())`.

```python
n = int(input())                        # Nhập số thành viên n
diem = {}                               # Khởi tạo Dictionary lưu điểm
for i in range(n):                      # Lặp n lần
    ten = input()                       # Nhập tên thành viên
    diem[ten] = int(input())            # Nhập điểm hiện tại
b = int(input())                        # Nhập số điểm thưởng b
for ten in diem:                        # Duyệt qua từng khóa (tên) trong Dictionary
    diem[ten] += b                      # Cộng thêm b điểm cho thành viên đó
print(diem)                             # Dòng 1: In Dictionary sau khi cộng điểm
print(sum(diem.values()))               # Dòng 2: In tổng điểm của cả câu lạc bộ
```

---

## Phần 4: String (15 bài)

### Bài 46: Lời chào thành viên mới (`str01`)

* **Đề bài:** Nhập tên thành viên mới, in ra lời chào theo dạng `Xin chao, <ten>!`, sau đó in số ký tự của tên.
* **Input:** Một dòng là tên thành viên.
* **Output:** Dòng 1: lời chào. Dòng 2: số ký tự của tên.
* **Ví dụ:** `An` $\rightarrow$ `Xin chao, An!` và `2`
* **Thuật toán & Cấu trúc vận hành:**
  1. Đọc chuỗi `ten`.
  2. Dùng toán tử ghép chuỗi `+` để nối liền `"Xin chao, "`, `ten` và `"!"` (không bị dư dấu cách trước dấu chấm than như khi dùng dấu phẩy trong `print()`).
  3. Dùng `len(ten)` để đếm tổng số ký tự (bao gồm cả khoảng trắng nếu có).

```python
ten = input()                           # Nhập tên thành viên mới
print("Xin chao, " + ten + "!")         # Nối chuỗi bằng toán tử + để tạo lời chào và in ra
print(len(ten))                         # In số ký tự của tên bằng hàm len()
```

### Bài 47: Biển hiệu cửa hàng (`str02`)

* **Đề bài:** Một cửa hàng muốn thử tên biển hiệu ở hai kiểu chữ. Nhập tên cửa hàng, in tên viết hoa toàn bộ trên dòng 1 và viết thường toàn bộ trên dòng 2.
* **Input:** Một dòng là tên cửa hàng.
* **Output:** Dòng 1: chữ in hoa. Dòng 2: chữ thường.
* **Ví dụ:** `Tiem Banh Ngot` $\rightarrow$ `TIEM BANH NGOT` và `tiem banh ngot`
* **Thuật toán & Cấu trúc vận hành:**
  1. Đọc chuỗi `ten`.
  2. Gọi hai phương thức biến đổi kiểu chữ `.upper()` và `.lower()`. Lưu ý: chuỗi trong Python là bất biến (immutable), nên các phương thức này trả về chuỗi mới mà không làm thay đổi biến `ten` gốc.

```python
ten = input()                           # Nhập tên cửa hàng
print(ten.upper())                      # Dòng 1: Chuyển toàn bộ thành chữ in hoa và in ra
print(ten.lower())                      # Dòng 2: Chuyển toàn bộ thành chữ thường và in ra
```

### Bài 48: Đếm nguyên âm (`str03`)

* **Đề bài:** Nhập một câu tiếng Việt không dấu. Đếm số nguyên âm trong câu, gồm các chữ cái a, e, i, o, u, y, không phân biệt chữ hoa và chữ thường.
* **Input:** Một dòng là câu cần đếm.
* **Output:** Một số nguyên là số nguyên âm.
* **Ví dụ:** `Hoc Python rat vui` $\rightarrow$ `6`
* **Thuật toán & Cấu trúc vận hành:**
  1. Chuẩn hóa toàn bộ câu về chữ thường bằng `.lower()` ngay khi nhập để chỉ cần kiểm tra tập 6 nguyên âm thường `"aeiouy"`.
  2. Duyệt từng ký tự `kt`, dùng toán tử `in` để kiểm tra thuộc tập nguyên âm và tăng biến đếm.

```python
cau = input().lower()                   # Nhập câu và chuyển ngay về chữ thường để dễ kiểm tra
dem = 0                                 # Khởi tạo biến đếm bằng 0
for kt in cau:                          # Duyệt từng ký tự kt trong câu
    if kt in "aeiouy":                  # Nếu ký tự kt nằm trong tập nguyên âm a, e, i, o, u, y
        dem += 1                        # Tăng biến đếm lên 1
print(dem)                              # In tổng số nguyên âm
```

### Bài 49: Ký tự đầu và cuối của mã đơn (`str04`)

* **Đề bài:** Mã đơn hàng có ký tự đầu cho biết kênh bán và ký tự cuối là ký tự kiểm tra. Nhập mã đơn (ít nhất 1 ký tự), in ký tự đầu, ký tự cuối và độ dài mã, mỗi giá trị trên một dòng.
* **Input:** Một dòng là mã đơn hàng.
* **Output:** 3 dòng: ký tự đầu, ký tự cuối, độ dài.
* **Ví dụ:** `W2026X` $\rightarrow$ `W`, `X`, `6`
* **Thuật toán & Cấu trúc vận hành:**
  1. Đọc chuỗi `ma`.
  2. Truy cập trực tiếp bằng chỉ mục (Indexing): `ma[0]` lấy ký tự đầu, `ma[-1]` lấy ký tự cuối (hoạt động đúng cả khi chuỗi chỉ có 1 ký tự), và `len(ma)` lấy độ dài.

```python
ma = input()                            # Nhập mã đơn hàng
print(ma[0])                            # Dòng 1: In ký tự đầu tiên (chỉ mục 0)
print(ma[-1])                           # Dòng 2: In ký tự cuối cùng (chỉ mục -1)
print(len(ma))                          # Dòng 3: In độ dài mã đơn
```

### Bài 50: Email nội bộ (`str05`)

* **Đề bài:** Email nội bộ của trường kết thúc bằng `@due.edu.vn`. Nhập n, sau đó n email (mỗi email một dòng). Với mỗi email, in `Noi bo` nếu kết thúc bằng `@due.edu.vn`, ngược lại in `Ben ngoai`.
* **Input:** Dòng 1: n. n dòng tiếp theo: email.
* **Output:** n dòng: `Noi bo` hoặc `Ben ngoai`.
* **Ví dụ:** `2`, `an@due.edu.vn`, `binh@gmail.com` $\rightarrow$ `Noi bo`, `Ben ngoai`
* **Thuật toán & Cấu trúc vận hành:**
  1. Lặp `n` lần để xử lý từng email.
  2. Dùng phương thức `.endswith("@due.edu.vn")` để kiểm tra chính xác phần đuôi (khác với toán tử `in` sẽ nhận nhầm các địa chỉ như `due.edu.vn@gmail.com`).

```python
n = int(input())                        # Nhập số lượng email n
for i in range(n):                      # Lặp n lần
    email = input()                     # Nhập từng địa chỉ email
    if email.endswith("@due.edu.vn"):   # Kiểm tra chuỗi có kết thúc bằng "@due.edu.vn" không
        print("Noi bo")                 # Nếu đúng in Noi bo
    else:                               # Ngược lại
        print("Ben ngoai")              # In Ben ngoai
```

### Bài 51: Mã khuyến mãi đảo ngược (`str06`)

* **Đề bài:** Để tạo mã khuyến mãi bí mật, cửa hàng viết ngược tên chương trình. Nhập tên chương trình, in chuỗi đảo ngược của nó.
* **Input:** Một dòng là tên chương trình.
* **Output:** Một dòng là chuỗi đảo ngược.
* **Ví dụ:** `SALE` $\rightarrow$ `ELAS`
* **Thuật toán & Cấu trúc vận hành:**
  1. Đọc chuỗi `ten`.
  2. Dùng cú pháp cắt lát `[start:stop:step]` với `start` và `stop` để trống, `step = -1` (`ten[::-1]`) để trích xuất toàn bộ chuỗi theo chiều từ phải sang trái.

```python
ten = input()                           # Nhập tên chương trình
print(ten[::-1])                        # Cắt lát với bước nhảy -1 để đảo ngược toàn bộ chuỗi và in ra
```

### Bài 52: Đếm số từ trong khẩu hiệu (`str07`)

* **Đề bài:** Nhập một khẩu hiệu (các từ cách nhau bởi một hoặc nhiều khoảng trắng). In số từ trong khẩu hiệu.
* **Input:** Một dòng là khẩu hiệu.
* **Output:** Một số nguyên là số từ.
* **Ví dụ:** `Hoc that thi that` $\rightarrow$ `4`
* **Thuật toán & Cấu trúc vận hành:**
  1. Gọi `khau_hieu.split()` **không truyền tham số**: Python sẽ tự động gom mọi khoảng trắng liên tiếp thành một dấu phân cách và bỏ qua khoảng trắng thừa ở hai đầu.
  2. Đếm số phần tử của List các từ thu được bằng `len()`.

```python
khau_hieu = input()                     # Nhập khẩu hiệu
print(len(khau_hieu.split()))           # .split() tách từ (tự bỏ khoảng trắng thừa), len() đếm số từ
```

### Bài 53: Chiều cao có dấu phẩy (`str08`)

* **Đề bài:** Người dùng nhập chiều cao theo mét với dấu phẩy thập phân, ví dụ `1,72`. Hãy thay dấu phẩy bằng dấu chấm, in chuỗi đã sửa, sau đó đổi sang số thực và in chiều cao theo xăng-ti-mét (làm tròn đến số nguyên bằng hàm `round()`).
* **Input:** Một dòng là chiều cao dạng m,cc.
* **Output:** Dòng 1: chuỗi đã thay dấu. Dòng 2: chiều cao theo cm.
* **Ví dụ:** `1,72` $\rightarrow$ `1.72` và `172`
* **Thuật toán & Cấu trúc vận hành:**
  1. Thay thế dấu phẩy sang dấu chấm chuẩn quốc tế bằng `.replace(",", ".")` để Python có thể hiểu là số thực.
  2. Ép kiểu sang `float`, nhân với `100` để đổi từ mét sang xăng-ti-mét, và dùng `round()` để xử lý sai số dấu phẩy động (ví dụ `1.72 * 100` đôi khi ra `172.00000000000003`).

```python
s = input().replace(",", ".")           # Nhập chuỗi và thay tất cả dấu phẩy "," thành dấu chấm "."
print(s)                                # Dòng 1: In chuỗi sau khi thay dấu
print(round(float(s) * 100))            # Dòng 2: Đổi sang số thực (float), nhân 100 đổi ra cm và làm tròn
```

### Bài 54: Đường viền trang trí (`str09`)

* **Đề bài:** Để in thiệp chúc mừng, cần tạo đường viền bằng cách lặp lại một ký tự. Nhập một ký tự và số nguyên n, in đường viền gồm ký tự đó lặp lại n lần, sau đó in độ dài đường viền.
* **Input:** Dòng 1: ký tự. Dòng 2: n.
* **Output:** Dòng 1: đường viền. Dòng 2: độ dài.
* **Ví dụ:** `*`, `10` $\rightarrow$ `**********` và `10`
* **Thuật toán & Cấu trúc vận hành:**
  1. Đọc ký tự `kt` (dạng chuỗi) và số lần lặp `n` (ép kiểu `int`).
  2. Dùng toán tử nhân chuỗi `kt * n` để tạo chuỗi lặp lại trong 1 bước, sau đó in chuỗi và độ dài `len(vien)`.

```python
kt = input()                            # Nhập ký tự trang trí
n = int(input())                        # Nhập số lần lặp n (ép kiểu số nguyên)
vien = kt * n                           # Dùng toán tử * để lặp lại chuỗi kt đúng n lần
print(vien)                             # Dòng 1: In đường viền
print(len(vien))                        # Dòng 2: In độ dài đường viền
```

### Bài 55: Tìm từ khóa trong mô tả (`str10`)

* **Đề bài:** Nhập mô tả sản phẩm (dòng 1) và một từ khóa (dòng 2). Dùng phương thức tìm kiếm của chuỗi để in `Vi tri: k` với k là vị trí xuất hiện đầu tiên (đánh số từ 0); nếu không tìm thấy thì in `Khong tim thay`. Phân biệt chữ hoa và chữ thường.
* **Input:** Dòng 1: mô tả. Dòng 2: từ khóa.
* **Output:** Một dòng kết quả.
* **Ví dụ:** `Ao thun cotton mau trang`, `cotton` $\rightarrow$ `Vi tri: 8`
* **Thuật toán & Cấu trúc vận hành:**
  1. Gọi `mo_ta.find(tu)` để tìm chỉ mục xuất hiện đầu tiên của chuỗi con `tu`.
  2. Khác với `.index()` (gây lỗi nếu không thấy), `.find()` trả về `-1` khi không tìm thấy. Kiểm tra `vt == -1` để rẽ nhánh in kết quả.

```python
mo_ta = input()                         # Nhập mô tả sản phẩm
tu = input()                            # Nhập từ khóa cần tìm
vt = mo_ta.find(tu)                     # Tìm vị trí đầu tiên của từ khóa (không thấy trả về -1)
if vt == -1:                            # Nếu kết quả là -1 (không tìm thấy)
    print("Khong tim thay")             # In thông báo không tìm thấy
else:                                   # Ngược lại (tìm thấy tại vị trí vt)
    print("Vi tri:", vt)                # In vị trí tìm được
```

### Bài 56: Chuẩn hóa tên thành phố (`str11`)

* **Đề bài:** Người dùng nhập tên thành phố có thể thừa khoảng trắng ở hai đầu và viết hoa, viết thường lộn xộn, ví dụ `   da NANG  `. Hãy bỏ khoảng trắng ở hai đầu và viết hoa chữ cái đầu mỗi từ, sau đó in kết quả.
* **Input:** Một dòng là tên thành phố.
* **Output:** Một dòng là tên đã chuẩn hóa.
* **Ví dụ:** `   da NANG  ` $\rightarrow$ `Da Nang`
* **Thuật toán & Cấu trúc vận hành:**
  1. Áp dụng kỹ thuật **nối chuỗi phương thức (Method Chaining)**: `s.strip().title()`.
  2. `.strip()` chạy trước để cắt bỏ khoảng trắng thừa ở 2 đầu, kết quả chuỗi mới được chuyển tiếp ngay cho `.title()` để viết hoa chữ cái đầu mỗi từ và viết thường các chữ cái còn lại.

```python
s = input()                             # Nhập tên thành phố
print(s.strip().title())                # .strip() xóa khoảng trắng 2 đầu, .title() viết hoa chữ đầu mỗi từ
```

### Bài 57: Đếm chữ số trong mã vận đơn (`str12`)

* **Đề bài:** Mã vận đơn gồm chữ cái và chữ số, ví dụ `VN2026DN15`. Nhập mã vận đơn, đếm số chữ số và số chữ cái trong mã, in hai giá trị cách nhau một dấu cách.
* **Input:** Một dòng là mã vận đơn.
* **Output:** Hai số nguyên: số chữ số và số chữ cái.
* **Ví dụ:** `VN2026DN15` $\rightarrow$ `6 4`
* **Thuật toán & Cấu trúc vận hành:**
  1. Khởi tạo hai biến đếm `so = 0` và `chu = 0`.
  2. Duyệt từng ký tự `kt` trong chuỗi `ma`.
  3. Dùng `if kt.isdigit()` và `elif kt.isalpha()` để phân loại (dùng `elif` thay vì `else` để tự động bỏ qua các ký tự đặc biệt như dấu gạch ngang `-` hoặc khoảng trắng).

```python
ma = input()                            # Nhập mã vận đơn
so = 0                                  # Biến đếm chữ số
chu = 0                                 # Biến đếm chữ cái
for kt in ma:                           # Duyệt từng ký tự trong mã
    if kt.isdigit():                    # Nếu ký tự là chữ số (0-9)
        so += 1                         # Tăng biến đếm chữ số
    elif kt.isalpha():                  # Ngược lại, nếu ký tự là chữ cái (a-z, A-Z)
        chu += 1                        # Tăng biến đếm chữ cái
print(so, chu)                          # In số chữ số và số chữ cái
```

### Bài 58: Kiểm tra mã PIN (`str13`)

* **Đề bài:** Mã PIN hợp lệ phải gồm từ 4 đến 6 ký tự và tất cả đều là chữ số. Nhập n, sau đó n mã PIN (mỗi mã một dòng). Với mỗi mã, in `Hop le` hoặc `Khong hop le`.
* **Input:** Dòng 1: n. n dòng tiếp theo: mã PIN.
* **Output:** n dòng kết quả kiểm tra.
* **Ví dụ:** `3`, `1234`, `12a4`, `123` $\rightarrow$ `Hop le`, `Khong hop le`, `Khong hop le`
* **Thuật toán & Cấu trúc vận hành:**
  1. Lặp `n` lần để kiểm tra từng mã PIN.
  2. Kết hợp hai điều kiện bằng toán tử `and`: so sánh chuỗi `4 <= len(pin) <= 6` (độ dài hợp lệ) VÀ `pin.isdigit()` (100% ký tự là chữ số, không chứa chữ hay khoảng trắng).

```python
n = int(input())                                # Nhập số lượng mã PIN cần kiểm tra
for i in range(n):                              # Lặp n lần
    pin = input()                               # Nhập từng mã PIN
    if 4 <= len(pin) <= 6 and pin.isdigit():    # Kiểm tra độ dài từ 4 đến 6 VÀ toàn bộ là chữ số
        print("Hop le")                         # Nếu cả 2 điều kiện đúng -> Hợp lệ
    else:                                       # Ngược lại
        print("Khong hop le")                   # Không hợp lệ
```

### Bài 59: Ghép họ tên và tên viết tắt (`str14`)

* **Đề bài:** Nhập họ, tên đệm và tên (mỗi phần một dòng). In họ tên đầy đủ (các phần cách nhau một dấu cách) và tên viết tắt gồm chữ cái đầu của mỗi phần viết hoa, ví dụ `Nguyen Van An` có tên viết tắt `NVA`.
* **Input:** 3 dòng: họ, tên đệm, tên.
* **Output:** Dòng 1: họ tên đầy đủ. Dòng 2: tên viết tắt.
* **Ví dụ:** `Nguyen`, `Van`, `An` $\rightarrow$ `Nguyen Van An` và `NVA`
* **Thuật toán & Cấu trúc vận hành:**
  1. Đọc 3 chuỗi `ho`, `dem`, `ten`.
  2. Ghép thành họ tên đầy đủ bằng `" ".join([ho, dem, ten])`.
  3. Lấy ký tự đầu tiên của từng phần (`ho[0] + dem[0] + ten[0]`) rồi gọi `.upper()` để đảm bảo tên viết tắt luôn in hoa.

```python
ho = input()                                        # Nhập họ
dem = input()                                       # Nhập tên đệm
ten = input()                                       # Nhập tên
print(" ".join([ho, dem, ten]))                     # Dòng 1: Ghép 3 phần bằng dấu cách
print((ho[0] + dem[0] + ten[0]).upper())            # Dòng 2: Lấy chữ đầu mỗi phần, nối lại và viết hoa
```

### Bài 60: Tách ngày và giờ giao dịch (`str15`)

* **Đề bài:** Thời điểm giao dịch được lưu dạng `nam-thang-ngay gio:phut`, ví dụ `2026-12-08 21:14`. Nhập một thời điểm, dùng phương thức tách chuỗi để in ra: ngày giao dịch (phần trước khoảng trắng), giờ giao dịch (phần sau khoảng trắng) và năm, mỗi giá trị trên một dòng.
* **Input:** Một dòng là thời điểm giao dịch.
* **Output:** 3 dòng: ngày, giờ, năm.
* **Ví dụ:** `2026-12-08 21:14` $\rightarrow$ `2026-12-08`, `21:14`, `2026`
* **Thuật toán & Cấu trúc vận hành:**
  1. Tách chuỗi theo hai tầng (Hierarchical Splitting):
     * Tầng 1: dùng `tg.split(" ")` tách theo dấu cách để lấy `ngay` (chỉ mục `0`) và `gio` (chỉ mục `1`).
     * Tầng 2: tiếp tục tách chuỗi `ngay` theo dấu gạch ngang `ngay.split("-")` và lấy phần tử đầu tiên (chỉ mục `0`) chính là năm.

```python
tg = input()                            # Nhập thời điểm giao dịch (vd: "2026-12-08 21:14")
phan = tg.split(" ")                    # Tách chuỗi theo dấu cách thành List 2 phần: [ngày, giờ]
ngay = phan[0]                          # Phần tử đầu tiên là ngày ("2026-12-08")
gio = phan[1]                           # Phần tử thứ hai là giờ ("21:14")
print(ngay)                             # Dòng 1: In ngày giao dịch
print(gio)                              # Dòng 2: In giờ giao dịch
print(ngay.split("-")[0])               # Dòng 3: Tách ngày theo dấu "-" và lấy phần tử đầu (năm)
```