#!/usr/bin/env python3
"""Build one self-contained HTML report from markdown. Standard library only."""
import base64, html, mimetypes, os, re, sys

CSS = """
:root{--ink:#231f20;--muted:#6f625c;--bg:#fff;--card:#fff;--line:#eee6d8;--accent:#b56b37;--deep:#603620;--moss:#63703d;--meadow:#b5c37c;--gold:#f3e4bd;--mist:#fcf9f2;--key:#fcf9f2;--keyline:#b56b37}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:15.5px/1.7 Montserrat,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}
.layout{display:grid;grid-template-columns:260px minmax(0,1fr);max-width:1200px;margin:0 auto}
nav{position:sticky;top:0;align-self:start;height:100vh;overflow:auto;padding:28px 16px;border-right:1px solid var(--line);font-size:14px}
nav summary{font-weight:700;cursor:pointer;margin-bottom:8px}
nav a{display:block;padding:5px 10px;border-radius:6px;color:var(--ink);text-decoration:none}
nav a.l3{padding-left:24px;color:var(--muted);font-size:13px}
nav a:hover,nav a.on{background:var(--mist);color:var(--accent)}nav a.on{font-weight:600}
main{padding:32px 40px 80px;min-width:0}
h1{font-size:28px;line-height:1.25;margin:0 0 4px}.date{color:var(--muted);margin:0 0 24px}
h2{font-size:22px;margin:48px 0 14px;padding-top:12px;border-top:1px solid var(--line)}h3{font-size:17px;margin:30px 0 10px}
h2,h3{scroll-margin-top:12px}
a{color:var(--accent);overflow-wrap:anywhere}a.ref{font-size:12px;text-decoration:none}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px 18px;margin:10px 0}.card p{margin:4px 0}
.summary .card{border-left:5px solid var(--keyline);background:var(--key)}
.key{background:var(--key);border-left:5px solid var(--keyline);border-radius:8px;padding:12px 18px;font-weight:600}
.note{color:var(--muted);border-left:3px solid var(--line);padding:2px 12px}
ul.src{list-style:none;margin:6px 0;padding:0;font-size:13px}
details.more{margin:4px 0}details.more>summary{cursor:pointer;color:var(--accent);font-size:13px;width:fit-content}details.more[open]>summary{margin-bottom:4px}.scroll+details.more{margin-bottom:18px}
ul.src li{margin:2px 0}ul.src span{color:var(--muted)}
.badge{display:inline-block;font-size:12px;font-weight:700;border-radius:99px;padding:0 9px;margin:0 2px}
.High{background:var(--meadow);color:var(--ink)}.Medium{background:var(--mist);color:var(--ink)}.Low{background:var(--mist);color:var(--muted)}
.scroll{overflow-x:auto;margin:10px 0}table{border-collapse:collapse;width:100%;background:var(--card);font-size:14px}
th,td{border-bottom:1px solid var(--line);padding:8px 10px;text-align:left;vertical-align:top}
th{background:var(--mist);font-weight:700}td:first-child{font-weight:600}
td.yes{background:#eef1dc}td.no{background:#faefe8}td.unk{color:var(--muted)}
figure{margin:18px 0}figcaption{font-weight:700;margin-bottom:8px}figure img{max-width:100%;border:1px solid var(--line);border-radius:8px}
.flow{display:flex;flex-wrap:wrap;gap:8px;align-items:stretch}.flow div{flex:1 1 110px;background:var(--card);border:2px solid var(--accent);border-radius:10px;padding:10px 12px;font-weight:600;font-size:14px}
.flow div b{display:block;color:var(--accent);font-size:12px}
.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:10px}.cols div{background:var(--card);border:1px solid var(--line);border-top:5px solid var(--accent);border-radius:10px;padding:12px;font-size:14px}
.cols h4{margin:0 0 6px;font-size:15px}.cols ul{margin:0 0 8px;padding-left:18px}.cols p{margin:0;color:var(--muted)}
.bar{display:grid;grid-template-columns:minmax(120px,45%) 1fr 64px;gap:10px;align-items:center;margin:6px 0;font-size:14px}
.bar i{display:block;background:var(--mist);border-radius:6px;height:18px;overflow:hidden}.bar i s{display:block;height:100%;background:var(--accent)}.bar b{text-align:right}
.meta{color:var(--muted);margin:0 0 24px}.meta b{color:var(--ink)}
ul.tldr{list-style:none;margin:8px 0;padding:0}ul.tldr li{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 14px;margin:6px 0}
.chips a{display:inline-block;font-size:12px;background:var(--mist);border-radius:99px;padding:0 8px;margin:0 2px;text-decoration:none}
.hl{background:var(--key);border-left:5px solid var(--keyline);border-radius:10px;padding:4px 16px 12px}.hl h3{margin-top:12px}
.top{position:fixed;right:18px;bottom:18px;background:var(--accent);color:#fff;border-radius:99px;padding:8px 14px;text-decoration:none;font-size:13px}
@media(max-width:820px){.layout{display:block}nav{position:static;height:auto;border:0;border-bottom:1px solid var(--line)}main{padding:20px 16px 70px}}
@media print{nav,.top{display:none}.layout{display:block}}
.noteblock{color:var(--muted);font-style:italic;border-left:3px solid var(--line);padding:2px 12px;margin:10px 0;font-size:14px}.noteblock .nt{font-weight:700;margin:0;font-size:12px}.noteblock p{margin:4px 0}
details.prod{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:8px 16px;margin:8px 0}details.prod>summary{cursor:pointer}details.prod>summary h4{display:inline;font-size:16px}
nav a.l4{padding-left:40px;color:var(--muted);font-size:13px}table.wide th,table.wide td{min-width:190px}table.wide th:first-child,table.wide td:first-child{min-width:110px;position:sticky;left:0;background:var(--mist)}
th.grp{background:var(--gold);text-align:left}
.pill{display:inline-block;background:var(--accent);color:#fff;font-size:12px;font-weight:700;letter-spacing:.04em;border-radius:99px;padding:2px 12px;margin:0 0 8px}
h1{font-size:32px}h2{border-top:2px solid var(--line)}
.hand{font-family:"Snell Roundhand","Bradley Hand","Segoe Script","Brush Script MT",cursive;font-size:26px;font-weight:700;color:var(--accent)}
nav{background:var(--mist)}.Low{border:1px solid var(--line)}
@media print{body{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.hand{font:inherit;font-weight:700;color:var(--ink)}
h1,h2,h3{color:var(--ink);letter-spacing:-.01em}h1{font-weight:800}h2{border-top:1px solid var(--line);font-weight:700}
h2::before{content:"";display:block;width:44px;height:4px;border-radius:4px;background:var(--accent);margin:10px 0 12px}
h3{color:var(--deep)}.pill{background:var(--moss)}
a{color:var(--deep)}a.ref,details.more>summary{color:var(--accent)}
nav a:hover,nav a.on{background:var(--gold);color:var(--deep)}
th{background:var(--gold);color:var(--deep)}th.grp{background:var(--meadow);color:var(--ink)}table.wide th:first-child,table.wide td:first-child{background:var(--mist)}
.card,details.prod{border-color:var(--line);border-radius:14px}
.medium,.Medium{background:var(--gold)}.High{background:var(--meadow)}.Low{background:#fff}
.bar i s,.top{background:var(--accent)}.cols div,.flow div{border-color:var(--accent)}
.logo{display:inline-grid;place-items:center;position:relative;width:26px;height:26px;border-radius:7px;background:var(--gold);color:var(--deep);font-size:13px;font-weight:800;margin:0 8px;vertical-align:middle;overflow:hidden}
.logo img{position:absolute;inset:0;width:100%;height:100%;background:#fff;object-fit:contain}
"""

JS = """
var links=[].slice.call(document.querySelectorAll('nav a'));
function spy(){var cur=links[0];links.forEach(function(a){var h=document.getElementById(a.hash.slice(1));
if(h&&h.getBoundingClientRect().top<120)cur=a});links.forEach(function(a){a.classList.toggle('on',a===cur)})}
addEventListener('scroll',spy,{passive:true});spy();
function reveal(){var t=document.getElementById(location.hash.slice(1));for(var p=t;p;p=p.parentElement)if(p.tagName==='DETAILS')p.open=true;if(t)t.scrollIntoView()}
addEventListener('hashchange',reveal);if(location.hash)reveal();
addEventListener('beforeprint',function(){document.querySelectorAll('details').forEach(function(d){d.open=true})});
if(innerWidth<=820)document.querySelector('nav details').open=false;
"""

REF = r'\b[DIPT]\d\d\b'


def ids(text):
    return list(dict.fromkeys(re.findall(REF, text)))


def cells(line):
    return [c.strip() for c in line.strip().strip('|').split('|')]


def extract(path):
    m = re.search(r'<script type="text/markdown" id="source">\n(.*?)\n</script>', open(path, encoding='utf-8').read(), re.S)
    if not m:
        sys.exit('No stored content in ' + path)
    sys.stdout.write(m.group(1).replace('<\\/script', '</script') + '\n')


def build(src_path, out_path):
    md = open(src_path, encoding='utf-8').read().rstrip('\n')
    lines = md.split('\n')
    title = next((l[2:] for l in lines if l.startswith('# ')), 'Report')
    meta = lambda key: next((l.split(':', 1)[1].strip() for l in lines if l.startswith(f'> {key}:')), '')
    owner, updated, tab = meta('owner'), meta('updated'), meta('tab')
    out_dir = os.path.dirname(os.path.abspath(out_path))
    lang = 'en' if meta('lang').lower().startswith('en') else 'vi'
    L = {'vi': dict(toc='Mục lục', top='Lên đầu', source='Nguồn', all='Xem {} nguồn', note='Chú thích', more='Diễn giải và nguồn'),
         'en': dict(toc='Contents', top='Back to top', source='Sources', all='Show {} sources', note='Notes', more='Details and sources')}[lang]

    # Read the source table first so links can be placed anywhere above it.
    sources, in_sources = {}, False
    for l in lines:
        if l.startswith('## '):
            in_sources = bool(re.search(r'Nguồn|Sources', l))
        elif in_sources and re.match(r'\|\s*' + REF, l):
            c = cells(l)
            if len(c) >= 6:
                sources[c[0]] = dict(title=c[1], pub=c[2], date=c[3], kind=c[4], url=c[5])

    # Only D (desk) and I (internal) IDs need a source row; P and T codes are interview and test IDs.
    missing = [k for k in ids(md) if k[0] in 'DI' and k not in sources]
    if missing:
        sys.exit('Cited but not in the source table: ' + ', '.join(missing))

    def href(url):
        return url if re.match(r'https?://', url) else os.path.relpath(os.path.abspath(url), out_dir)

    def link(url, text):
        return f'<a href="{html.escape(href(url))}" target="_blank" rel="noopener">{text}</a>'

    def bare_links(keys):
        return re.sub(r'^<details class="more"><summary>[^<]*</summary>|</details>$', '', links(keys))

    def links(keys):
        if not keys:
            return ''
        keys = [k for k in keys if k in sources]
        if not keys:
            return ''
        items = []
        for k in keys:
            s = sources[k]
            where = re.sub(r'^https?://(www\.)?', '', s['url']).split('/')[0] if s['url'].startswith('http') else s['url']
            label = f'{k} · {html.escape(where)}: {html.escape(s["title"])}'
            items.append(f'<li>{link(s["url"], label)} <span>({html.escape(s["date"])})</span></li>')
        return f'<details class="more"><summary>🔗 {L["source"]} ({len(items)})</summary><ul class="src">' + ''.join(items) + '</ul></details>'

    def chips(keys):
        out = []
        for k in keys:
            if k not in sources:
                continue
            url = sources[k]['url']
            name = re.sub(r'^https?://(www\.|m\.)?', '', url).split('/')[0] if url.startswith('http') else os.path.basename(url)
            out.append(f'<a href="{html.escape(href(url))}" title="{html.escape(sources[k]["title"])}" target="_blank" rel="noopener">🔗 {html.escape(name)}</a>')
        return f' <span class="chips">{"".join(out)}</span>' if out else ''

    def inline(t):
        t = html.escape(t.replace('\\*', '\x01'), quote=False)
        t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
        t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
        t = re.sub(r'(?<![\w(])\*([^*\n]+)\*', r'<i>\1</i>', t)
        t = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', r'<a href="\2" target="_blank" rel="noopener">\1</a>', t)
        t = re.sub(REF, lambda m: f'<a class="ref" href="#{m[0]}">{m[0]}</a>' if m[0] in sources else m[0], t)
        t = re.sub(r'\((High|Medium|Low)\)', lambda m: f'<span class="badge {m[1]}">{dict(High="🟢", Medium="🟡", Low="⚪")[m[1]]} {m[1]}</span>', t)
        return t.replace('\x01', '*')

    def td(c):
        cls = 'yes' if re.match(r'(Có|Yes)($| \(|,)', c) else 'no' if re.match(r'(Không|No)($| \(|,)', c) else ''
        if cls:
            c = re.sub(r'^(Có|Yes|Không|No)', '✅' if cls == 'yes' else '❌', c)
        elif re.match(r'(\?( không nêu[^(,;]*)?|Không nêu gói sub|Chưa rõ( \[to confirm\])?)($| \()', c):
            cls, c = 'unk', re.sub(r'^(\?( không nêu[^(,;]*?(?=$| \())?|Không nêu gói sub|Chưa rõ( \[to confirm\])?)', 'N/A', c)
        else:
            c = c.replace('? không nêu giá', 'giá N/A').replace('? không nêu', 'N/A')
        return f'<td class="{cls}">{inline(c)}</td>' if cls else f'<td>{inline(c)}</td>'

    out, toc, i, n, section, as_cards, open_summary = [], [], 0, 0, '', False, 0
    open_hl = 0
    groups = None
    while i < len(lines):
        l = lines[i]
        fence = re.match(r'```(flow|columns|bars)\s*(.*)', l)
        if fence:
            kind, caption, rows = fence[1], fence[2], []
            i += 1
            while i < len(lines) and not lines[i].startswith('```'):
                if lines[i].strip():
                    rows.append([c.strip() for c in lines[i].split('|')])
                i += 1
            i += 1
            if kind == 'flow':
                body = '<div class="flow">' + ''.join(f'<div><b>{k}</b>{inline(r[0])}</div>' for k, r in enumerate(rows, 1)) + '</div>'
            elif kind == 'columns':
                body = '<div class="cols">' + ''.join(
                    f'<div><h4>{inline(r[0])}</h4><ul>' + ''.join(f'<li>{inline(x.strip())}</li>' for x in r[1].split(';')) +
                    f'</ul><p>{inline(r[2])}</p></div>' for r in rows) + '</div>'
            else:
                body = ''.join(f'<div class="bar"><span>{inline(r[0])}</span><i aria-hidden="true"><s style="width:{min(float(r[1]), 100)}%"></s></i><b>{html.escape(r[1])}%</b></div>' for r in rows)
            out.append(f'<figure><figcaption>{inline(caption)}</figcaption>{body}{links(ids(caption))}</figure>')
            continue
        image = re.match(r'!\[([^\]]*)\]\(([^)]+)\)\s*$', l)
        if image:
            data = base64.b64encode(open(image[2], 'rb').read()).decode()
            kind = mimetypes.guess_type(image[2])[0] or 'image/png'
            out.append(f'<figure><figcaption>{inline(image[1])}</figcaption><img alt="{html.escape(image[1])}" src="data:{kind};base64,{data}">{links(ids(image[1]))}</figure>')
            i += 1
            continue
        if l.startswith('# ') or re.match(r'> (owner|updated|tab|lang):', l) or not l.strip():
            i += 1
            continue
        grp = re.match(r'<!-- groups:\s*(.*?)\s*-->$', l.strip())
        if grp:
            groups = [g.strip().rsplit('=', 1) for g in grp[1].split(';')]
            i += 1
            continue
        prod = re.match(r'<!-- product:\s*(.*?)\s*-->$', l.strip())
        if prod:
            n += 1
            name, _, domain = [p.strip() for p in prod[1].partition('|')]
            img = (f'<img src="https://www.google.com/s2/favicons?domain={html.escape(domain)}&amp;sz=64" alt="" onerror="this.remove()">' if domain else '')
            logo = f'<span class="logo" aria-hidden="true">{html.escape(name[:1])}{img}</span>'
            toc.append((4, n, name))
            out.append(f'<details class="prod" id="s{n}"><summary>{logo}<h4>{inline(name)}</h4></summary>')
            i += 1
            continue
        toggle = re.match(r'<!-- toggle:\s*(.*?)\s*-->$', l.strip())
        if toggle:
            note = ' noteblock' if toggle[1] in ('Chú thích', 'Notes') else ''
            out.append(f'<details class="more{note}"><summary>{inline(toggle[1])}</summary>')
            i += 1
            continue
        if l.strip() == '<!-- /toggle -->':
            out.append('</details>')
            i += 1
            continue
        if l.strip() == '<!-- cards -->':
            as_cards = True
            i += 1
            continue
        m = re.match(r'(##|###) (.*)', l)
        if m:
            n += 1
            level, section = len(m.group(1)), m.group(2)
            if open_summary and level <= open_summary:
                open_summary = 0
            if open_hl and level <= open_hl:
                out.append('</div>')
                open_hl = 0
            emoji = next((e for word, e in (('Details', '🔍'), ('Sum-up', '✅'), ('Social insight', '💬'))
                          if word in section), '')
            if emoji:
                section = re.sub(r'^([\d.]+ )?', lambda m: (m[1] or '') + emoji + ' ', section)
            toc.append((level, n, section.replace('`', '')))
            out.append(f'<h{level} id="s{n}">{inline(section)}</h{level}>')
            if re.search(r'Tóm tắt|Summary', section):
                open_summary = level
            if 'Social insight' in section:
                out.append('<div class="hl">')
                open_hl = level
            i += 1
            continue
        if l.startswith('|'):
            table = []
            while i < len(lines) and lines[i].startswith('|'):
                table.append(lines[i])
                i += 1
            head, rows = cells(table[0]), [cells(x) for x in table[2:]]
            if re.search(r'Nguồn|Sources', section):
                body = ''.join(
                    f'<tr id="{k}"><td>{k}</td><td>{link(s["url"], html.escape(s["title"]))}</td><td>{html.escape(s["pub"])}</td>'
                    f'<td>{html.escape(s["date"])}</td><td>{html.escape(s["kind"])}</td></tr>' for k, s in sources.items())
                th = ''.join(f'<th>{inline(c)}</th>' for c in head[:5])
                out.append(f'<details class="more"><summary>📚 {L["all"].format(len(sources))}</summary><div class="scroll"><table><tr>{th}</tr>{body}</table></div></details>')
            elif as_cards:
                for r in rows:
                    rest = ''.join(f'<p><b>{inline(h)}:</b> {inline(c)}</p>' for h, c in zip(head[2:], r[2:]))
                    out.append(f'<div class="card"><p><b>{inline(r[0])}.</b> {inline(r[1])}</p>{rest}{links(ids(" ".join(r)))}</div>')
                as_cards = False
            else:
                th = ''.join(f'<th>{inline(c)}</th>' for c in head)
                wide = ''
                if groups:
                    wide = ' class="wide"'
                    th = '<th></th>' + ''.join(f'<th class="grp" colspan="{int(k)}">{inline(g)}</th>' for g, k in groups) + '</tr><tr>' + th
                    groups = None
                body = ''.join('<tr>' + ''.join(td(c) for c in r) + '</tr>' for r in rows)
                out.append(f'<div class="scroll"><table{wide}><tr>{th}</tr>{body}</table></div>' + links(ids('\n'.join(table))))
            continue
        if l.startswith('>'):
            text = l[1:].strip()
            if text.startswith('[!key]'):
                text = text[6:].strip()
                out.append(f'<div class="key">{inline(text)}</div>{links(ids(text))}')
            else:
                texts = [text]
                while i + 1 < len(lines) and lines[i + 1].startswith('>') and '[!key]' not in lines[i + 1]:
                    i += 1
                    texts.append(lines[i][1:].strip())
                body = ''.join(f'<p>{inline(t)}</p>' for t in texts if t)
                out.append(f'<div class="noteblock"><p class="nt">{L["note"]}</p>{body}</div>{links(ids(" ".join(texts)))}')
            i += 1
            continue
        m = re.match(r'(- |\d+\. )', l)
        if m:
            tag, items = ('ul' if m.group(1) == '- ' else 'ol'), []
            depth = []
            while i < len(lines) and re.match(r'\s*(- |\d+\. )', lines[i]):
                depth.append(lines[i].startswith('  '))
                items.append(re.sub(r'^\s*(- |\d+\. )', '', lines[i]))
                i += 1
            if open_summary:
                plain = [re.sub(r'\s*\[' + REF + r'(?:, *' + REF + r')*\]', '', x) for x in items]
                out.append('<ul class="tldr">' + ''.join(f'<li>{inline(p)}{chips(ids(x))}</li>' for p, x in zip(plain, items)) + '</ul>')
            elif any(' || ' in x for x in items):
                for x in items:
                    head, _, more = x.partition(' || ')
                    detail = f'<details class="more"><summary>{L["more"]}</summary><p>{inline(more)}</p>{bare_links(ids(x))}</details>' if more else links(ids(x))
                    out.append(f'<div class="card"><p>{inline(head)}</p>{detail}</div>')
            elif any(ids(x) for x in items):
                out += [f'<div class="card"><p>{inline(x)}</p>{links(ids(x))}</div>' for x in items]
            else:
                tree = []
                for x, sub in zip(items, depth):
                    if sub and tree:
                        tree[-1][1].append(x)
                    else:
                        tree.append((x, []))
                out.append(f'<{tag}>' + ''.join(
                    f'<li>{inline(x)}' + (f'<{tag}>' + ''.join(f'<li>{inline(y)}</li>' for y in kids) + f'</{tag}>' if kids else '') + '</li>'
                    for x, kids in tree) + f'</{tag}>')
            continue
        if re.match(r'Nguồn[^:]*:\s*\[', l):
            out.append(links(ids(l)))
        else:
            out.append(f'<p>{inline(l)}</p>{links(ids(l))}')
        i += 1
    if open_hl:
        out.append('</div>')

    nav = ''.join(f'<a class="l{lv}" href="#s{k}">{html.escape(t)}</a>' for lv, k, t in toc)
    stored = md.replace('</script', '<\\/script')
    pill = f'<span class="pill">{html.escape(tab)}</span>' if tab else ''
    doc = (f'<!DOCTYPE html>\n<html lang="{lang}"><head><meta charset="utf-8">'
           f'<meta name="viewport" content="width=device-width,initial-scale=1">'
           f'<title>{html.escape(title)}</title><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,400;0,500;0,700;0,800;1,400&amp;display=swap"><style>{CSS}</style></head><body id="top"><div class="layout">'
           f'<nav aria-label="{L["toc"]}"><details open><summary>{L["toc"]}</summary>{nav}</details></nav>'
           f'<main>{pill}<h1>{inline(title)}</h1><p class="meta">Report Owner: <span class="hand">{html.escape(owner)}</span><br>Last updated: <b>{html.escape(updated)}</b></p>\n' + '\n'.join(out) +
           f'\n</main></div><a class="top" href="#top">{L["top"]}</a><script>{JS}</script>\n'
           f'<script type="text/markdown" id="source">\n{stored}\n</script>\n</body></html>')
    os.makedirs(out_dir, exist_ok=True)
    open(out_path, 'w', encoding='utf-8').write(doc)
    print(f'{out_path}: {len(toc)} sections, {len(sources)} sources')


if __name__ == '__main__':
    if len(sys.argv) == 3 and sys.argv[1] == '--extract':
        extract(sys.argv[2])
    elif len(sys.argv) == 3:
        build(sys.argv[1], sys.argv[2])
    else:
        sys.exit('Usage: build_report.py content.md report.html | --extract report.html')
