"""Search-engine, social-media and image helpers used by build.layout().

Everything here works from the finished page HTML, so pages do not need to pass extra data:
  describe()       a meta description (hero subtitle, else lead paragraph, else first paragraph)
  head_tags()      canonical link, Open Graph / Twitter tags and JSON-LD structured data
  polish_images()  lazy loading, async decoding and intrinsic sizes for local images
  analytics_tag()  empty unless analytics is switched on in site_config.py
"""
import html, json, os, re
from functools import lru_cache
from site_config import SITE_URL, SITE_NAME, OG_IMAGE, LOCALE, ANALYTICS, PRODUCTION

_TAG = re.compile(r"<[^>]+>")
SRC = os.path.dirname(os.path.abspath(__file__))


def _text(fragment):
    t = _TAG.sub(" ", fragment or "")
    t = html.unescape(t.replace("{R}", ""))
    return re.sub(r"\s+", " ", t).strip()


def _clip(t, n=158):
    if len(t) <= n:
        return t
    cut = t[:n].rsplit(" ", 1)[0].rstrip(",;:–— ")
    return cut + "…"


def describe(body, given=""):
    if given:
        return _clip(_text(given))
    for pat in (r'<section class="page-hero[^"]*">.*?<h1>.*?</h1>\s*<p>(.*?)</p>',
                r'<p class="lead">(.*?)</p>',
                r"<p>(.*?)</p>"):
        for m in re.finditer(pat, body, re.S):
            t = _text(m.group(1))
            if len(t) >= 45:
                return _clip(t)
            if not pat.startswith("<p>"):
                break
    m = re.search(r'<p class="role">(.*?)</p>', body, re.S)          # faculty profiles
    if m:
        h1 = re.search(r"<h1>(.*?)</h1>", body, re.S)
        who = _text(h1.group(1)) if h1 else ""
        return _clip(f"{who}: {_text(m.group(1))}, Newman College, Thodupuzha.")
    return ""


_SEEN = {}


def unique_title(title, body):
    """Two pages must not share a <title>. Repeats (for example several publications by one teacher)
    get the date or subtitle from the page hero added."""
    n = _SEEN.get(title, 0)
    _SEEN[title] = n + 1
    if n == 0:
        return title
    m = re.search(r'<section class="page-hero[^"]*">.*?<h1>.*?</h1>\s*<p>(.*?)</p>', body, re.S)
    sub = _text(m.group(1)) if m else ""
    return f"{title}, {sub}" if sub and len(sub) < 40 else f"{title} ({n + 1})"


def page_url(url):
    if url == "index.html":
        return SITE_URL + "/"
    return f"{SITE_URL}/{url}"


def _crumbs(body):
    m = re.search(r'<nav class="crumbs"[^>]*>(.*?)</nav>', body, re.S)
    if not m:
        return []
    out = []
    for part in re.split(r"<span>/</span>", m.group(1)):
        a = re.search(r'href="\{R\}([^"#]*)', part)
        name = _text(part)
        if name:
            out.append((name, a.group(1) if a else None))
    return out


def _college():
    from data import COLLEGE
    return {
        "@type": "CollegeOrUniversity",
        "@id": SITE_URL + "/#college",
        "name": SITE_NAME,
        "alternateName": "Newman College",
        "url": SITE_URL + "/",
        "logo": SITE_URL + "/assets/icons/icon-512.png",
        "image": SITE_URL + "/" + OG_IMAGE,
        "foundingDate": "1964",
        "email": COLLEGE["email"],
        "telephone": "+91-4862-222686",
        "address": {"@type": "PostalAddress", "streetAddress": "Newman College", "addressLocality": "Thodupuzha",
                    "addressRegion": "Kerala", "postalCode": "685585", "addressCountry": "IN"},
        "geo": {"@type": "GeoCoordinates", "latitude": 9.899047, "longitude": 76.724453},
        "parentOrganization": {"@type": "CollegeOrUniversity", "name": "Mahatma Gandhi University, Kottayam", "url": "https://www.mgu.ac.in/"},
        "sameAs": [COLLEGE["facebook"].split("&")[0], COLLEGE["instagram"], COLLEGE["youtube"]],
    }


def head_tags(url, full_title, title, desc, body, r):
    canon = page_url(url)
    img = f"{SITE_URL}/{OG_IMAGE}"
    is_person = url.startswith("faculty/")
    tags = [
        f'<link rel="canonical" href="{html.escape(canon)}">' if url != "404.html" else "",
        f'<meta property="og:type" content="{"profile" if is_person else "website"}">',
        f'<meta property="og:site_name" content="{html.escape(SITE_NAME)}">',
        f'<meta property="og:title" content="{html.escape(title if title != "Home" else full_title)}">',
        f'<meta property="og:description" content="{html.escape(desc)}">',
        f'<meta property="og:url" content="{html.escape(canon)}">',
        f'<meta property="og:image" content="{img}">',
        '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">',
        f'<meta property="og:image:alt" content="{html.escape(SITE_NAME)}">',
        f'<meta property="og:locale" content="{LOCALE}">',
        '<meta name="twitter:card" content="summary_large_image">',
    ]
    graph = []
    if url == "index.html":
        graph.append(_college())
        graph.append({"@type": "WebSite", "@id": SITE_URL + "/#website", "url": SITE_URL + "/", "name": SITE_NAME,
                      "publisher": {"@id": SITE_URL + "/#college"}, "inLanguage": "en-IN"})
    elif url != "404.html":
        crumbs = _crumbs(body)
        if crumbs:
            items = []
            for i, (name, href) in enumerate(crumbs):
                it = {"@type": "ListItem", "position": i + 1, "name": name}
                it["item"] = page_url(href) if href is not None else canon
                items.append(it)
            graph.append({"@type": "BreadcrumbList", "itemListElement": items})
    if is_person:
        m = re.search(r'<p class="role">(.*?)<br>', body, re.S)
        person = {"@type": "Person", "name": title, "url": canon,
                  "worksFor": {"@type": "CollegeOrUniversity", "@id": SITE_URL + "/#college", "name": SITE_NAME}}
        if m:
            person["jobTitle"] = _text(m.group(1)).split(";")[0].split(" · ")[0]
        graph.append(person)
    if url == "contact.html":
        c = _college()
        graph.append({"@type": "ContactPage", "url": canon, "name": title, "about": {"@id": c["@id"]}})
    if graph:
        data = {"@context": "https://schema.org", "@graph": graph}
        js = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
        tags.append(f'<script type="application/ld+json">{js}</script>')
    return "\n".join(t for t in tags if t)


@lru_cache(maxsize=None)
def _size(path):
    try:
        from PIL import Image
        with Image.open(path) as im:
            return im.size
    except Exception:
        return None


def polish_images(page, r, out_dir):
    """Add decoding="async" to every image, loading="lazy" to images below the page hero, and
    width/height to local images so the browser can reserve space before they load."""
    main_at = page.find('<main id="main"')
    hero_end = page.find("</section>", main_at) if main_at > -1 else -1

    def fix(m):
        tag = m.group(0)
        pos = m.start()
        attrs = tag
        if " decoding=" not in attrs:
            attrs = attrs[:-1].rstrip("/").rstrip() + ' decoding="async">'
        above = pos < hero_end or 'class="logo-banner"' in tag
        if not above and " loading=" not in attrs:
            attrs = attrs[:-1] + ' loading="lazy">'
        if " width=" not in attrs:
            s = re.search(r'src="([^"]+)"', attrs)
            if s:
                src = s.group(1)
                if not src.startswith(("http:", "https:", "//", "data:")) and src.startswith(r) and "assets/" in src:
                    local = os.path.join(SRC, src[len(r):]) if r else os.path.join(SRC, src)
                    wh = _size(os.path.normpath(local))
                    if wh:
                        attrs = attrs[:-1] + f' width="{wh[0]}" height="{wh[1]}">'
        return attrs

    return re.sub(r"<img\b[^>]*>", fix, page)


def analytics_tag():
    p = (ANALYTICS or {}).get("provider", "")
    if not (PRODUCTION and p and ANALYTICS.get("src")):
        return ""
    if p == "plausible":
        return f'\n<script defer data-domain="{html.escape(ANALYTICS["domain"])}" src="{html.escape(ANALYTICS["src"])}"></script>'
    if p == "umami":
        return f'\n<script defer data-website-id="{html.escape(ANALYTICS["domain"])}" src="{html.escape(ANALYTICS["src"])}"></script>'
    return ""


# ---------------------------------------------------------------- files that used to load from the old website
# Documents from the old website that are NOT republished, because they contain personal phone numbers or personal
# e-mail addresses (staff directories in the handbooks and calendars, CVs, filled-in feedback forms). Links to them are
# removed. To publish one, prepare a copy without the personal details and link that instead.
WITHHELD = {
    "uploads/2023/12/2018-19-handbook.pdf", "uploads/2023/12/2019-20-Handbook.pdf", "uploads/2023/12/2020-21-handbook.pdf",
    "uploads/2023/12/2021-22-Handbook.pdf", "uploads/2023/12/2022-23-Handbook.pdf", "uploads/2026/06/Page-2026_27-06-2026-1.pdf",
    "uploads/2024/11/E_CALENDAR_Calender-2023-2-New.pdf", "uploads/2024/11/E_CALENDAR_Calender-2024-New-2.pdf",
    "uploads/2020/12/Fr.-Eldho-CV_latest.pdf", "uploads/2025/10/Anju-JB-Resume.pdf", "uploads/2026/06/cvtrial-2.pdf",
    "uploads/2017/10/1-CJC-Faculty-Profile.pdf", "uploads/2017/10/DR-GEORGE-SEBASTIAN-Profile.docx",
    "uploads/2023/11/1.4.1-Sample-Alumni.pdf", "uploads/2023/11/1.4.1-Sample-Employer.pdf", "uploads/2023/11/1.4.1-Sample-Parents.pdf",
    "uploads/2023/11/1.4.1-Sample-Students.pdf", "uploads/2023/11/1.4.1-Sample-Teachers.pdf",
}

_REMOTE = re.compile(r"https?://(?:www\.)?newmancollege\.ac\.in/((?:wp-content/)?uploads/[^\"'\s<>)]+)")
MISSING = set()


@lru_cache(maxsize=1)
def _aliases():
    try:
        with open(os.path.join(SRC, "assets", "uploads", "aliases.json")) as f:
            import json as _j
            return _j.load(f)
    except OSError:
        return {}


def local_path(remote_path):
    """uploads/2024/02/a.jpg -> assets/uploads/2024/02/a.jpg ; wp-content/uploads/2022/07/a.pdf -> assets/uploads/wp-content/2022/07/a.pdf"""
    p = remote_path.split("?")[0].split("#")[0]
    if p.startswith("wp-content/uploads/"):
        return "assets/uploads/wp-content/" + p[len("wp-content/uploads/"):]
    return "assets/" + p


def localise(page, r):
    """Point every photo and document at the copy stored in assets/uploads/. A full-size photo that never existed on the
    old site falls back to the photo already shown on the page."""
    import html as _h
    def sub(m):
        rel = local_path(_h.unescape(m.group(1)))
        rel = _aliases().get(rel, rel)
        if os.path.isfile(os.path.join(SRC, rel)):
            return r + rel
        MISSING.add(m.group(0))
        return m.group(0)
    # remove links to withheld documents (and list items that held only that link)
    for w in WITHHELD:
        esc = re.escape(w)
        page = re.sub(r'<li><a href="https?://(?:www\.)?newmancollege\.ac\.in/' + esc + r'"[^>]*>.*?</a></li>', "", page)
        page = re.sub(r'<a href="https?://(?:www\.)?newmancollege\.ac\.in/' + esc + r'"[^>]*>.*?</a>', "", page)
    page = page.replace('<ul class="ticks"></ul>', '<p class="meta">Available from the college office on request.</p>')
    page = _REMOTE.sub(sub, page)
    # data-full pointing at a missing original: use data-small instead
    def fix_full(m):
        tag = m.group(0)
        sm = re.search(r'data-small="([^"]+)"', tag)
        if not sm:
            return tag
        for attr in ("data-full", "src"):
            f = re.search(attr + r'="([^"]+)"', tag)
            if f and _REMOTE.match(f.group(1)):
                MISSING.discard(f.group(1))
                tag = tag.replace(f.group(0), f'{attr}="{sm.group(1)}"')
        return tag
    return re.sub(r"<[^>]+data-small=\"[^\"]+\"[^>]*>", fix_full, page)
