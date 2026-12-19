# Kết quả

## Dự đoán và phông thực sự hiển thị

| Bản | `h1` / đoạn văn / câu thơ in nghiêng | Số tệp phông | CSS của Google bắt đầu tải |
|---|---|---:|---|
| `ban-link` | Merriweather 700 / Source Sans 3 400 / Source Sans 3 400 nghiêng | 6 | Trước khi `style.css` tải xong; gần như song song |
| `ban-import` | Merriweather 700 / Source Sans 3 400 / Source Sans 3 400 nghiêng | 6 | Sau khi `style.css` tải và được đọc |
| `ban-import-sau` | Georgia đậm / Arial / Arial nghiêng | 0 | Không tải |
| `ban-moi-kieu` | Merriweather 700 / Source Sans 3 400 / Source Sans 3 italic | 9 | Trước khi `style.css` tải xong; gần như song song |

## Đo trên trình duyệt

| Bản | Lượt 1 | Lượt 2 |
|---|---|---|
| `ban-link` | CSS Google bắt đầu trước/đồng thời với `style.css`; 6 tệp phông | Như lượt 1 |
| `ban-import` | `style.css` tải trước, sau đó mới đến CSS Google; 6 tệp phông | Như lượt 1 |
| `ban-import-sau` | Chỉ có `style.css`; không có CSS Google hay tệp phông | Như lượt 1 |
| `ban-moi-kieu` | CSS Google bắt đầu trước/đồng thời với `style.css`; 9 tệp phông | Như lượt 1 |

## Giải thích và kiểm CSS

Ở hai bản dùng font tĩnh, CSS của Google chỉ khai báo kiểu thường cho Source Sans 3; `font-style: italic` của `blockquote` không khiến trình duyệt tải thêm biến thể italic, nên kiểu nghiêng được tổng hợp. `ban-moi-kieu` yêu cầu nhiều độ đậm và cả kiểu nghiêng; trên nội dung tiếng Việt của trang, Network ghi nhận 9 tệp phông thay vì 6.

Đã gửi `ban-import-sau/css/style.css` tới CSS Portal CSS Validator. Kết quả: **“Valid, with notes”**; **0 errors, 0 warnings, 1 info**. Thông báo :

> @import blocks parallel loading — consider using `<link>` tags or bundling CSS files instead  
> Line 8 · Info

Thông báo này nói về chi phí hiệu năng của `@import`, nhưng không chỉ ra vấn đề vị trí của nó; việc kiểm tra trên trình duyệt cho thấy `@import` đặt sai chỗ đã bị bỏ qua.

## Chọn bản

Chọn **`ban-link`** vì:

1. Tải đúng Merriweather và Source Sans 3 như câu lạc bộ yêu cầu, với 6 tệp phông trong mỗi lượt, ít hơn 3 tệp so với `ban-moi-kieu`.
2. Trong cả hai lượt Slow 4G, CSS Google bắt đầu tải trước khi `style.css` hoàn tất; ngược lại `ban-import` phải tải và đọc `style.css` trước rồi mới bắt đầu yêu cầu đó. Bản này cũng khai báo `preconnect` tới hai máy chủ Google Fonts.
