# Báo cáo cuối kỳ – Nhóm 10 (KAN-30)

| File | Nội dung |
|---|---|
| `Nhom10-BaoCao-QuanLyNhaHang.pdf` | Báo cáo đồ án theo mẫu CMP101, 5 chương, 59 trang A4 (bản nộp) |
| `Nhom10-BaoCao-QuanLyNhaHang.docx` | Bản Word để chỉnh sửa |
| `Nhom10-ThuyetTrinh-QuanLyNhaHang.pptx` | Slide thuyết trình, 25 slide, có ghi chú lời nói |

## Sinh lại từ mã nguồn (`nguon/`)

Cần Python 3 (`pip install python-docx python-pptx pillow`) và Microsoft Word, PowerPoint trên Windows.

```powershell
cd docs\bao-cao\nguon
python ve_so_do.py                                   # ve lai so do vao anh\
python ve_so_do_moi.py                               # DFD, C4, luu do, wireframe
python tao_bao_cao.py "$PWD\BaoCao_tho.docx"         # sinh Word tho
powershell -ExecutionPolicy Bypass -File xuat_word_pdf.ps1 -Src "$PWD\BaoCao_tho.docx" -Docx "$PWD\BaoCao.docx" -Pdf "$PWD\BaoCao.pdf"
python tao_slide.py "$PWD\ThuyetTrinh.pptx"
```

`chup_anh.js` chụp lại ảnh giao diện bằng Chrome (cần Node và `npm install puppeteer-core`, app đang chạy ở cổng 5173 và có dữ liệu mẫu).

`xuat_word_pdf.ps1` mở Word để cập nhật mục lục, danh mục hình/bảng, số trang rồi xuất PDF/A khổ A4.
