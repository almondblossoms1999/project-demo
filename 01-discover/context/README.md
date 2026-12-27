# context: đọc file này trước

> Ngày tạo: 2026-12-19 · Người làm: Claude, theo yêu cầu của Tracey
> Tổng hợp từ `README.md`, `CLAUDE.md`, `00-foundation/` và `01-discover/desk-research/desk-research-chia-tien.md`. Folder này **không phải nguồn gốc**: khi có mâu thuẫn, nguồn gốc thắng (xem cột "Nguồn gốc" bên dưới).

## Project này là gì (30 giây)

"Chia tiền nhóm đi chơi" là project 6 tuần của khoá học. Sản phẩm giúp nhóm bạn bè (khoảng 4 đến 8 người) đi chơi vài ngày: **ghi chi tiêu ngay lúc phát sinh, chia tiền minh bạch, chốt nợ một lần ở cuối chuyến**, và mỗi người chỉ thấy phần của mình.

Trạng thái hiện tại: **Tuần 1 xong, đang ở đầu Tuần 2 (discover)**. Chưa có phỏng vấn, chưa có insight, chưa có persona, chưa có design system, chưa có prototype. Hình thức sản phẩm (app, web, tính năng) chưa chốt; dự kiến chốt ở Tuần 4.

## Đọc theo thứ tự

| # | File | Trả lời câu hỏi | Nguồn gốc |
|---|---|---|---|
| 1 | [product.md](product.md) | Sản phẩm là gì, giải quyết việc gì, ngoài phạm vi là gì, thị trường ra sao? | `00-foundation/product-draft.md`, desk research |
| 2 | [users.md](users.md) | Dùng cho ai, hai vai trò khác nhau thế nào? | `00-foundation/product-draft.md` |
| 3 | [data-rules.md](data-rules.md) | Thu thập gì, ai xem gì, ai sửa gì, lưu bao lâu? | `00-foundation/data-rules.md` |
| 4 | [design-system.md](design-system.md) | Màu, chữ, nút là gì? (hiện: chưa có, chỉ ghi ràng buộc) | `04-prototype/design-system.md` (còn trống) |
| 5 | [open-questions.md](open-questions.md) | Điều gì chưa biết, chưa quyết, cần kiểm chứng? | Mọi mục `[to confirm]` |

## Cách dùng khi hỏi hoặc kiểm tra

- **Hỏi AI về project:** nói "đọc `01-discover/context/` trước". AI chỉ trả lời dựa trên folder này và nguồn gốc nó trỏ tới; chỗ không có thì nói "chưa có", không đoán.
- **Kiểm tra một đề xuất** (tính năng, màn hình, câu hỏi phỏng vấn, nội dung insight): đối chiếu với `data-rules.md` (có làm lộ phần riêng của ai không?), `product.md` (có nằm trong phạm vi không?), `users.md` (phục vụ vai trò nào?) và `open-questions.md` (có đang giả định điều chưa kiểm chứng không?).
- **Sau mỗi tuần:** cập nhật folder này theo nguồn gốc mới (insight, persona, quyết định). Đổi hướng thì sửa nguồn gốc trước, rồi cập nhật lại ở đây.

## Quy ước của project (tóm tắt từ `CLAUDE.md`)

- Viết tiếng Việt, ngắn gọn; giữ thuật ngữ tiếng Anh của khoá học (persona, insight, user flow...).
- Không bịa dữ liệu hay lời người dùng. Điều chưa kiểm chứng ghi `[to confirm]`.
- Mọi insight phải có source ID (P01, P02...; test là T01...). Phỏng vấn và test dùng mã, không ghi tên thật.
- Mỗi người chỉ thấy phần của mình (xem `data-rules.md`).
- Chỉ sửa file trong folder được yêu cầu; không ghi đè nội dung người dùng đã viết.

## Ghi chú

- `01-discover/research-questions.md` ghi "Dựa trên mục 4 của context.md", tức dự kiến có một file context có mục 4 về câu hỏi nghiên cứu. Folder này chưa có file như vậy; câu hỏi hiện nằm ở [open-questions.md](open-questions.md). `[to confirm]` có cần tạo `context.md` riêng không.
