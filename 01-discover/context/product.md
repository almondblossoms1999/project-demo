# Sản phẩm

> Ngày: 2026-12-19 · Người làm: Claude, theo yêu cầu của Tracey · Nguồn: `README.md`, `00-foundation/product-draft.md`, `01-discover/desk-research/desk-research-chia-tien.md`
> Mọi nhận định ở đây là **giả định của Tuần 1**, chưa qua phỏng vấn.

## Vấn đề

Khi cả nhóm đi chơi chung, mỗi người ứng tiền một ít cho ăn uống, xe, phòng nghỉ, vé. Hiếm khi ai ghi lại. Cuối chuyến, tính ai đã trả gì và ai còn nợ ai thường mất thời gian và dễ gây bất đồng. [to confirm: chưa có phỏng vấn nào xác nhận]

## Sản phẩm

Một cách ghi chi tiêu nhóm ngay lúc phát sinh trong chuyến đi, rồi chia tiền và chốt nợ ở cuối chuyến chỉ bằng một lần chuyển. Hình thức cụ thể (app, tính năng, quy trình) **chưa chốt**; chọn ở Tuần 4 sau khi nghiên cứu. [to confirm]

## Job chính

Khi chuyến đi kết thúc, **người giữ sổ muốn biết ai còn nợ ai bao nhiêu, và chốt tiền một lần**, mà không phải nhắn qua lại nhiều vòng và không gây bất đồng trong nhóm.

## Luồng sử dụng mục tiêu (dự kiến)

Sẽ được kiểm chứng qua phỏng vấn (Tuần 2) và test (Tuần 6).

1. **Ghi nhanh:** có người ứng tiền (ví dụ taxi lúc nửa đêm) thì ghi trong vài giây.
2. **Chia đúng:** bữa ăn mỗi người gọi một món thì chia theo món, không ai trả phần của người khác.
3. **Xem phần của mình:** mỗi người thấy mình đã ứng, phải trả, nợ ai, và không thấy phần riêng của người khác.
4. **Chốt nợ:** về đến nhà, người giữ sổ thấy ai nợ ai (đã bù trừ để giảm số lần chuyển) và chốt một lần.

## Ngoài phạm vi (tạm thời)

- Đổi ngoại tệ và tỷ giá theo ngày.
- Tự động chuyển tiền qua ngân hàng hoặc ví điện tử.
- **Tạo VietQR từ số tài khoản:** đã quyết ngày 2026-12-17 là không làm, vì sản phẩm không được thu thập và lưu thông tin ngân hàng. Chuyển tiền diễn ra bên ngoài sản phẩm.
- Nhóm đồng nghiệp và gia đình (đồng nghiệp muốn rõ ràng, gia đình có người mời cả nhóm). Xét sau nếu phỏng vấn cho thấy cần. [to confirm]

## Bối cảnh thị trường (từ desk research ngày 2026-12-17)

Chi tiết và nguồn đầy đủ ở `01-discover/desk-research/desk-research-chia-tien.md`. Độ tin cậy phần lớn là Medium hoặc Low.

- Chia tiền đã có sẵn trong nơi người ta nhắn tin và chuyển tiền: Zalo "Chia tiền nhóm", MoMo (quỹ nhóm, chia hóa đơn), một số ngân hàng (MyVIB, Cake, Timo).
- Có hai mô hình: **góp quỹ trước** (ví, ngân hàng) và **ứng trước, tính sau** (Splitwise, Tricount, Settle Up, TripUp, HappyTripNow, Chia Tiền). Project nhắm mô hình thứ hai.
- "Không cần cài app, không cần tài khoản" **không còn là điểm khác biệt**: một số công cụ đã làm.
- Các trang đã đọc **không mô tả việc ẩn khoản cá nhân theo từng người**. Có thể là khoảng trống hợp với `data-rules.md`, hoặc đơn giản là ít người cần. Chưa kiểm chứng trên app thật. [to confirm]
- Bản miễn phí thường có giới hạn: Splitwise 4 khoản mỗi ngày; HappyTripNow 5 người mỗi chuyến (thấp hơn nhóm 4 đến 8 người).
- Chuyển khoản và QR tăng mạnh ở Việt Nam, nhưng **không có số liệu về thói quen chia tiền khi đi chơi**.
- Đối thủ lớn nhất có thể là thói quen dùng Zalo và chuyển khoản, không phải một app chia tiền. (Diễn giải, chưa kiểm chứng.)

## Hướng khác biệt đáng thử (chưa phải quyết định)

(a) Mỗi người chỉ thấy phần của mình; (b) ghi nhanh cả chuyến và chốt một lần; (c) chia theo món mà không phải trả phí. Chọn hướng nào là việc của Tuần 4, dựa trên insight từ phỏng vấn.
