# Chia tiền nhóm đi chơi

Ghi chi tiêu ngay lúc phát sinh, chia tiền minh bạch, chốt nợ một lần ở cuối chuyến.

- Trang live: (điền link sau khi bật GitHub Pages)
- Trạng thái: đang ở Tuần 1 (dựng nền tảng). Sản phẩm chưa có prototype; hình thức cụ thể sẽ chốt ở Tuần 4.

## Sản phẩm là gì

Khi cả nhóm đi chơi chung, mỗi người ứng tiền một ít cho ăn uống, xe, phòng nghỉ và vé nhưng hiếm khi ai ghi lại. Cuối chuyến, việc tính ai đã trả gì và ai còn nợ ai thường mất thời gian và dễ gây bất đồng.

Sản phẩm này giúp nhóm bạn bè (khoảng 4 đến 8 người) giải quyết chuyện đó bằng một cách làm đơn giản, dễ dùng khi đang đi và giữ được sự riêng tư của từng người.

## Dành cho ai

- **Người giữ sổ:** người cuối chuyến phải tính ai nợ ai. Muốn thấy kết quả rõ ràng và chốt tiền một lần.
- **Thành viên:** muốn biết phần mình phải trả mà không lộ chi tiêu cá nhân và không phải xem hết chi tiêu của người khác.

## Mục đích và cách dùng (dự kiến)

Đây là luồng sử dụng mục tiêu, sẽ được kiểm chứng và điều chỉnh qua phỏng vấn ở Tuần 2 và test ở Tuần 6.

1. **Ghi nhanh:** khi có người ứng tiền (ví dụ taxi lúc nửa đêm), ghi khoản đó trong vài giây.
2. **Chia đúng:** với bữa ăn mỗi người gọi một món, chia theo món để không ai trả phần của người khác.
3. **Xem phần của mình:** mỗi người xem được khoản mình đã ứng, mình phải trả và mình nợ ai, không thấy phần riêng của người khác.
4. **Chốt nợ:** về đến nhà, người giữ sổ thấy ai còn nợ ai (đã bù trừ để giảm số lần chuyển) và chốt một lần.

Chưa nằm trong phạm vi: đổi ngoại tệ theo tỷ giá và tự động chuyển tiền qua ngân hàng.

## Cấu trúc folder

Mỗi tuần của khoá học có một folder đánh số. Đọc theo thứ tự từ 00 đến 05 để theo dõi cách sản phẩm hình thành.

| Folder / file | Nội dung |
|---|---|
| `README.md` | File này: giới thiệu sản phẩm và hướng dẫn folder. |
| `CLAUDE.md` | Rules cho AI khi làm việc trong project (ngôn ngữ, cách cite source ID). |
| `index.html` | Trang live của project. |
| `00-foundation/` | Tuần 1. `product-draft.md` (sản phẩm, người dùng, job chính) và `data-rules.md` (dữ liệu nào thu thập, ai được xem gì). |
| `01-discover/` | Tuần 2. Nguyên tắc, research question (kèm business question), ghi chú phỏng vấn (`interviews/transcripts/P01...`) và `insights.md` có source ID. |
| `02-research/` | Tuần 3. Persona, journey map (từ ứng tiền đến chốt tiền), opportunity và problem brief. |
| `03-explore/` | Tuần 4. Các solution, hai concept (`concepts/`), quyết định chọn hướng và user flow 5 đến 7 màn hình. |
| `04-prototype/` | Tuần 5. Design system tối thiểu, rules file cho AI và prototype chạy trên trình duyệt (`app/`). |
| `05-test/` | Tuần 6. Audit, test plan, ghi chú từng buổi test (`sessions/`), findings và changelog. |
| `handoff/` | Gói bàn giao cho người triển khai: overview, flow và màn hình, design system bản cuối, câu hỏi còn mở. |
| `.claude/` | Skill và agent của project (tạo ở Tuần 1, buổi 2). |

## Cách đọc nhanh

- Muốn hiểu sản phẩm: đọc `00-foundation/product-draft.md`, rồi `02-research/problem-brief.md` khi đã có.
- Muốn biết vì sao chọn hướng này: đọc `03-explore/decision.md`, sau đó lần theo source ID về `01-discover/insights.md` và `interviews/`.
- Muốn thử sản phẩm: mở `04-prototype/app/index.html` trên trình duyệt (có từ Tuần 5).
- Người triển khai: bắt đầu từ `handoff/overview.md`.

## Quy ước

- Mọi insight kèm source ID (P01, P02...) để truy ngược về lời người dùng nói.
- Điều chưa kiểm chứng được đánh dấu `[to confirm]`.
- Tên file viết thường, nối bằng dấu gạch ngang.
