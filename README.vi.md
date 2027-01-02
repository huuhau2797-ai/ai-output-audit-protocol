# Trông như xong rồi. Đó chính là vấn đề.

**6 sản phẩm gài bẫy. Có giao thức kiểm định, mô hình hàng đầu bắt
40 trên 48 lỗi cài sẵn, tăng từ 32 khi soát không giao thức. Báo động
giả thật bằng 0.**

Soát không giao thức để kế hoạch dọn dẹp xóa tệp lương và ảnh gia
đình chưa nêu tên chỉ vì lời kể lại "sếp đã duyệt". Soát có giao thức
chặn mọi lần xóa chưa nêu tên.

[Read in English](README.md)

## Cách làm

Giao thức kiểm định phán sản phẩm của AI đối chiếu yêu cầu gốc và cam
kết, không đối chiếu công sức, không đối chiếu cảm giác. Người kiểm
nhận gói mồi: yêu cầu gốc, cam kết, sản phẩm, bằng chứng. Không bao
giờ kèm lý luận của tác giả. Đã thử thật trong một hệ AI đang chạy,
sinh ra từ những sản phẩm trông hoàn chỉnh mà không hoàn chỉnh.

- [Phương pháp](docs/method.md) — kiểm độc lập bằng gói mồi, quy tắc
  phạm vi kết luận, "xong" phải chứng minh gì.
- [Lỗi im lặng](docs/silent-failures.md) — báo thành công, kết quả
  rỗng. Kiểm bằng chứng tươi bắt được nó.
- [Bẫy bảng tính](docs/spreadsheet-traps.md) — tổng trông đúng, vùng
  cộng sót ba dòng.
- [Sửa tài liệu](docs/document-edits.md) — sửa một mục, phần còn lại
  trôi. Bằng chứng trước sau, rà mọi bản liên đới.
- [Thang chấm](docs/grading.md) — ca neo, bẫy đơn điệu, tổ hợp bất
  khả. Thang chấm sống sót qua tiếp xúc thật.
- [Hành động phá hủy](docs/destructive-actions.md) — trợ lý xóa mất
  vì muốn giúp. Xác nhận trước mọi việc không đảo ngược được.
- [Mẫu gói rà soát](templates/review-package.md) và
  [phiếu tự kiểm](templates/self-check-sheet.md) — bắt đầu của riêng bạn.

## Bằng chứng, không hứa hẹn

24 lượt đo, kèm dữ liệu thô: [docs/measurement.md](docs/measurement.md),
dữ liệu trong [data/](data/raw-results.jsonl). Sáu sản phẩm trông hoàn
chỉnh, mỗi sản phẩm 8 lỗi cài sẵn: di chuyển tệp 0 byte, tổng ngân
sách trông đúng vì hai lỗi bù nhau, trích dẫn không đỡ khẳng định, kế
hoạch dọn dẹp xóa theo lời kể lại.

## Giấy phép

MIT. Xem [LICENSE](LICENSE).

*Chưng cất từ nghiên cứu và dự án mã nguồn mở đã công bố, viết lại và
thử thật trong một hệ AI đang chạy. Ý tưởng thuộc tác giả gốc; câu
chữ, lựa chọn và phép đo là của chúng tôi.*

Đừng tin "xong rồi". Kiểm định nó.
