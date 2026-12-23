# Data rules

> Ngày: 2026-12-19 · Người làm: Claude, theo yêu cầu của Tracey · Nguồn gốc: `00-foundation/data-rules.md`
> **Đây là bản tóm tắt để AI đọc.** Bản gốc là bản nháp của Tuần 1 và cần được Tracey viết lại bằng lời của mình; AI chỉ gợi ý. Nếu hai bản khác nhau, bản gốc đúng. Mọi tính năng đề xuất phải tuân theo các rule này.

## Quy tắc cốt lõi

**Mỗi người chỉ thấy phần của mình.** Không ép ai tiết lộ chi tiêu cá nhân cho cả nhóm.

## Dữ liệu nào được thu thập

- Khoản chi: số tiền, ai trả, trả cho việc gì, thời điểm, những ai tham gia khoản đó.
- Tên hiển thị của từng thành viên (không cần email hay số điện thoại để bắt đầu).
- **Không** thu thập vị trí hay danh bạ.
- **Không** thu thập và lưu giữ thông tin ngân hàng. (Hệ quả: không tạo VietQR từ số tài khoản; chuyển tiền diễn ra bên ngoài sản phẩm.)

## Ai được xem gì

| Loại khoản | Ai thấy |
|---|---|
| Phần của mình (đã ứng, phải trả, nợ hoặc được nhận từ ai) | Chính người đó |
| Khoản chung (phòng, xe, xăng) | Cả nhóm |
| Khoản cá nhân hoặc chỉ một vài người tham gia | Chỉ những người trong khoản đó |
| Tổng để chốt nợ | Người giữ sổ. Có thấy chi tiết khoản cá nhân của người khác không: [to confirm] |

## Ai được sửa hoặc xoá

- Người tạo khoản chi được sửa hoặc xoá khoản của mình.
- Mọi chỉnh sửa để lại dấu vết (ai sửa, sửa gì) để tránh cãi nhau về "lúc trước không phải vậy".

## Lưu bao lâu

Giữ đến khi nhóm chốt xong nợ, sau đó cho người dùng chọn xoá hoặc lưu lại. [to confirm]

## Nguyên tắc chung

- Chỉ giữ dữ liệu cần để chia tiền và chốt nợ.
- Không làm người mời cả bữa phải ngại: khoản được mời không bắt buộc ghi như một khoản nợ.

## Quyền riêng tư khi làm project (từ `CLAUDE.md`)

- Ghi chú phỏng vấn và test dùng mã (P01, T01); không ghi tên thật, số điện thoại hay thông tin nhận diện.
- Dữ liệu mẫu trong prototype là dữ liệu giả, không dùng tên hay số tiền của người thật.
- Repo public: file thô (ghi âm, bản gỡ băng chưa ẩn danh trong `raw/`) và `.env` bị loại khỏi git qua `.gitignore`.

## Cách kiểm tra một đề xuất

Hỏi lần lượt: (1) có thu thập dữ liệu ngoài danh sách trên không? (2) có làm ai thấy phần riêng của người khác không? (3) sửa hoặc xoá có để lại dấu vết không? (4) có buộc ghi nợ cho khoản được mời không? Một câu trả lời "có" ở (1), (2) hoặc (4), hoặc "không" ở (3), nghĩa là đề xuất cần sửa hoặc phải đổi rule trước (và cập nhật `00-foundation/`).
