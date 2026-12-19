"""The section index for "Ask Newman": every part of every page, so the assistant can point to the right place on a
page (Counselling on the Facilities page, the Placement Cell on Campus life, …), not only to whole pages.

For each part of a page that has an address of its own (an element with an id), it keeps the page's title, the part's
heading, the smaller headings inside it, and the distinct words of its text. Teachers' own pages are left out: the
site search already has every teacher. Run by build.sh after clean_urls.py (so the addresses are the final ones):

    python3 tools/ask_index.py site
"""
import html
import json
import os
import re
import sys
from html.parser import HTMLParser

ROOT = sys.argv[1] if len(sys.argv) > 1 else "site"
SKIP_DIRS = ("faculty/", "assets/", "admin/")
SKIP_PAGES = {"404.html", "sitemap/index.html", "profile-update/index.html", "privacy/index.html"}
SHORT = {"id", "tc", "ug", "pg", "sc", "st", "pe", "cs"}     # two-letter words worth keeping (ask.js has the same list)
PART_TAGS = {"section", "div", "article", "details", "h2", "h3"}
HEAD_TAGS = {"h2", "h3", "h4", "summary"}
DROP_TAGS = {"script", "style", "svg", "noscript", "template", "button", "select", "nav"}
STOP = set("""the and for with from that this are was were has have had not but you your our its into their there them they
his her she him who whom which what when where why how all any can will may also more most such than then these those
each other per via about over under upon only very just been being does did done out off one two three new see use
used page pages college newman thodupuzha read details more here click""".split())


class Parts(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.in_main = 0
        self.drop = 0                  # depth inside an element whose text is not content
        self.stack = []                # open tags inside <main>: (tag, drops its text, the part outside it)
        self.cur = 0                   # the part whose text is being read (an element with an id starts one)
        self.parts = []                # [id, heading, [subheadings], [text]]
        self.head = None               # the heading being read: [tag, [text]]
        self.title = ""
        self.in_title = False
        self.h1 = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self.in_title = True
        if tag == "main":
            self.in_main = 1
            self.parts.append(["", "", [], []])
            self.cur = len(self.parts) - 1
            return
        if not self.in_main:
            return
        if tag in ("br", "img", "input", "hr", "meta", "link", "source", "wbr"):
            return
        cls = a.get("class") or ""
        dropping = tag in DROP_TAGS or a.get("aria-hidden") == "true" or "crumbs" in cls or "sr" == cls or "eyebrow" in cls
        part = self.cur
        if not dropping and not self.drop and a.get("id") and tag in PART_TAGS:
            self.parts.append([a["id"], "", [], []])
            part = len(self.parts) - 1
        self.stack.append((tag, dropping, self.cur, cls))   # the part to go back to when this element closes
        self.cur = part
        if dropping:
            self.drop += 1
            return
        if self.drop:
            return
        if tag in HEAD_TAGS or tag == "h1":
            self.head = [tag, []]
        elif tag in ("b", "strong") and len(self.stack) > 1 and not self.head and (
                self.stack[-2][0] == "td" or (self.stack[-2][0] == "div" and "g" in self.stack[-2][3].split())):
            self.head = [tag, []]             # a name in a table row or a list of people (a committee, a cell, a member of staff)

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        if tag == "main":
            self.in_main = 0
            return
        if not self.in_main or not self.stack:
            return
        # close the innermost open element of this name (pages are well formed; this also copes with a stray tag)
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                for t, d, *_ in self.stack[i:]:
                    if d:
                        self.drop -= 1
                self.cur = self.stack[i][2]
                del self.stack[i:]
                break
        if self.head and self.head[0] == tag:
            text = re.sub(r"^[^\w(]+", "", re.sub(r"\s+", " ", "".join(self.head[1])).strip())
            if text:
                part = self.parts[self.cur]
                if tag == "h1":
                    self.h1 = self.h1 or text
                elif not part[1] and tag in HEAD_TAGS:
                    part[1] = text
                elif len(part[2]) < 150 and text not in part[2] and len(text) < 90:
                    part[2].append(text)
            self.head = None

    def handle_data(self, data):
        if self.in_title:
            self.title += data
        if not self.in_main or self.drop:
            return
        if self.head:
            self.head[1].append(data)
        self.parts[self.cur][3].append(data)


def words(text):
    seen, out = set(), []
    for w in re.findall(r"[\w+]+", text.lower()):
        w = w.strip("_")
        if (len(w) < 3 and w not in SHORT) or w in STOP or w.isdigit() and len(w) != 4:
            continue
        if w not in seen:
            seen.add(w)
            out.append(w)
    return out


entries = []
for dp, dn, fns in os.walk(ROOT):
    dn.sort()
    for fn in sorted(fns):
        if fn != "index.html":
            continue
        rel = os.path.relpath(os.path.join(dp, fn), ROOT).replace(os.sep, "/")
        if rel in SKIP_PAGES or rel.startswith(SKIP_DIRS):
            continue
        with open(os.path.join(dp, fn), encoding="utf-8") as f:
            src = f.read()
        if 'name="newman-moved"' in src[:2000]:
            continue
        p = Parts()
        p.feed(src)
        page = (p.h1 or p.title.split("|")[0]).strip()
        page = re.sub(r"\s+", " ", html.unescape(page))
        url = rel[: -len("index.html")]
        for pid, head, subs, text in p.parts:
            ws = words(" ".join(text))
            if len(ws) < 3:
                continue
            e = {"u": url + ("#" + pid if pid else ""), "p": page, "t": head or page, "w": " ".join(ws[:1200])}
            if subs:
                e["h"] = subs
            entries.append(e)

with open(os.path.join(ROOT, "assets", "ask-index.js"), "w", encoding="utf-8") as f:
    f.write("window.ASK_INDEX=" + json.dumps(entries, ensure_ascii=False, separators=(",", ":")) + ";")
size = os.path.getsize(os.path.join(ROOT, "assets", "ask-index.js"))
print(f"ask index: {len(entries)} parts of pages, {size // 1024} KB")
