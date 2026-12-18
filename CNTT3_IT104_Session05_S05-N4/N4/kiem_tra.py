"""Bài N4 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html, starter/dat-lich.html, starter/css/style.css)
Kiểm thư mục khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_css import BaiKiemCss, DanhSachPhong
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_css.py và cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

PHONG = {"Lexend": [400, 500], "Literata": [700]}
GF = "https://fonts.googleapis.com/css2"
k = BaiKiemCss(__file__, "N4")
k.bo_khung(tieu_de="Tiệm may áo dài Lụa Mây")
k.dong_the()
k.long_nhau()
k.khong_dung_s05()
for trang in (None, "dat-lich.html"):
    ten = trang or "index.html"
    k.nhom(f"Trang {ten}")
    k.google_fonts(PHONG, f"{ten}: thẻ link nhúng đúng Lexend 400, 500 và Literata 700, có hai dòng kết nối trước",
                   trang=trang, preconnect=True)
    k.thu_tu_link(GF, "css/style.css", f"{ten}: dòng nhúng phông đứng trước dòng nối css/style.css", trang=trang)
    k.lien_ket_css(trang=trang)
    k.khong_css_trong_trang(trang=trang)
k.nhom("Tệp css/style.css")
k.co_tep_css()
k.kiem_tep_css(cac_trang=("dat-lich.html",))
k.phong_dung_ma_nhung()
k.phong_co_du_phong()
k.quy_tac("body", {"font-family": DanhSachPhong("Lexend", "sans-serif")}, "Thân trang: 'Lexend', dự phòng Arial, họ chung sans-serif")
k.quy_tac_nhom(["h1", "h2", ".site-name"], {"font-family": DanhSachPhong("Literata", "serif")},
               "Tiêu đề và tên tiệm: 'Literata', dự phòng Georgia, họ chung serif")
k.quy_tac("nav a", {"font-weight": "500"}, "Liên kết điều hướng đậm 500")
k.quy_tac(".price", {"font-weight": "500"}, "Giá may đậm 500")
k.quy_tac("th", {"font-weight": "500"}, "Ô tiêu đề bảng đậm 500 (mặc định của th là 700, tiệm không nhúng Lexend 700)")
k.quy_tac("label", {"font-weight": "500"}, "Nhãn biểu mẫu đậm 500")
k.ket_luan()
