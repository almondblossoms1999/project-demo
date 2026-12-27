# Rules cho AI trong project "Chia tiền nhóm đi chơi"

Project 6 tuần: sản phẩm giúp nhóm bạn bè ghi chi tiêu lúc phát sinh, chia tiền minh bạch và chốt nợ một lần. Đọc `README.md` trước để nắm sản phẩm và cấu trúc folder.

## Nguyên tắc chung

- Viết bằng tiếng Việt, ngắn gọn, dùng từ đơn giản. Giữ nguyên thuật ngữ tiếng Anh của khoá học (persona, journey map, insight, user flow...).
- Không bịa dữ liệu, trích dẫn hay lời người dùng. Điều chưa kiểm chứng ghi `[to confirm]`.
- Chỉ sửa file trong folder mà tác vụ yêu cầu. Không tự ý sửa file của tuần khác; nếu thấy mâu thuẫn, nêu ra để người dùng quyết.
- Không ghi đè nội dung người dùng đã viết. Cần sửa thì đề xuất hoặc chỉ sửa đúng đoạn được yêu cầu.
- Giữ tên file và cấu trúc folder hiện có. Muốn thêm hoặc đổi tên thì hỏi trước.

## Rules theo folder

**`00-foundation/`**
- `product-draft.md` và `data-rules.md` là điểm gốc. Mọi folder sau phải nhất quán với hai file này; nếu quyết định mới đổi hướng, cập nhật lại hai file này.
- `data-rules.md` viết bằng lời của người dùng. AI chỉ gợi ý, không viết thay bản cuối.

**`01-discover/`**
- Mỗi người phỏng vấn một file `interviews/transcripts/P01-notes.md`, `P02-notes.md`... Mã `P01` là source ID, không đổi sau khi đã dùng.
- Ghi chú phỏng vấn giữ lời người nói, ghi về những lần đã xảy ra. Không diễn giải trong file này.
- Mỗi dòng trong `insights.md` phải có cột Source ID. Insight không có nguồn thì không ghi.
- Câu hỏi nghiên cứu lấy từ mục 4 của context; câu hỏi phỏng vấn hỏi về chuyện đã xảy ra, không hỏi ý kiến chung chung.

**`02-research/`**
- Persona, journey map, opportunity chỉ dựa trên insight đã có source ID. Không thêm chi tiết không có trong phỏng vấn.
- Journey map đi từ lúc ứng tiền đến lúc chốt tiền.
- `problem-brief.md` phải trỏ ngược về `01-discover/insights.md`.

**`03-explore/`**
- Mỗi opportunity có ít nhất ba solution. Hai concept phải khác nhau về giả định, không chỉ khác giao diện.
- `decision.md` nêu rõ lý do chọn và lý do bỏ concept còn lại, kèm source ID khi có.
- `user-flow.md` giới hạn 5 đến 7 màn hình.

**`04-prototype/`**
- `design-system.md` và `rules.md` viết trước khi dựng `app/`. Code chỉ dùng màu, chữ, khoảng cách đã định nghĩa ở đó.
- `app/` là HTML, CSS, JS thuần, chạy được bằng cách mở `index.html`, không cần build. Dữ liệu mẫu là dữ liệu giả, ghi rõ là giả.
- Prototype chỉ làm flow đã chọn ở `03-explore/user-flow.md`.

**`05-test/`**
- Mỗi buổi test một file `sessions/T01-notes.md`, `T02-notes.md`... (source ID của tuần 6).
- Mỗi dòng trong `findings.md` ghi rõ vấn đề thuộc layer nào (nội dung, flow hay giao diện) và đã sửa chưa. Sửa đúng layer, không sửa lan.
- Mọi thay đổi sau test ghi vào `changelog.md`.

**`handoff/`**
- Chỉ chứa bản cuối, tổng hợp từ các folder trước. Không viết thông tin mới ở đây mà chưa có ở nguồn.
- Người đọc là người triển khai, chưa biết gì về project: giải thích đủ, tránh viết tắt.

## Quyền riêng tư

- Ghi chú phỏng vấn và test dùng mã (P01, T01), không ghi tên thật, số điện thoại hay thông tin nhận diện.
- Dữ liệu mẫu trong prototype không dùng tên hay số tiền của người thật.
- Mọi tính năng đề xuất phải tuân theo `00-foundation/data-rules.md` (mỗi người chỉ thấy phần của mình).

## Quy ước đặt tên

- Tên file và folder viết thường, nối bằng dấu gạch ngang. Ngoại lệ: source ID (`P01`, `T01`) và tên concept (`concept-A.md`).
- Ghi chú phương pháp: luôn ghi ngày và ai làm khi thêm tài liệu mới ở đầu file.

## Khi làm việc với người dùng

- Trước khi viết file mới, đọc `README.md` và các file liên quan ở folder trước.
- Cuối mỗi tác vụ, nói file nào đã đổi và còn mục nào `[to confirm]`.
