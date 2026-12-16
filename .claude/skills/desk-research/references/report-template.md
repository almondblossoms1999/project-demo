# Report template

Format and layout come from the `write-report` skill (see its `references/content-format.md`). This file only lists the sections.

## Sections

This replaces write-report's default three parts. Keep text short; each layer opens with its summary table.

```markdown
## Overview
🎯 **Mục tiêu:** <one sentence that sums up the layer titles, e.g. xác định nhu cầu qua bối cảnh thị trường và phân tích đối thủ>.

- **Bối cảnh thị trường:** <at most two headline figures, each with its period>
- **Phạm vi đối thủ:** <N> sản phẩm
  - Trong nước (<n>): <names>
  - Quốc tế (<n>): <names>

🗓️ **Agenda:**

| Phần | Nội dung |
|---|---|
| 1. Nhu cầu | Thời điểm phát sinh, đối tượng và cách xử lý hiện tại |
| 2. Đối thủ | Tính năng, mô hình giá và giới hạn của từng sản phẩm |
| 3. Sum-up | Nhận định ngắn gọn |

## 1. Nhu cầu
### 1.1 Đánh giá nhu cầu
| Nhu cầu | Xảy ra khi nào | Cho ai | Đang xoay xở bằng gì | Mức độ đau | Độ tin cậy | Nguồn |
|---|---|---|---|---|---|---|
### 1.2 Thị trường
(numbers: table or `bars`; never mix countries, periods or definitions in one chart)
### 1.3 Social insight
(behaviour research, surveys, and public posts; behaviour belongs here)
### 1.4 Giả thuyết
<!-- cards -->
| # | Giả thuyết | Dựa trên |
|---|---|---|

## 2. Đối thủ
### 2.1 Tổng quan
One table, products as columns, grouped by category with `<!-- groups: ... -->` (for example "Chat, ví điện tử và ngân hàng").
| | Product 1 | Product 2 |
|---|---|---|
| Description | launch year if a source states it, plus one standout line | |
| Targeting | | |
| Approach | | |
| Điểm mạnh | | |
### 2.2 Chi tiết từng đối thủ
<!-- product: Product name | domain.com -->
Làm gì và làm thế nào: 2 to 3 short lines.

| Tính năng / giới hạn | Free | Sub |
|---|---|---|

| 👍 Pros | 👎 Cons |
|---|---|

- 💡 Cái hay có thể học: ...
<!-- /toggle -->
(one toggle per product; then the Có / Không / N/A feature table inside `<!-- toggle: So sánh tính năng -->`)
### 2.3 Sum-up đối thủ
| Approach | Sản phẩm | Pros | Cons | Vì sao họ chọn (giả thuyết) |
|---|---|---|---|---|

Then the fit table: the needs and rules from the project brief as rows, approaches as columns, followed by one short line saying which approach fits best, labelled as your assessment.

## 3. Sum-up
- At most 5 short judgements, labelled as interpretation.

## Nguồn
| ID | Title | Publisher | Date | Type | URL or path |
|---|---|---|---|---|---|
```

Rules:
- **Only confirmed content.** A claim without solid support is left out of the report (tell the user in chat). No `[to confirm]` items in the report.
- Hypotheses (need or competitor) carry no High / Medium / Low tag; they come after Social insight.
- A need that rests on weak evidence goes to Giả thuyết, not the need table.
- The "brief" for the fit assessment is whatever the project uses to state its needs and rules (problem brief, product draft, data rules). Say which you used. If there is none, ask the user for the needs, or leave the fit table out.
- Headings are shown in Vietnamese here; write them in the user's language.
- "Cần sub không?" is written only where the source settles it.
- A product with no paid plan on the pages read gets no free/paid table.
