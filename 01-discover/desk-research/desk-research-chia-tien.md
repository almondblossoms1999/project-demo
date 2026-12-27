# Desk research: đối thủ và thị trường Việt Nam cho sản phẩm chia tiền

> Ngày: 2026-12-17 · Người làm: AI (Claude), theo yêu cầu của chủ project · Phương pháp: desk research (nghiên cứu thứ cấp)

## 1. Mục đích và câu hỏi

**Quyết định cần hỗ trợ:** chuẩn bị phỏng vấn ở Tuần 2 và chọn hướng khác biệt cho sản phẩm.

**Câu hỏi nghiên cứu:**
1. Người Việt đang có những công cụ nào để chia tiền nhóm?
2. Các công cụ đó chia tiền, thu tiền và cho thành viên xem gì?
3. Họ kiếm tiền hoặc giới hạn bản miễn phí ra sao?
4. Số liệu nào cho thấy bối cảnh thị trường (thanh toán số, du lịch)?
5. Còn khoảng trống nào so với hướng trong `product-draft.md` và `data-rules.md`?

**Phạm vi:** Việt Nam và các app quốc tế người Việt dùng được; số liệu từ 2024 đến 2026. Ngoài phạm vi: ước tính quy mô thị trường theo tiền, phỏng vấn người dùng.

**Cách đọc độ tin cậy:** High = nhiều nguồn uy tín, độc lập · Medium = một nguồn chính thức, hoặc vài nguồn yếu cùng hướng · Low = gián tiếp, cũ hoặc ước tính.

## 2. Tóm tắt

- **Chia tiền đã có sẵn ngay trong chỗ người ta nhắn tin và chuyển tiền.** Zalo có "Chia tiền nhóm" trong group chat [D03]; MoMo [D01, D02] và một số ngân hàng [D04, D05, D06] có quỹ nhóm hoặc chia hóa đơn. (Medium)
- **"Không cần cài app, không cần tài khoản" không còn là điểm khác biệt.** HappyTripNow, Tricount và một dự án mã nguồn mở đã nói họ làm được [D09, D11, D12]. (Medium)
- **Các trang đã đọc không mô tả việc ẩn khoản cá nhân theo từng người.** Một số còn nhấn mạnh mọi thành viên cùng thấy [D01, D05]. Đây có thể là khoảng trống hợp với `data-rules.md`, nhưng chưa kiểm chứng trên app. (Low)
- **Bản miễn phí phổ biến, bên thu phí giới hạn theo số khoản, số người hoặc tính năng.** Splitwise: 4 khoản mỗi ngày [D07]; HappyTripNow: 5 người mỗi chuyến [D11]. (Medium)
- **Chuyển khoản và QR đang tăng mạnh** [D13, D14, D15], nhưng **không tìm thấy số liệu nào về thói quen chia tiền khi đi chơi**. (Số liệu thanh toán: Medium)

## 3. Phát hiện chi tiết

### 3.1 Công cụ hiện có

| Nhóm | Ví dụ | Cách làm |
|---|---|---|
| Trong app chat | Zalo "Chia tiền nhóm" [D03] | Gửi yêu cầu chia tiền trong group chat, trả bằng chuyển khoản |
| Ví điện tử | MoMo Quỹ Nhóm [D01], chia hóa đơn [D02] | Góp quỹ trước, hoặc chia đều sau khi thanh toán |
| Ngân hàng | MyVIB [D04], Cake [D05], Timo [D06] | Quỹ chung hoặc yêu cầu chia tiền |
| App chia tiền quốc tế | Splitwise [D07], Tricount [D09], Settle Up [D10] | Ghi khoản chi, tính ai nợ ai |
| Sản phẩm Việt Nam | TripUp [D08], HappyTripNow [D11], Chia Tiền (mã nguồn mở) [D12] | Ghi chi, rút gọn số lần chuyển; một số tạo VietQR |

**Diễn giải:** có hai mô hình khác nhau. Một là **góp quỹ trước** (MoMo, ngân hàng). Hai là **ứng trước, tính sau** (app chia tiền). Project đang nhắm mô hình thứ hai [I01].

### 3.2 Chia, thu và quyền xem

- **Zalo:** hệ thống tự chia cho các thành viên được chọn; người trả chuyển khoản rồi bấm "Xác nhận đã trả"; người tạo xem được tiến độ [D03]. Bài báo không nói về phí và quyền xem chi tiết. (Medium)
- **MoMo Quỹ Nhóm:** miễn phí; mọi thành viên theo dõi được tiền vào ra quỹ; người tạo phải xác thực danh tính, khuôn mặt và liên kết ngân hàng [D01]. (Medium)
- **MoMo chia hóa đơn:** tự chia đều sau mỗi giao dịch cho nhóm đã chọn [D02]. Bài từ 11/2024, có thể đã cũ. (Low)
- **MyVIB:** tối đa 50 thành viên, miễn phí; nếu bật duyệt chi thì chỉ cần một thành viên duyệt [D04]. **Cake:** giao dịch hiển thị công khai trong app, chủ nhóm xuất được sao kê cho người không dùng Cake [D05]. **Timo:** chỉ dùng được giữa người dùng Timo [D06]. (Medium cho từng tính năng; cả ba là nội dung quảng bá)
- **Chia linh hoạt:** TripUp có 5 kiểu chia cho mỗi khoản (đều, số cụ thể, phần trăm, theo phần, loại người không tham gia) [D08]; Chia Tiền có 3 kiểu [D12]; Splitwise Pro có "itemization" (tách từng mục trong hóa đơn) và quét hóa đơn [D19]. (Medium)
- **VietQR:** HappyTripNow [D11] và Chia Tiền [D12] tạo mã VietQR và không giữ tiền (HappyTripNow) hoặc chỉ tạo mã trên trình duyệt (Chia Tiền). (Medium)

### 3.3 Giá và giới hạn bản miễn phí

| Sản phẩm | Miễn phí | Trả phí | Nguồn | Độ tin cậy |
|---|---|---|---|---|
| Splitwise | 4 khoản chi mỗi ngày | Pro: không giới hạn, không quảng cáo. Giá US khoảng 4,99 USD/tháng hoặc 59,99 USD/năm (nguồn bên thứ ba, các nguồn khác ghi khác) | [D07, D19, D16] | Giới hạn: Medium · Giá: Low |
| Tricount | Trang chủ ghi miễn phí, không quảng cáo, không giới hạn | Không nêu | [D09] | Medium |
| Settle Up | Chưa rõ giới hạn | Có Premium; "Group Premium" trả một lần, không nêu giá | [D10] | Medium |
| HappyTripNow | 1 chuyến đang mở, tối đa 5 người | Pro 262.000đ/năm (10 người); Business 1.309.000đ/năm (500 người) | [D11] | Medium |
| MoMo Quỹ Nhóm, MyVIB | Miễn phí | Không nêu | [D01, D04] | Medium |

### 3.4 Bối cảnh thị trường

| Chỉ số | Giá trị | Kỳ | Nguồn | Độ tin cậy |
|---|---|---|---|---|
| Giao dịch không dùng tiền mặt | Tăng 43,32% số lượng, 24,23% giá trị | 9 tháng 2025 so cùng kỳ 2024 | [D13, D14] (cùng dẫn NHNN) | Medium |
| Giao dịch qua QR | Tăng 61,63% số lượng, 150,67% giá trị | 9 tháng 2025 | [D13, D14] | Medium |
| Chuyển tiền qua VietQR | 3,6 tỷ giao dịch (tăng 52%), 9,2 triệu tỷ đồng (tăng 85%) | 10 tháng 2025 | [D13] | Medium |
| Giao dịch không dùng tiền mặt | Hơn 21 tỷ giao dịch; tăng 34,56% số lượng, 13,26% giá trị | 8 tháng 2026 | [D15] | Medium |
| Giao dịch qua QR | 311 triệu giao dịch (tăng 6,66% số lượng, 25,85% giá trị) | 8 tháng 2026 | [D15] | Low (không nêu kỳ so sánh) |
| Khách du lịch nội địa | Khoảng 135,5 triệu lượt | Cả năm 2025 | [D17] | Medium |

Lưu ý:
- Số QR năm 2026 [D15] và số chuyển tiền VietQR năm 2025 [D13] **đo hai thứ khác nhau**, không so trực tiếp được. [to confirm]
- "Lượt khách" không phải số người, và không cho biết bao nhiêu chuyến đi theo nhóm bạn.
- Một bài khác trước khi hết năm dự báo 140 triệu lượt khách nội địa [D18]; số 135,5 triệu công bố sau [D17].

## 4. Đối thủ

| Tên | Loại | Tính năng chính | Mô hình giá | Điểm mạnh (diễn giải) | Điểm yếu (diễn giải) | Nguồn |
|---|---|---|---|---|---|---|
| Zalo Chia tiền nhóm | Trong app chat | Chia, gửi yêu cầu, theo dõi ai đã trả | Không nêu | Ở ngay group chat | Bài báo chỉ mô tả chia một số tiền, không thấy sổ chi cả chuyến [to confirm] | D03 |
| MoMo | Ví điện tử | Quỹ Nhóm, chia hóa đơn | Miễn phí (quỹ) | Trả và thu trong một app | Người tạo quỹ phải xác thực và liên kết ngân hàng | D01, D02 |
| MyVIB / Cake / Timo | Ngân hàng | Quỹ chung, chia tiền | MyVIB miễn phí | Gắn với tài khoản tiền thật | Có thể cần cùng dùng một ngân hàng (Timo chắc chắn) | D04, D05, D06 |
| Splitwise | App quốc tế | Sổ nợ, tách mục, đổi tiền (Pro) | Freemium | Nhiều tính năng | Giới hạn 4 khoản/ngày dễ vướng khi đi du lịch | D07, D19 |
| Tricount | App quốc tế | Sổ chi nhóm, offline, thử không cần đăng ký | Miễn phí | Ít rào cản | Trang không nói về tiếng Việt, VND, VietQR | D09 |
| Settle Up | App quốc tế | Sổ chi nhóm, tỷ giá tự động | Freemium | Nhập được nhóm từ Splitwise | Trang không nói về VietQR | D10 |
| TripUp | Việt Nam | 5 kiểu chia, quét hóa đơn, lịch trình | Tải miễn phí | Chia linh hoạt | Trang không nhắc VietQR | D08 |
| HappyTripNow | Web Việt Nam | Lịch trình, bình chọn, chia tiền, VietQR | Freemium | Không cần cài | Miễn phí chỉ 5 người, thấp hơn nhóm 4 đến 8 người [I01] | D11 |
| Chia Tiền | Mã nguồn mở | Chia, rút gọn chuyển khoản, VietQR | Miễn phí | Không tài khoản, dữ liệu ở máy | Ai có link đều mở được bản sao và sửa | D12 |

Chưa có điểm sao, số lượt tải hay phàn nàn của người dùng: các trang App Store và Google Play không đọc được trong lần này.

### 4.1 Bảng tính năng Có / Không

> Bổ sung ngày 2026-12-17 · AI (Claude). **Có** = trang nguồn nói có · **Không** = trang nguồn nói rõ là không, hoặc yêu cầu ngược lại · **?** = trang đã đọc không nhắc tới (không có nghĩa là không có). Chưa dùng thử app nào.

| Tính năng | Splitwise [D07, D19, D20] | Tricount [D09, D21] | Settle Up [D10, D22] | TripUp [D08, D23] | HappyTripNow [D11] | Chia Tiền [D12] | MoMo Quỹ Nhóm [D01] | Zalo [D03] |
|---|---|---|---|---|---|---|---|---|
| **Ghi và chia** | | | | | | | | |
| Sổ nhiều khoản chi, ghi ai trả | Có | Có | Có | Có | Có | Có | ? | ? |
| Chia không đều | Có | Có | Có (theo phần) | Có | ? | Có | ? | ? |
| Chia theo từng món trên hóa đơn | Có (Pro) | ? | ? | ? | ? | ? | ? | ? |
| Quét hóa đơn | Có (Pro) | ? | ? | Có (quét số tiền) | ? | ? | ? | ? |
| Nhiều loại tiền | Có (đổi tiền: Pro) | Có | Có | ? | Có (VND, USD; loại khác: Pro) | ? | ? | ? |
| **Chốt và thu tiền** | | | | | | | | |
| Rút gọn số lần chuyển | Có | Có | Có | Có | Có | Có | ? | ? |
| Theo dõi ai đã trả | Có | Có | Có | Có | Có | Có | Có (ai góp, chi gì) | Có |
| Nhắc nợ / nhắc góp | ? | ? | ? | ? | Có (Pro, email) | ? | Có (nhắc góp) | ? |
| Tạo VietQR | ? | ? | ? | ? | Có | Có (\*) | ? | ? |
| Trả tiền ngay trong sản phẩm | Có (\*\*) | ? | ? | ? | Không | ? | Có | ? (chuyển qua app ngân hàng) |
| Góp quỹ trước | ? | ? | ? | ? | Không | ? | Có | ? |
| **Rào cản sử dụng** | | | | | | | | |
| Dùng trên web, không cài | Có | ? | Có | Chỉ máy tính chia thử | Có | Có | Không | ? |
| Không cần tài khoản (cả người được mời) | ? | ? (chỉ ghi "thử" không cần đăng ký) | ? | ? (máy tính chia không cần) | ? | Có | Không (người tạo phải xác thực) | ? |
| Dùng offline | Có | Có | ? | ? | ? | Có | ? | ? |
| **Riêng tư** | | | | | | | | |
| Ẩn khoản riêng theo từng người | ? | ? | ? | ? | ? | ? | ? (mọi thành viên thấy dòng tiền quỹ) | ? |

(\*) Chỉ tạo được khi số tài khoản người nhận đã lưu trên đúng máy đó.
(\*\*) Splitwise Pay: mới thấy tiêu đề bài trợ giúp [D24], chưa đọc nội dung; có dùng được ở Việt Nam hay không [to confirm].

**Ngân hàng** (ít thông tin hơn nên để bảng riêng):

| Tính năng | MyVIB [D04] | Cake [D05] | Timo [D06] |
|---|---|---|---|
| Kiểu | Quỹ góp trước | Quỹ góp trước | Gửi yêu cầu chia đều |
| Theo dõi giao dịch trong nhóm | ? | Có (hiển thị trong app) | Có (đánh dấu ai đã trả) |
| Mời người ngoài ngân hàng | ? | Chỉ nói gửi được sao kê cho người ngoài | Không (chỉ giữa người dùng Timo) |
| Phí | Miễn phí | ? | ? |

### 4.2 Ưu và nhược của từng approach (diễn giải)

| Approach | Ai đang làm | Pros | Cons |
|---|---|---|---|
| A. Gửi yêu cầu chia tiền ngay trong chat hoặc app ngân hàng | Zalo, Timo | Không phải kéo nhóm sang chỗ mới; chia xong trả được luôn | Hợp với một khoản đơn lẻ; chưa thấy sổ cho cả chuyến [to confirm]; Timo cần cùng ngân hàng |
| B. Quỹ góp trước | MoMo, MyVIB, Cake | Ít phải đòi nợ; tiền vào ra minh bạch | Phải góp trước và chọn người giữ; khoản phát sinh ngoài quỹ vẫn phải tính riêng; minh bạch cả nhóm có thể ngược với nhu cầu riêng tư |
| C. Sổ nợ, tính sau (app chuyên dụng) | Splitwise, Tricount, Settle Up | Hợp với nhiều người cùng ứng; rút gọn số lần chuyển; dùng được nhiều loại tiền | Phải thuyết phục cả nhóm dùng thêm một app; trang đã đọc không nói có VietQR; bản miễn phí của Splitwise có giới hạn |
| D. Công cụ nhẹ, làm cho người Việt | TripUp, HappyTripNow, Chia Tiền | Mở web hoặc link là thử được; nói tiếng Việt; hai sản phẩm có VietQR | Sản phẩm nhỏ, chưa có số liệu người dùng; HappyTripNow miễn phí chỉ 5 người; Chia Tiền để dữ liệu trên máy nên không đồng bộ như app có tài khoản |

### 4.3 Vì sao họ chọn approach đó (giả thuyết)

*Không nguồn nào cho biết lý do thật của các công ty. Đây là suy đoán từ cách sản phẩm được thiết kế, độ tin cậy Low.*

| # | Giả thuyết | Dấu hiệu quan sát được | Cách kiểm chứng |
|---|---|---|---|
| H1 | Zalo đặt chia tiền trong group chat vì nhóm và cuộc nói chuyện về tiền đã nằm sẵn ở đó; tính năng giữ người dùng ở lại Zalo | Thao tác ngay trong group chat [D03] | Hỏi P01, P02...: lần gần nhất đòi tiền, nhắn ở đâu |
| H2 | Ví và ngân hàng chọn quỹ vì tiền nằm trong hệ thống của họ và mỗi quỹ kéo thêm người mở tài khoản | Người tạo quỹ MoMo phải liên kết ngân hàng [D01]; MyVIB miễn phí, mời qua link/QR [D04] | Tìm công bố của công ty về mục tiêu tính năng |
| H3 | Splitwise giới hạn số khoản mỗi ngày để người dùng nhiều (đang đi du lịch) trả phí | 4 khoản/ngày, Pro bỏ giới hạn [D07] | Đọc công bố của Splitwise; hỏi người đã gặp giới hạn |
| H4 | Tricount miễn phí vì là cửa vào cho dịch vụ ngân hàng bunq | Trang Tricount giới thiệu thẻ bunq [D09] | Tìm thông báo của bunq về Tricount |
| H5 | Settle Up bán Premium cho cả nhóm, trả một lần, vì nhóm đi chơi ngắn ngày ngại thuê bao | "Group Premium" trả một lần [D10] | Hỏi trong phỏng vấn: ai trong nhóm sẵn lòng trả tiền |
| H6 | TripUp và HappyTripNow gộp lịch trình với chia tiền để có lý do mở app trước và trong chuyến, không chỉ lúc tính nợ | Cả hai có lịch trình [D11, D23] | Hỏi người dùng mở công cụ lúc nào |
| H7 | HappyTripNow không giữ tiền để khỏi phải làm trung gian thanh toán (cần giấy phép, rủi ro) | Trang nói không giữ, không trung gian tiền [D11] | Tìm hiểu quy định trung gian thanh toán |
| H8 | Chia Tiền không cần tài khoản, lưu trên máy để không tốn server và ít rủi ro dữ liệu | Dữ liệu ở trình duyệt, mã nguồn mở [D12] | Đọc thêm phần mô tả thiết kế trong repo |

### 4.4 Giống và khác

**Giống nhau:**
- Cả sáu sản phẩm ghi sổ (Splitwise, Tricount, Settle Up, TripUp, HappyTripNow, Chia Tiền) đều nói có: ghi ai trả, tính ai nợ ai và rút gọn số lần chuyển. Đây là mức tối thiểu, không phải điểm khác biệt.
- Đều có cách theo dõi ai đã trả hoặc đã góp.
- Không trang nào đã đọc mô tả việc ẩn khoản riêng theo từng người.

**Khác nhau:**

| Trục | Một phía | Phía kia |
|---|---|---|
| Lúc đưa tiền | Góp trước (MoMo, MyVIB, Cake) | Ứng trước, tính sau (app sổ nợ) |
| Ai giữ tiền | Sản phẩm giữ tiền (quỹ) | Chỉ ghi và tính (HappyTripNow nói rõ) |
| Nơi dùng | Trong app sẵn có (Zalo, ví, ngân hàng) | App hoặc web riêng |
| Phạm vi | Chỉ chia tiền (Splitwise, Tricount, Settle Up) | Kèm lịch trình (TripUp, HappyTripNow) |
| Cách thu phí | Giới hạn số khoản (Splitwise) hoặc số người (HappyTripNow) | Miễn phí (Tricount, Chia Tiền) |
| Thanh toán kiểu Việt Nam | VietQR (HappyTripNow, Chia Tiền) | Không nhắc tới (các app còn lại) |

**Diễn giải cho project:** khoảng trống đáng kiểm tra nhất là **sổ tính sau, mỗi người chỉ thấy phần của mình** [I02]. Cần phỏng vấn để biết người dùng có thật sự cần điều đó, vì có thể không đối thủ nào làm do ít người cần.

## 5. Ý nghĩa cho quyết định

*Phần này là diễn giải, chưa phải kết luận.*

- **Đối thủ lớn nhất có thể là thói quen dùng Zalo và chuyển khoản**, không phải một app chia tiền.
- **Hướng khác biệt đáng thử:** (a) mỗi người chỉ thấy phần của mình [I02]; (b) ghi nhanh cả chuyến và chốt một lần [I01]; (c) chia theo món mà không phải trả phí.
- **Giả định bị thách thức:** `product-draft.md` giả định người ta sẵn lòng dùng chung một công cụ nếu không phải cài app hay tạo tài khoản [I01]. Nhiều nơi đã đáp ứng điều kiện này, nên cần hỏi vì sao người ta vẫn không dùng (nếu đúng là không dùng).
- **VietQR (đã quyết ngày 2026-12-17):** chủ project quyết định không được thu thập và lưu giữ thông tin ngân hàng [I02]. Vì vậy sản phẩm không tạo VietQR từ số tài khoản; việc chuyển tiền diễn ra bên ngoài sản phẩm.

## 6. Khoảng trống và câu hỏi cho primary research

**Chưa biết:**
- [to confirm] Tỷ lệ nhóm bạn Việt Nam đang dùng công cụ chia tiền. Cách kiểm chứng: phỏng vấn, sau đó khảo sát ngắn.
- [to confirm] Zalo và MoMo có giữ sổ chi cả chuyến, chia theo món, ẩn khoản riêng không. Cách kiểm chứng: tự dùng thử với một nhóm giả.
- [to confirm] Đánh giá và phàn nàn trên App Store, Google Play. Cách kiểm chứng: đọc trực tiếp trên điện thoại.
- [to confirm] Giới hạn của MoMo Quỹ Nhóm: trang chính thức ghi tạo đến 10 quỹ, kết quả tìm kiếm lại nêu số khác.
- [to confirm] Chitipay, HDBank, PVcomBank, Share Money cũng có tính năng liên quan theo kết quả tìm kiếm, nhưng chưa mở được hoặc chưa mở nên chưa đưa vào bảng.

**Câu hỏi phỏng vấn (hỏi chuyện đã xảy ra):**
1. Chuyến đi gần nhất, bạn và nhóm ghi lại ai trả gì bằng cách nào? Kể từng bước.
2. Lần cuối chốt tiền, mất bao lâu và ai phải nhắc ai?
3. Bạn đã từng thử tính năng chia tiền của Zalo, MoMo, ngân hàng hay app nào chưa? Lần đó thế nào, vì sao dùng tiếp hoặc bỏ?
4. Có lần nào bạn không muốn người khác thấy một khoản chi không? Lúc đó bạn làm gì?
5. Chuyến gần nhất có bữa nào mỗi người gọi một kiểu? Lúc đó chia ra sao?

## 7. Nguồn

Tất cả mở ngày 2026-12-17.

| ID | Tiêu đề | Đơn vị | Ngày đăng | Loại | URL / đường dẫn |
|---|---|---|---|---|---|
| D01 | Quỹ Nhóm MoMo | MoMo | không ghi | Trang công ty | https://www.momo.vn/quy-nhom |
| D02 | Một thập kỷ MoMo... | Zing News | 2024-11-04 | Báo chí | https://lifestyle.zingnews.vn/mot-thap-ky-momo-tro-thanh-tro-thu-dac-luc-cua-nguoi-viet-post1508520.html |
| D03 | Thay đổi mới trên Zalo dịp Tết | CafeF | 2026-02-05 | Báo chí | https://cafef.vn/thay-doi-moi-tren-zalo-dip-tet-ma-nguoi-dung-khong-nen-bo-qua-18826020513370506.chn |
| D04 | MyVIB thêm phương án chia quỹ... | MarketTimes | 2026-11-01 | Báo chí (quảng bá) | https://markettimes.vn/myvib-them-phuong-an-chia-quy-thanh-toan-truc-tuyen-va-chia-se-dac-quyen-san-bay-133758.html |
| D05 | Ra mắt "Quỹ chung" | Nhịp Cầu Đầu Tư | 2025-05-07 | Bài quảng bá | https://m.nhipcaudautu.vn/quang-ba-san-pham-dich-vu/ra-mat-quy-chung-quan-ly-chi-tieu-nhom-3362322/ |
| D06 | Top 5 app chia tiền nhóm | Timo | không ghi | Blog công ty | https://timo.vn/blogs/app-chia-tien-nhom/ |
| D07 | What is Splitwise Pro? | Splitwise Help Center | không ghi | Trang công ty | https://kb.splitwise.com/pro/what-is-splitwise-pro |
| D08 | Chia tiền du lịch nhóm | TripUp | không ghi | Trang công ty | https://tripup.life/chia-tien-du-lich-nhom |
| D09 | tricount | Tricount | 2026-12-16 | Trang công ty | https://tricount.com |
| D10 | Settle Up, Tips | Settle Up | không ghi | Trang công ty | https://settleup.io/tips |
| D11 | HappyTripNow | HappyTripNow | 2026 (chỉ ghi năm) | Trang công ty | https://happytripnow.com/ |
| D12 | chiatien | GitHub changvn2002 | không ghi | Mã nguồn mở | https://github.com/changvn2002/chiatien |
| D13 | Thanh toán QR bùng nổ... | Báo Chính phủ | 2025-11-19 | Báo chí, dẫn NHNN | https://baochinhphu.vn/thanh-toan-qr-bung-no-va-yeu-cau-chuan-hoa-toan-dien-10225111919305399.htm |
| D14 | Thanh toán không tiền mặt tăng trưởng ấn tượng | Nhân Dân | 2025-10-29 | Báo chí, dẫn NHNN | https://nhandan.vn/thanh-toan-khong-tien-mat-tang-truong-an-tuong-post919000.html |
| D15 | Việt Nam đã đạt được bước tiến rõ nét... | VnEconomy | 2026-09-26 | Báo chí, dẫn NHNN | https://vneconomy.vn/viet-nam-da-dat-duoc-buoc-tien-ro-net-ve-thanh-toan-khong-dung-tien-mat.htm |
| D16 | Splitwise daily limit | implements.app | 2026-10-05 | Blog bên thứ ba | https://implements.app/guides/splitwise-daily-limit |
| D17 | Kết quả 2025... 40.000 doanh nghiệp du lịch | VnEconomy | 2026-01-12 | Báo chí | https://vneconomy.vn/ket-qua-2025-co-su-dong-gop-cua-40000-doanh-nghiep-du-lich.htm |
| D18 | 2025 là năm bản lề của du lịch Việt | VnEconomy | 2025-12-25 | Báo chí | https://vneconomy.vn/2025-la-nam-ban-le-cua-du-lich-viet.htm |
| D19 | Splitwise Pro | Splitwise | không ghi | Trang công ty | https://www.splitwise.com/pro |
| D20 | Splitwise, trang chủ | Splitwise | không ghi | Trang công ty | https://www.splitwise.com/ |
| D21 | Payment requests | Tricount | không ghi | Trang công ty | https://tricount.com/features/payment-requests |
| D22 | Settle Up, trang chủ | Settle Up | không ghi | Trang công ty | https://settleup.io/ |
| D23 | TripUp, trang chủ | TripUp | không ghi | Trang công ty | https://tripup.life/ |
| D24 | Splitwise Pay (chỉ đọc tiêu đề) | Splitwise Help Center | không ghi | Trang công ty | https://kb.splitwise.com/splitwise-pay |
| I01 | product-draft.md | Nội bộ | Tuần 1 | Nội bộ | 00-foundation/product-draft.md |
| I02 | data-rules.md | Nội bộ | Tuần 1 | Nội bộ | 00-foundation/data-rules.md |
