---
name: write-report
description: Turn findings from any task or skill (desk research, interview synthesis, usability test, audit, competitor comparison, analysis) into ONE clean, easy-to-navigate HTML report the user reviews. Use this whenever the user asks for a report, "báo cáo", "file review", "file html", or wants another skill's results written up, even if they only name the other skill. Handles confirmation before writing, links under each insight, highlights and navigation.
---

# Write report

Skill version: 13. Raise it whenever these instructions or the build script change.

Works in any project and for any topic. Where a project has its own rules (`CLAUDE.md`, `README.md`) about folders, language or privacy, follow them.

This skill owns **how a report looks and when it is written**. The skill that did the work (for example `desk-research`) owns **what goes in it**. Use them together.

## Writing style

The reader should get the point by skimming. Be friendly, short and plain.
- **Summary is crisp:** at most 5 bullets, one sentence each (about 20 words), answer first. No long evidence, numbers only if they are the point. Sources show as small link chips. No highlight boxes here.
- **Highlights belong in Details**, on the parts worth a closer look, such as Social insight or a key finding (`> [!key]`). Use few.
- **Emoji are welcome** as signposts (one per summary bullet or heading), never instead of a word: "✅ Có", not "✅" alone.
- **Short everywhere:** short sentences, everyday words, a table or picture instead of a long paragraph, no repeating what another section already says.

## Rules

- **One report = one HTML file.** The calling skill names it; otherwise use `report.html` in the folder of the work. No extra markdown copy. Never write over the project's root `index.html`.
- **Confirm before writing.** (1) Show the outline: purpose, questions, sections. (2) Show the main findings with confidence and what will be left out as unconfirmed. Write or change the file only after the user says yes in chat. If the calling skill already got these yeses, don't ask again.
- **When a skill changes, the report follows.** After editing this skill or the calling skill, list what would change in the existing report, wait for a yes, then rebuild.
- **Only confirmed content goes in the report.** Leave out anything unverified or vague: no `[to confirm]` items, no guesses, no "not clear yet" sentences. Tell the user in chat what was left out. `N/A` in a table is fine.
- **Section icons in the Overview:** 🎯 goals (Mục tiêu), 🗓️ Agenda.
- **Notes** are titled "Chú thích" (English reports: "Notes") so they are easy to find, in grey italic (`>` lines do this automatically; for a collapsible one use `<!-- toggle: Chú thích -->`).
- **Table cells:** write `N/A` when there is no information. Write `Có` / `Không` or `Yes` / `No`; the report shows them as ✅ / ❌ alone (any note in brackets stays).
- **Keep the page clean with toggles.** Source links, the source list and explanations of numbers (method, caveats, what cannot be compared) are closed by default; the reader clicks to open. The headline, the number and the confidence level stay visible.
- **Links sit directly under each insight** (in the report, inside that insight's toggle), in the report and in chat. The Overview is the exception: no links there.
- **Professional tone.** Friendly and plain, but not chatty; emoji sparingly.
- **Header, in this order:** a small pill tab naming the kind of report (for example "Desk research"), then the title without that kind (for example "Chia tiền nhóm tại Việt Nam"), then `Report Owner: <name>` (normal font; `Tracey Chu` unless the user or the project names someone else) and `Last updated: <today>`. No method or version line.
- **Always ask about the title and the pill.** Each time you deliver a report, state the current pill and title and ask the user to confirm them or give new ones.
- **Theme:** clean and modern, white background, with a few accents. Palette: cacao `#603620`, coal `#231f20` (text), golden hour `#f3e4bd`, rust `#b56b37` (accent), moss `#63703d`, meadow `#b5c37c`, mist `#fcf9f2`. Font: Montserrat (supports Vietnamese; loaded from Google Fonts, system font when offline). The build script applies it.
- **Logos:** each product in a competitor detail list shows its logo as a small icon beside the name (`<!-- product: Name | domain -->`); without a domain it shows the first letter.
- **Structure.** A calling skill may define its own layers (desk research does); follow those. Otherwise use these three parts:
  1. **Overview**: summary and goals, unless the calling skill says otherwise (desk research: goals only). Short enough to read in a minute.
  2. **Details**: the evidence. Prefer pictures and tables over paragraphs.
  3. **Sum-up**: what it means and what to do next.
  The source list follows as an unnumbered appendix, so links can be checked.
- **Pictures must be truthful.** Draw charts and diagrams from verified numbers and facts, with their source IDs; never add a figure to make a chart look fuller. Don't put unlike numbers (different country, period or definition) in one chart. Use other people's images or screenshots only when the user supplies them or says to.
- **Easy to scan.** Lead with a short summary of what matters. Keep one idea per bullet, short sections, plain words. Highlight only what is truly important: if everything is highlighted, nothing is.
- Write in the language of the user's request. For a non-Vietnamese report add `> lang: en` so the fixed labels are in English.

## How to build

1. Write the content as markdown in a temporary folder, following `references/content-format.md`.

   `SKILL_DIR` below is the folder that holds this `SKILL.md` (it may be in the project or in the user's home folder); use its real path.
2. Build:
   ```bash
   python3 "SKILL_DIR/scripts/build_report.py" content.md path/to/report.html
   ```
   The script fails if a cited source ID is missing from the source table; fix the content, don't remove the citation.
3. Open the result and check the navigation, tables and links.
4. Tell the user the file path and what to look at first.

To update an existing report, get its content back (it is stored inside the HTML), edit, and rebuild:
```bash
python3 "SKILL_DIR/scripts/build_report.py" --extract path/to/report.html > content.md
```
