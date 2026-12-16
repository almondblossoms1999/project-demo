---
name: desk-research
description: Conduct structured secondary (desk) research — gather, verify and synthesize existing data from credible external sources (reports, statistics, competitor sites, app stores, news, academic papers) and internal sources (project files, past research, notes) into a sourced HTML report (desk-research.html) that the user reviews; nothing is written until the user confirms. Use this skill whenever the user needs a market overview, market size, competitor analysis or competitor scan, industry trends, statistical benchmarks, "what's already out there", existing apps/solutions in a space, background fact-finding, or a literature review before making a strategic decision, writing a brief, or running primary research such as interviews or surveys — even if they don't say "desk research" (e.g. "tìm hiểu thị trường", "đối thủ cạnh tranh", "có app nào làm việc này chưa", "số liệu về..."). Do not use it for analysing the user's own interview notes or test sessions (that is primary research synthesis).
---

# Desk research

Skill version: 13 (2026-12-17). Raise this number whenever the instructions or the report template change.

Desk research answers a question with information that already exists, so the user can decide or plan primary research without guessing. Its value comes from three things: a clear question, sources the user can check, and an honest line between what is known, what is estimated and what is still unknown. A long list of facts with no question and no sources is not useful; a short report that says "here is what we know, here is how sure we are, here is what is still open" is.

## Using it in any project

This skill works in any project and for any topic. It needs the `write-report` skill and tools for web search and page reading. Follow the project's own rules (`CLAUDE.md`, `README.md`) where it has them. The layers below suit product and market research; for another purpose (policy, technology, literature review...) keep the method and source rules, and agree fitting sections at confirmation 1.

## Output and confirmation

Use the `write-report` skill for everything about the report file: format, navigation, links under each insight, confirmation before writing, and rebuilding after a skill changes. This skill only decides what goes in it.

- File: if the project already has this report, update it. Otherwise follow the project's folder conventions, or use `desk-research/desk-research.html` in the working folder. If that file holds a different topic, ask where the new one goes.
- Confirmation 1 (outline) happens before searching; confirmation 2 (findings) happens before writing.

## Research in layers

Work and report in this order, because each layer depends on the one before:
1. **Nhu cầu** (need): market and social view. Is the need real, when does it happen, for whom, how do they cope now?
2. **Đối thủ** (competitors): given that need, which products exist, what they do and how. For every competitor, look for **limits and pricing** (pricing page, help centre, terms), whether a subscription is needed, and compare free with paid. Write "N/A" when the source is silent; never assume a feature is free or unlimited.
3. **Sum-up**: a short judgement.

`references/report-template.md` gives the sections and tables for each layer.

## Workflow

### 1. Frame the question (before searching)

Write down, briefly:
- **Decision or purpose** — what will the user do with this? (choose a direction, size a market, prepare interview questions...)
- **Research questions** — 3 to 6 specific questions. "Thị trường chia tiền nhóm" is a topic; "Các app chia tiền phổ biến ở Việt Nam là gì và họ thu tiền thế nào?" is a question.
- **Scope** — geography, time window (default: last 3 years for stats and trends), segment, and what is out of scope.

If the request is too vague to write these, ask the user one short round of questions. Then present the outline (confirmation 1) after step 2.

### 2. Check internal sources first

Look in the working folder for what is already known: product drafts, past research, insights, briefs, data rules. Read the project's `README.md` and `CLAUDE.md` if they exist and follow their conventions (language, file naming, `[to confirm]` markers, where files go). Internal sources tell you what the team already believes — desk research should confirm, challenge or fill gaps in that, not repeat it.

Now show the outline and wait for the user's yes (confirmation 1).

### 3. Gather external sources

Use web search and page fetching. Search in the language of the market being studied as well as English (for a Vietnamese market, search in Vietnamese too — local data rarely shows up in English queries). Aim for breadth first, then depth on the sources that matter.

Typical source types by question:
- **Market size / statistics**: government statistics offices, industry associations, reputable research firms, central banks, published surveys. Note the year and method.
- **Competitors**: the competitor's own site and pricing page, app store listings (ratings, review count, last update), changelogs, credible press coverage. App store reviews are good for pain points; quote sparingly and paraphrase.
- **Trends**: multiple independent sources pointing the same way; one blog post is a signal, not a trend.
- **Benchmarks**: original studies over articles that cite them — follow the citation chain to the primary source when you can.

Read `references/source-credibility.md` when you need to judge a source or reconcile conflicting numbers.

### Behaviour claims and social insight

Market sources rarely explain what people actually do, feel or work around. So for any claim about behaviour (and always when the topic involves people's habits), widen the search beyond company pages and statistics:
- **Research:** psychology and consumer-behaviour studies, in English as well as the local language.
- **Surveys abroad:** note country, sample, date and who paid for it; do not assume it carries over to the local market.
- **Social insight:** public posts and comment threads (for Vietnam: Voz, Threads, Tinhte, Spiderum, Webtretho, comment sections under news articles; elsewhere, whatever forums the tools can reach).

For social insight:
- Cite only threads or posts you actually opened, never a search snippet. Say how many you read and their dates.
- Group into recurring themes (pain, workaround, emotion, wish), not one post per bullet. A theme needs at least two independent threads or posts; otherwise label it a single anecdote.
- Paraphrase. No usernames, profile links, photos or personal details.
- These voices are self-selected and not representative: confidence stays Low unless research or a survey agrees. Never turn thread counts into percentages of the population.
- Social insight stays in the desk research report; it does not go into the project's interview `insights.md`, which is for interview source IDs.
- If a site blocks the tools or requires sign-in, say so and move on.

### 4. Verify

For every claim that will carry weight in the report:
- Find the **original source** where possible, not a repost.
- Prefer **two independent sources** for key numbers. If you have only one, say so.
- Note the **date** and whether the data is still current.
- When sources conflict, show the range and explain the likely reason (different year, definition, method) instead of picking one silently.
- Never fill a gap with a plausible-looking number. If you can't find it, the gap itself is a finding — keep it out of the report, tell the user in chat and suggest how to find out (often: primary research).

### 5. Synthesize

Group findings by research question, not by source. For each, give the answer, the evidence (with source IDs), and a confidence level:
- **High** — multiple credible, recent, independent sources agree.
- **Medium** — one credible source, or several weaker ones that agree.
- **Low** — indirect evidence, old data, or estimates; treat as a hypothesis.

Then step back: what does this mean for the user's decision? What surprised you? What remains unknown and should be tested in primary research?

### 6. Write the report

First show the main findings and wait for the user's yes (confirmation 2). Then build the report with `write-report`, using the sections in `references/report-template.md`.

At the end, tell the user in chat: the file path, the 3 to 5 most important findings in one line each, and what was left out of the report because it is unconfirmed.

## Principles

- **Every factual claim has a source ID** (`D01`, `D02`...) that maps to the source table with title, publisher, date and URL. Internal sources get IDs too (e.g. `I01`), or use the project's existing IDs (`P01`...) when citing them.
- **Separate fact from interpretation.** "Ứng dụng X có 4,2 sao từ 12.000 đánh giá [D03]" is a fact; "người dùng có vẻ hài lòng" is your interpretation — label it as such.
- **Don't invent** data, quotes, sources or URLs. A URL you didn't actually open doesn't go in the table.
- **Quote briefly.** Paraphrase sources; keep any direct quote short and attributed.
- **Desk research is not user research.** It can tell you what competitors offer and what the market looks like; it can't tell you why *your* users behave as they do. Say so where it matters rather than overreaching. Do not add interview questions to a report unless the user asks for them.
- **Respect privacy.** Don't collect personal data about private individuals; competitor analysis is about products and companies.
