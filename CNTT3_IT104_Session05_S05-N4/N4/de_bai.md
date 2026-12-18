## N4. Phông chữ cho hai trang của tiệm may áo dài

- Mức: Nâng cao (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: nhúng Google Fonts, chọn độ đậm, danh sách dự phòng (Lesson 04); tệp CSS chung cho nhiều trang (Lesson 01); `font-weight` (Lesson 02)

**Bối cảnh.** Tiệm may Lụa Mây có trang bảng giá và trang đặt lịch đo, dùng chung `css/style.css`. Bản thiết kế quy định: tên tiệm và tiêu đề dùng Literata đậm 700; mọi chữ còn lại dùng Lexend, chỉ hai độ đậm 400 và 500. Chủ tiệm không muốn khách tải tệp phông thừa, và không muốn chữ đậm nào bị trình duyệt tự làm đậm từ tệp khác.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Trang `index.html` ở điện thoại (390 px):

![Giao diện mẫu N4, index.html, 390 px](mau/mau_390.png)

Trang `index.html` ở máy tính (1280 px):

![Giao diện mẫu N4, index.html, 1280 px](mau/mau_1280.png)

Trang `dat-lich.html` ở điện thoại (390 px):

![Giao diện mẫu N4, dat-lich.html, 390 px](mau/mau_dat_lich_390.png)

Trang `dat-lich.html` ở máy tính (1280 px):

![Giao diện mẫu N4, dat-lich.html, 1280 px](mau/mau_dat_lich_1280.png)

**Yêu cầu.**

- Nhúng đúng các kiểu chữ trên bằng thẻ `link` (kèm kết nối trước) ở cả hai trang, trước dòng nối `css/style.css`.
- Sửa `css/style.css`: danh sách phông có dự phòng (Georgia, Arial và họ chung); mọi chữ dùng Lexend chỉ ở độ đậm 400 hoặc 500. Liên kết điều hướng, giá may, ô tiêu đề bảng, nhãn biểu mẫu đậm 500.
- Lưu ý: ô nhập (`input`), ô chọn (`select`), vùng văn bản (`textarea`) và nút không tự kế thừa phông của `body`, trình duyệt vẽ chúng bằng phông riêng. Đề không đòi đổi phông các ô này, nhưng bạn phải nhận ra sự khác biệt (xem Đầu ra).

Tệp phát: `N4.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html`, `starter/dat-lich.html`, `starter/css/style.css`.

**Đầu ra.** Ba tệp đã sửa và `tra_loi.md` ghi: số tệp phông thẻ Network tải về ở mỗi trang (lọc Font, tắt bộ nhớ đệm), kèm tên các tệp; Rendered Fonts của các phần tử dưới và thêm một dòng cho ô nhập "Họ tên" (không phải nhãn): phông đo được và vì sao khác nhãn. Số tệp không bằng số độ đậm: Google chia mỗi phông thành nhiều tệp theo bảng chữ (latin, latin-ext, vietnamese...) và trình duyệt chỉ tải bảng chữ mà trang dùng; Lexend và Literata mỗi tệp phủ nhiều độ đậm. Ghi số bạn đo được, số này có thể đổi khi Google cập nhật.

Rendered Fonts mong đợi:

| Phần tử | Rendered Fonts mong đợi |
|---|---|
| `h1` của hai trang | Literata |
| Liên kết "Đặt lịch đo", ô "Kiểu áo", nhãn "Họ tên" | Lexend |

**Tự kiểm.** Trong thư mục `N4`, chạy `python kiem_tra.py` (macOS, Linux: `python3 kiem_tra.py`).
