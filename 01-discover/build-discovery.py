#!/usr/bin/env python3
"""Dựng 01-discover/discovery-phase.html từ báo cáo desk research và các file .md.

Ngày: 2026-12-23 · Người làm: Claude, theo yêu cầu của Tracey.
Chạy: python3 01-discover/build-discovery.py
Không sửa tay file HTML đầu ra; sửa file nguồn rồi chạy lại.
Transcript (interviews/transcripts/) và context/ không được đưa vào.
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REPORT = ROOT / "desk-research" / "desk-research-report.html"
OUT = ROOT / "discovery-phase.html"

# Thứ tự hiển thị. File .md mới sẽ tự được thêm vào sau danh sách này.
ORDER = ["assumption-map.md", "research-questions.md", "scope.md",
         "interviews/interview-plan.md", "insights.md"]
SKIP = {"desk-research/desk-research-chia-tien.md"}  # bản cũ, đã có trong báo cáo


def inline(text):
    codes = []

    def keep(m):
        codes.append(f"<code>{m.group(1)}</code>")
        return f"\0{len(codes) - 1}\0"

    text = html.escape(text, quote=False)
    text = re.sub(r"`([^`]+)`", keep, text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"\[([^\]]+)\]\((https?://[^)\s\"]+)\)", r'<a href="\2">\1</a>', text)
    text = re.sub(r"\[([^\]]+)\]\((?!https?:)[^)]+\)", r"\1", text)
    return re.sub(r"\0(\d+)\0", lambda m: codes[int(m.group(1))], text)


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def convert(md, slug):
    """Trả về (html, mục lục). Đủ cho heading, bảng, danh sách, trích dẫn, đoạn văn."""
    out, nav, lines = [], [], md.splitlines()
    i, count = 0, 0
    block = re.compile(r"^(#{1,4}\s|\||>|\s*([-*]|\d+\.)\s)")
    while i < len(lines):
        line = lines[i]
        if not line.strip() or line.strip() == "---":
            i += 1
        elif m := re.match(r"^(#{1,4})\s+(.*)", line):
            level = len(m.group(1)) + 1
            count += 1
            anchor = f"{slug}-{count}"
            out.append(f'<h{level} id="{anchor}">{inline(m.group(2))}</h{level}>')
            if level <= 3:
                nav.append(f'<a class="l{level}" href="#{anchor}">{html.escape(m.group(2))}</a>')
            i += 1
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append(cells(lines[i]))
                i += 1
            head, body = rows[0], rows[2:]
            table = "<tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr>"
            for r in body:
                table += "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>"
            out.append(f'<div class="scroll"><table>{table}</table></div>')
        elif line.startswith(">"):
            quote = []
            while i < len(lines) and lines[i].startswith(">"):
                quote.append(inline(lines[i].lstrip("> ")))
                i += 1
            out.append('<div class="noteblock"><p>' + "<br>".join(quote) + "</p></div>")
        elif m := re.match(r"^\s*([-*]|\d+\.)\s+", line):
            tag = "ol" if m.group(1)[0].isdigit() else "ul"
            items = []
            while i < len(lines) and (m := re.match(r"^\s*([-*]|\d+\.)\s+(.*)", lines[i])):
                items.append(f"<li>{inline(m.group(2))}</li>")
                i += 1
            out.append(f"<{tag}>{''.join(items)}</{tag}>")
        else:
            para = [inline(line)]
            i += 1
            while i < len(lines) and lines[i].strip() and not block.match(lines[i]):
                para.append(inline(lines[i]))
                i += 1
            out.append("<p>" + "<br>".join(para) + "</p>")
    return "\n".join(out), nav


def sources():
    found = [*ROOT.glob("*.md"), *ROOT.glob("interviews/*.md"), *ROOT.glob("desk-research/*.md")]
    rel = {p.relative_to(ROOT).as_posix() for p in found} - SKIP
    return sorted(rel, key=lambda r: (ORDER.index(r) if r in ORDER else len(ORDER), r))


def main():
    page = REPORT.read_text(encoding="utf-8")
    body, nav = [], []
    for rel in sources():
        md = (ROOT / rel).read_text(encoding="utf-8")
        # bỏ qua file mới chỉ có tiêu đề
        if not any(l.strip() and not l.startswith("#") for l in md.splitlines()):
            continue
        part, links = convert(md, re.sub(r"\W+", "-", rel[:-3]))
        if rel.startswith("interviews/"):
            # dài nên thu gọn: giữ tiêu đề, bấm mới mở; mục lục chỉ trỏ tới tiêu đề
            title, rest = part.split("\n", 1)
            part = (f'{title}\n<details class="more"><summary>Bấm để xem</summary>\n'
                    f'{rest}\n</details>')
            links = links[:1]
        body.append(part)
        nav += links

    # chèn trước Appendix (mục lục và nội dung) để nguồn vẫn nằm cuối
    marks = ['<a class="l2" href="#s36">', '<h2 id="s36">']
    for mark, extra in zip(marks, ["".join(nav), "\n".join(body) + "\n"]):
        if page.count(mark) != 1:
            raise SystemExit(f"Không tìm thấy đúng một vị trí chèn: {mark}")
        page = page.replace(mark, extra + mark)
    OUT.write_text(page, encoding="utf-8")
    print(f"Đã tạo {OUT.name} từ: {REPORT.name}, " + ", ".join(sources()))


if __name__ == "__main__":
    main()
