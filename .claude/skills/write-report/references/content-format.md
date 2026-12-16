# Content format

```markdown
# Report title
> tab: Desk research
> lang: vi
> owner: Tracey Chu
> updated: 2026-12-17

## 1. Overview
### Summary
- **Key point.** One or two sentences. (Medium) [D01, D02]

> [!key] One takeaway the reader must not miss.

### Goals
- What this report helps decide.

## 2. Details
### 2.1 Sub-question
- Finding with its evidence [D01]

| Feature | A [D01] | B [D02] |
|---|---|---|
| Something | Có | Không |

<!-- cards -->
| # | Hypothesis | Signal | How to test |
|---|---|---|---|
| H1 | ... | ... [D03] | ... |

## 3. Sum-up
- What it means and what to do next.

## Nguồn
| ID | Title | Publisher | Date | Type | URL or path |
|---|---|---|---|---|---|
| D01 | ... | ... | 2026-01-01 | Press | https://... |
```

What the script does with it:
- A section named "Summary" or "Tóm tắt" is shown as a short plain list; the source IDs in each bullet turn into small link chips.
- A section named "Social insight" is highlighted.
- The script adds emoji to the three main headings, confidence badges and Có / Không cells; add your own emoji to summary bullets.

## Pictures

````markdown
```flow Caption [I01]
Step one
Step two
```

```columns Caption [D01]
Group title | item; item | one-line note
```

```bars Caption, country, period [D02]
Label | 45
Label | 82
```

![Caption](path/to/image.png)
````

`bars` values are percentages (0 to 100). Images are embedded in the file, so keep the originals if you will rebuild.
- `> [!key]` becomes a highlight box; other `>` lines become notes.
- Source IDs (`D01`, `I02`, `P01`) in a bullet, paragraph or table put a "Nguồn" toggle with clickable links right below it.
- A bullet written `headline || explanation [D01]` shows the headline; the explanation and links open on click.
- `>` lines render as a grey italic "Chú thích" block.
- `<!-- product: Name | domain.com -->` … `<!-- /toggle -->` makes a collapsible item with its own heading in the menu.
- `<!-- groups: Group A=3; Group B=2 -->` above a table adds a grouped header row over the columns after the first.
- Longer explanations go between `<!-- toggle: Title -->` and `<!-- /toggle -->`, each on its own line.
- `(High)`, `(Medium)`, `(Low)` become badges; table cells starting with Có / Không / ? are tinted and keep the word.
- `<!-- cards -->` before a table shows each row as a card.
- The section named "Nguồn" or "Sources" holds the source table. Paths that are not URLs are read as relative to the folder the script runs in.
