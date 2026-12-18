#!/usr/bin/env python3
"""A bridzs-szabályzat honlapjának generátora.

Használat (a tároló gyökeréből):

    python3 site/build.py

Bemenet: README.md (a szabályzat), site/kepek.py (a képek táblázatként),
site/style.css, site/app.js. Kimenet: docs/index.html, egyetlen önálló fájl,
amely build és internet nélkül is működik (megnyitható dupla kattintással), és
GitHub Pages-en is kiszolgálható a docs/ mappából.

Függőség: markdown-it-py (pip install markdown-it-py).

A generátor ellenőrzi a belső linkeket: ha egy #horgony nem létezik, kiírja.
"""

import html
import re
import sys
import unicodedata
from pathlib import Path
from urllib.parse import unquote

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
OUT = ROOT / "docs" / "index.html"
REPO_URL = "https://github.com/imre-nicowl/Bridge"
BLOB_URL = REPO_URL + "/blob/main/"

sys.path.insert(0, str(SITE))
import kepek  # noqa: E402

md = MarkdownIt("commonmark", {"html": True, "typographer": False}).enable(["table", "strikethrough"])

ANCHOR_RE = re.compile(r'^<a id="([^"]+)"></a>$')


# ---------------------------------------------------------------- slugok

def gh_slug(text: str) -> str:
    """A GitHub fejléc-horgonya: kisbetű, írásjelek ki, szóköz → kötőjel."""
    s = text.strip().lower()
    s = "".join(ch for ch in s if ch in " -_" or unicodedata.category(ch)[0] in "LN")
    return s.replace(" ", "-")


def inline_text(tok) -> str:
    out = []
    for c in tok.children or []:
        if c.type in ("text", "code_inline"):
            out.append(c.content)
        elif c.type == "softbreak":
            out.append(" ")
    return "".join(out)


# ---------------------------------------------------------------- előkészítés

def preprocess(src: str, warnings: list) -> str:
    lines = src.split("\n")
    # 1) képek → helyőrző
    img_re = re.compile(r"^!\[[^\]]*\]\(Pics/([A-Za-z0-9_]+)\.png\)\s*$")
    for i, ln in enumerate(lines):
        m = img_re.match(ln)
        if m:
            name = m.group(1)
            if name not in kepek.INLINE:
                warnings.append(f"Nincs táblázat a képhez: {name}")
                continue
            lines[i] = f'<div data-kep="{name}"></div>'
    # 2) a README-ben nem hivatkozott, de a szöveg mellé illő ábrák
    for name, k in kepek.FUGGELEK.items():
        target = k.get("inline_utan")
        if not target:
            continue
        idx = next((i for i, ln in enumerate(lines)
                    if ln.startswith("#") and gh_slug(re.sub(r"^#+\s*", "", ln).replace("*", "")) == target), None)
        if idx is None:
            warnings.append(f"Nem találom a fejlécet a(z) {name} ábrához: #{target}")
            continue
        j = idx + 1
        while j < len(lines) and not lines[j].startswith("|"):
            j += 1
        while j < len(lines) and lines[j].startswith("|"):
            j += 1
        lines[j:j] = ["", f'<div data-kep="{name}"></div>', ""]
    return "\n".join(lines)


# ---------------------------------------------------------------- szakaszfa

class Node:
    def __init__(self, level, hid, aliases, title_html, title_text):
        self.level = level
        self.id = hid
        self.aliases = aliases
        self.title_html = title_html
        self.title_text = title_text
        self.tokens = []
        self.children = []
        self.body = ""


def build_tree(tokens):
    root = Node(0, None, [], "", "")
    stack = [root]
    used = {}
    pending_alias = []
    i = 0
    cur = root
    while i < len(tokens):
        t = tokens[i]
        # önálló <a id="..."></a> bekezdés közvetlenül fejléc előtt → a fejléc álneve
        if (t.type == "paragraph_open" and i + 3 < len(tokens)
                and tokens[i + 3].type == "heading_open"):
            inl = tokens[i + 1]
            m = ANCHOR_RE.match(inl.content.strip())
            if m:
                pending_alias.append(m.group(1))
                i += 3
                continue
        if t.type == "heading_open":
            level = int(t.tag[1])
            inl = tokens[i + 1]
            text = inline_text(inl)
            base = gh_slug(text)
            n = used.get(base, 0)
            hid = base if n == 0 else f"{base}-{n}"
            used[base] = n + 1
            title_html = md.renderer.render(inl.children, md.options, {}) if inl.children else ""
            aliases = [a for a in pending_alias if a != hid]
            pending_alias = []
            if level <= 3:
                node = Node(level, hid, aliases, title_html, text)
                while stack[-1].level >= level:
                    stack.pop()
                stack[-1].children.append(node)
                stack.append(node)
                cur = node
                i += 3
                continue
            # h4+: a törzsben marad, de kap id-t (és álnevet)
            t.attrSet("id", hid)
            if aliases:
                cur.tokens.append(("alias", aliases))
            cur.tokens.extend(tokens[i:i + 3])
            i += 3
            continue
        if pending_alias:
            cur.tokens.append(("alias", pending_alias))
            pending_alias = []
        cur.tokens.append(t)
        i += 1
    return root


def render_tokens(toks):
    out, buf = [], []
    for t in toks:
        if isinstance(t, tuple):
            out.append(md.renderer.render(buf, md.options, {}))
            buf = []
            out.append("".join(f'<span class="anchor" id="{html.escape(a)}"></span>' for a in t[1]))
        else:
            buf.append(t)
    out.append(md.renderer.render(buf, md.options, {}))
    return "".join(out)


# ---------------------------------------------------------------- utófeldolgozás

SUIT_RE = re.compile("([♥♦])️?|([♠♣])️?")


def color_suits(s: str) -> str:
    parts = re.split(r"(<[^>]+>)", s)
    for k, p in enumerate(parts):
        if p and not p.startswith("<"):
            parts[k] = SUIT_RE.sub(
                lambda m: f'<span class="s-r">{m.group(1)}</span>' if m.group(1)
                else f'<span class="s-b">{m.group(2)}</span>', p)
    return "".join(parts)


CALLOUTS = {"💡": "tip", "⚠": "warn", "✎": "chg", "📌": "pin", "🆕": "new"}


def postprocess(s: str) -> str:
    # ✎ jelölés
    s = s.replace("<sup>✎</sup>", '<sup class="chg" title="r4.0-ban változott vagy új szabály">✎\ufe0e</sup>')
    # táblázatok görgethető keretben
    s = s.replace("<table>", '<div class="tw"><table>').replace("</table>", "</table></div>")
    # a markdown-it %-kódolja a horgonyokat: vissza olvasható Unicode-ra
    s = re.sub(r'href="#([^"]*)"', lambda m: 'href="#' + html.escape(unquote(m.group(1))) + '"', s)
    # külső linkek új lapon; az átnézés-fájlok a GitHubra mutatnak
    s = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" target="_blank" rel="noopener" class="ext"', s)
    s = re.sub(r'<a href="((?:Atnezesek|Pics)/[^"]+)"',
               lambda m: f'<a href="{BLOB_URL}{m.group(1)}" target="_blank" rel="noopener" class="ext"', s)

    # kiemelt dobozok (blockquote 💡 / ⚠️ ...)
    def bq(m):
        inner = m.group(1)
        txt = re.sub(r"<[^>]+>", "", inner).strip()
        cls = next((c for e, c in CALLOUTS.items() if txt.startswith(e)), "note")
        return f'<blockquote class="co co-{cls}">{inner}</blockquote>'
    s = re.sub(r"<blockquote>(.*?)</blockquote>", bq, s, flags=re.S)
    return s


def kep_html(name: str) -> str:
    k = kepek.INLINE.get(name) or kepek.FUGGELEK.get(name)
    if k.get("html") == "SAVOK":
        body = savok_html()
    else:
        body = md.render(k["md"])
    foot = ""
    if k.get("forras"):
        foot += f'<p class="fig-src">{md.renderInline(k["forras"])}</p>'
    if k.get("megjegyzes"):
        foot += f'<p class="fig-diff">⚠️ <b>Eltérés:</b> {md.renderInline(k["megjegyzes"])}</p>'
    return (f'<figure class="fig" data-src="Pics/{name}.png"><figcaption>{html.escape(k["cim"])}</figcaption>'
            f"{body}{foot}</figure>")


def savok_html() -> str:
    """A weak2_responses_range.png sávos ábrája táblázatként (0–18+ pont)."""
    cols = list(range(0, 19))
    starts = {0, 6, 10, 15}  # a sávok kezdete: keskeny kijelzőn csak ezek látszanak
    head = "".join(f"<th{'' if c in starts else ' class=\"mn\"'}>{c}{'+' if c == 18 else ''}</th>" for c in cols)
    row1 = ('<td colspan="6" class="b1">Preempt, 4-es support<br><small>0–5</small></td>'
            '<td colspan="9" class="b2">Minimum 3-as support<br><small>6–14</small></td>'
            '<td colspan="4" class="b3">Ogust 2NT<br><small>15+</small></td>')
    row2 = ('<td colspan="10" class="b0"></td>'
            '<td colspan="5" class="b4">Új szín, nincs support<br><small>10–14</small></td>'
            '<td colspan="4" class="b0"></td>')
    return (f'<div class="tw"><table class="bands"><thead><tr><th class="lab">Pont</th>{head}</tr></thead>'
            f'<tbody><tr><th class="lab">Válasz</th>{row1}</tr><tr><th class="lab"></th>{row2}</tr></tbody></table></div>')


def quicknav(body: str) -> str:
    """A ⚡ fejezet: pontsáv-táblázat → csempék, „Hol a válasz?” táblázat → kártyák."""
    def table_to(m):
        tbl = m.group(0)
        heads = re.findall(r"<th[^>]*>(.*?)</th>", tbl, re.S)
        rows = re.findall(r"<tr>\s*(.*?)</tr>", tbl.split("<tbody>")[1], re.S)
        cells = [re.findall(r"<td[^>]*>(.*?)</td>", r, re.S) for r in rows]
        if len(cells) == 1:  # pontsávok
            tiles = "".join(f'<div class="tile"><span class="tl">{h}</span><span class="tv">{v}</span></div>'
                            for h, v in zip(heads, cells[0]))
            return f'<div class="tiles">{tiles}</div>'
        cards = []
        for c in cells:
            links = [x.strip() for x in c[1].split(" · ")]
            chips = "".join(f'<li>{x}</li>' for x in links)
            title = re.sub(r"</?strong>", "", c[0])
            cards.append(f'<div class="qn-card"><h3 class="qn-t">{title}</h3><ul class="chips">{chips}</ul></div>')
        return f'<div class="qn-grid">{"".join(cards)}</div>'
    return re.sub(r'<div class="tw"><table>.*?</table></div>', table_to, body, flags=re.S)


# ---------------------------------------------------------------- HTML összeállítás

def render_node(n: Node) -> str:
    body = postprocess(render_tokens(n.tokens))
    body = re.sub(r'<div data-kep="([A-Za-z0-9_]+)"></div>', lambda m: kep_html(m.group(1)), body)
    kids = "".join(render_node(c) for c in n.children)
    alias = "".join(f'<span class="anchor" id="{html.escape(a)}"></span>' for a in n.aliases)
    hid = html.escape(n.id)
    if n.level == 1:
        return (f'<section class="part" data-sec="{hid}">{alias}<h1 id="{hid}" class="part-h">{n.title_html}</h1>'
                f'{body}{kids}</section>')
    if n.level == 2 and "jatek-kozben" in n.aliases:
        return (f'<section class="quick" data-sec="{hid}">{alias}<h2 id="{hid}">{n.title_html}</h2>'
                f'{quicknav(body)}{kids}</section>')
    closed = n.level == 2
    tag = f"h{n.level}"
    cls = "chap" if n.level == 2 else "sub"
    state = " closed" if closed else ""
    hidden = ' hidden="until-found"' if closed else ""
    return (f'<section class="{cls}{state}" data-sec="{hid}">{alias}'
            f'<{tag} id="{hid}" class="sh"><button class="tog" type="button" aria-expanded="{str(not closed).lower()}">'
            f'<span class="chev" aria-hidden="true"></span><span class="ht">{n.title_html}</span></button>'
            f'<a class="hl" href="#{hid}" aria-label="Link erre a részre">#</a></{tag}>'
            f'<div class="sb"{hidden}>{body}{kids}</div></section>')


def toc_html(root: Node) -> str:
    def li(n, depth):
        kids = [c for c in n.children if c.level <= 3]
        sub = ""
        if kids and depth < 3:
            sub = f'<ul class="toc-l{depth + 1}">' + "".join(li(c, depth + 1) for c in kids) + "</ul>"
        title = re.sub(r"<[^>]+>", "", n.title_html).strip()
        return (f'<li data-toc="{html.escape(n.id)}" class="lv{n.level}"><a href="#{html.escape(n.id)}">{title}</a>'
                f"{sub}</li>")
    title_node = root.children[0]
    items = [li(c, 1) for c in title_node.children] + [li(c, 1) for c in root.children[1:]]
    items.append('<li data-toc="fuggelek-abrak" class="lv2"><a href="#fuggelek-abrak">Függelék: a régi ábrák táblázatként</a></li>')
    return '<ul class="toc-l1">' + "".join(items) + "</ul>"


def appendix_html() -> str:
    items = []
    for name, k in kepek.FUGGELEK.items():
        if k.get("inline_utan"):
            continue
        where = k.get("hol")
        link = f'<p class="fig-where">A szövegben: <a href="#{html.escape(where[0])}">{html.escape(where[1])}</a></p>' if where else ""
        items.append(kep_html(name).replace("</figure>", link + "</figure>"))
    note = ("<p>A korábbi kiadásokban ezek képként szerepeltek; a szabályzat szövegében ma már táblázatként "
            "vagy felsorolásként megvannak. <b>Eltérés esetén a szöveg az irányadó.</b></p>")
    return (f'<section class="chap closed" data-sec="fuggelek-abrak">'
            f'<h2 id="fuggelek-abrak" class="sh"><button class="tog" type="button" aria-expanded="false">'
            f'<span class="chev" aria-hidden="true"></span><span class="ht">Függelék: a régi ábrák táblázatként</span></button>'
            f'<a class="hl" href="#fuggelek-abrak" aria-label="Link erre a részre">#</a></h2>'
            f'<div class="sb" hidden="until-found">{note}{"".join(items)}</div></section>')


def main():
    warnings = []
    src = (ROOT / "README.md").read_text(encoding="utf-8")
    tokens = md.parse(preprocess(src, warnings))
    root = build_tree(tokens)

    title = root.children[0]  # a „BRIDGE SZABÁLYOK” h1
    hero_body = postprocess(render_tokens(title.tokens))
    sections = "".join(render_node(c) for c in title.children)
    sections += "".join(render_node(c) for c in root.children[1:])
    main_html = color_suits(sections + appendix_html())
    hero = color_suits(hero_body)
    toc = color_suits(toc_html(root))

    css = (SITE / "style.css").read_text(encoding="utf-8")
    js = (SITE / "app.js").read_text(encoding="utf-8")
    tpl = (SITE / "template.html").read_text(encoding="utf-8")
    m = re.search(r"\*\*Verzió:\*\*\s*(r[\d.]+)\s*\(([^)]+)\)", src)
    version = f"{m.group(1)} ({m.group(2)})" if m else ""
    page = (tpl.replace("{{CSS}}", css).replace("{{JS}}", js)
            .replace("{{HERO}}", hero).replace("{{TOC}}", toc)
            .replace("{{MAIN}}", main_html).replace("{{VERSION}}", html.escape(version))
            .replace("{{REPO}}", REPO_URL)
            .replace("{{TITLE_ID}}", html.escape(title.id))
            .replace("{{TITLE}}", re.sub(r"</?strong>", "", title.title_html).strip().capitalize()))

    # belső linkek ellenőrzése
    ids = set(re.findall(r'\sid="([^"]+)"', page))
    hrefs = set(html.unescape(h) for h in re.findall(r'href="#([^"]+)"', page))
    missing = sorted(h for h in hrefs if html.escape(h) not in ids and h not in ids)
    for h in missing:
        warnings.append(f"Hibás belső link: #{h}")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(page, encoding="utf-8")
    (OUT.parent / ".nojekyll").write_text("", encoding="utf-8")
    print(f"Kész: {OUT.relative_to(ROOT)} ({len(page) // 1024} KiB, {len(hrefs)} belső link, {len(ids)} horgony)")
    for w in warnings:
        print("FIGYELEM:", w)
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
