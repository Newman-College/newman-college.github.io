"""Pages that invite visitors to explore (college, 19 December 2026): the Programme finder for school students, the
Campus tour, and the research explorer on the Publications page (its chart and topics; the table is in pages_v4).
Their script is assets/explore.js, loaded only on these pages; everything is built from the site's own data."""
import json
import re
from collections import Counter

import build as B
from build import e, page_hero, layout, DEPARTMENTS, ORDER


def tc(s):
    """Title case, as the site gives every heading, menu and list of places (build.title_case_headings)."""
    return B.title_case_text([s])

# ---------------------------------------------------------------- Programme finder
# What each undergraduate programme is about, as weights (0-3) on a few interests. A programme added later without
# weights is left out of the finder (the build says so) until it is given some here.
TRAITS = {
    "words": "reading and writing", "culture": "literature, films and culture", "society": "how society and the economy work",
    "past": "history and heritage", "mind": "understanding people", "maths": "mathematics and logic",
    "matter": "how the physical world works", "chem": "chemistry and materials", "life": "living things",
    "field": "nature and the outdoors", "lab": "experiments", "business": "business and accounts",
    "money": "finance, markets and taxes", "community": "co-operatives and communities", "supply": "logistics and marketing",
}
PROGRAMME_TRAITS = {
    "BA (Hons) English": {"words": 3, "culture": 2, "society": 1},
    "BA (Hons) Malayalam": {"words": 3, "culture": 3},
    "BA (Hons) Economics": {"society": 3, "money": 2, "maths": 1, "business": 1},
    "BA (Hons) History": {"past": 3, "culture": 2, "society": 2, "field": 1},
    "BSc (Hons) Mathematics": {"maths": 3, "matter": 1},
    "BSc (Hons) Physics": {"matter": 3, "maths": 2, "lab": 2},
    "BSc (Hons) Chemistry": {"chem": 3, "lab": 3, "matter": 1},
    "BSc (Hons) Botany": {"life": 3, "field": 3, "lab": 1},
    "BSc (Hons) Zoology": {"life": 3, "lab": 2, "field": 2},
    "BSc (Hons) Psychology": {"mind": 3, "society": 1, "life": 1},
    "BCom (Hons) Finance and Taxation with Financial Markets": {"business": 3, "money": 3, "maths": 1},
    "BCom (Hons) Finance and Taxation with Co-operation": {"business": 3, "money": 2, "community": 2},
    "BCom (Hons) Co-operation with Financial Markets": {"community": 3, "money": 2, "business": 2},
    "BCom (Hons) Logistics Management with Marketing": {"supply": 3, "business": 2},
}
QUESTIONS = [
    ("Which subject did you enjoy most at school?", [
        ("English or Malayalam", {"words": 2, "culture": 1}), ("Mathematics", {"maths": 2}),
        ("Physics", {"matter": 2, "maths": 1}), ("Chemistry", {"chem": 2, "lab": 1}),
        ("Biology", {"life": 2}), ("History or social science", {"past": 1, "society": 1}),
        ("Accountancy or business studies", {"business": 2, "money": 1}), ("Economics", {"society": 1, "money": 1})]),
    ("Which free afternoon would you enjoy most?", [
        ("Reading a novel, or writing a story or a poem", {"words": 2, "culture": 1}),
        ("Solving a puzzle or a tricky problem", {"maths": 2}),
        ("Taking a gadget apart to see how it works", {"matter": 2, "lab": 1}),
        ("Trying things out in a kitchen or a lab", {"chem": 2, "lab": 1}),
        ("Watching birds and insects, or growing plants", {"life": 1, "field": 2}),
        ("Listening to a friend and helping them sort out a problem", {"mind": 2}),
        ("Visiting a museum or an old fort", {"past": 2, "culture": 1}),
        ("Running a stall at a fair and keeping its accounts", {"business": 2, "money": 1})]),
    ("Which question would you most want to answer?", [
        ("Why do people think and feel the way they do?", {"mind": 3}),
        ("Why do prices rise, and how should a government spend?", {"society": 2, "money": 1}),
        ("What happened in the past, and why does it matter now?", {"past": 3}),
        ("What are matter and the universe made of?", {"matter": 3}),
        ("How are medicines and new materials made?", {"chem": 3}),
        ("How do plants and animals live and survive?", {"life": 3}),
        ("How do co-operative banks and societies help a village?", {"community": 3}),
        ("How does a product travel from a factory to your door?", {"supply": 3}),
        ("How do the stock market and taxes work?", {"money": 2, "business": 1}),
        ("What makes a poem, a song or a film move people?", {"words": 2, "culture": 2})]),
    ("Where do you see yourself working one day?", [
        ("In a research laboratory or an industry", {"lab": 2, "matter": 1, "chem": 1}),
        ("In a school or a college, teaching", {"words": 1, "maths": 1, "past": 1, "life": 1}),
        ("In a bank, a finance company or a tax office", {"money": 2, "business": 1}),
        ("In the civil services or the government", {"society": 2, "past": 1}),
        ("In counselling, social work or healthcare", {"mind": 2, "life": 1}),
        ("In media, publishing or translation", {"words": 2, "culture": 1}),
        ("In forests, farms or the environment", {"field": 2, "life": 1}),
        ("In logistics, sales or a business of my own", {"supply": 2, "business": 1}),
        ("In co-operative banking or rural development", {"community": 2, "money": 1})]),
    ("How do you learn best?", [
        ("Experiments in the laboratory", {"lab": 2}), ("Field trips and work outdoors", {"field": 2}),
        ("Solving problems step by step", {"maths": 2}), ("Reading and discussing ideas", {"words": 1, "society": 1, "past": 1}),
        ("Projects with real people and real cases", {"mind": 1, "business": 1, "community": 1, "supply": 1}),
        ("Numbers, charts and data", {"money": 1, "maths": 1, "society": 1})]),
]


def finder_data():
    progs, missing = [], []
    for s in ORDER:
        d = DEPARTMENTS[s]
        later = [p[1] for p in d["programmes"] if p[0] in ("PG", "PhD")]
        for p in d["programmes"]:
            if p[0] != "UG":
                continue
            tr = PROGRAMME_TRAITS.get(p[1])
            if not tr:
                missing.append(p[1])
                continue
            note = p[2] if len(p) > 2 else ""
            kind = "Self-financing" if "self-financing" in note.lower() else ""
            progs.append({"n": p[1], "d": d["name"], "u": f"departments/{s}.html", "img": f"assets/photos/departments/{s}.jpg",
                          "k": kind, "t": tr, "next": later})
    if missing:
        print("programme finder: no interests given for", ", ".join(missing))
    return {"traits": TRAITS, "q": [{"q": tc(q), "o": [{"t": t, "w": w} for t, w in opts]} for q, opts in QUESTIONS], "p": progs,
            "h": {"best": tc("Your best matches"), "more": tc("Also worth a look")}}


def build_programme_finder():
    data = finder_data()
    n = len(data["p"])
    noscript = "".join(f'<li><a href="{{R}}{p["u"]}">{e(p["n"])}</a></li>' for p in data["p"])
    body = page_hero("Find your programme", ['<a href="{R}admissions.html">Admissions</a>', "Programme finder"],
                     f"Five quick questions about what you enjoy. We suggest the undergraduate programmes at Newman that fit you best, out of the {n} we offer.",
                     "", ["5 questions", "About 2 minutes"]) + f'''
<section class="section"><div class="wrap">
<div class="finder" data-finder aria-live="polite">
  <noscript><p>The programme finder needs JavaScript. Here are all our undergraduate programmes:</p><ul class="ticks">{noscript}</ul></noscript>
</div>
<p class="note finder-note">This is a starting point, not advice. Eligibility and the number of seats are set by MG University and published with the prospectus. Talk to the department or the <a href="{{R}}admissions.html#helpdesk">admission help desk</a> before you decide.</p>
</div></section>
<script type="application/json" id="finder-data">{json.dumps(data, ensure_ascii=False).replace("</", "<\\/")}</script>
<script src="{{R}}assets/explore.js" defer></script>'''
    st = "Programme finder find your programme which course suits me quiz career choose a degree " + " ".join(p["n"] for p in data["p"])
    layout("programme-finder.html", "Find your programme", body, "admissions",
           desc="Not sure which degree to choose? Answer five quick questions and see which undergraduate programmes at Newman College fit you best.",
           search_text=st)


# ---------------------------------------------------------------- Campus tour
# Photographs of each stop, by the facility's name (as on the Facilities page). Add more here as they come in.
TOUR_PHOTOS = {
    "Welcome to Newman": [("assets/photos/front-gate.jpg", "The front gate of Newman College"),
                          ("assets/photos/site/traditional-performance.jpg", "A traditional art form, with chenda drummers, in front of the college")],
    "Botanical garden": [("assets/photos/site/botanical-garden-path.jpg", "A path through the botanical garden")],   # the entrance photo (200 px) is too small
    "Arts and clubs": [("assets/photos/site/stage-dance.jpg", "Students performing a dance on stage"),
                       ("assets/photos/site/stage-group-performance.jpg", "A group performance on stage"),
                       ("assets/photos/site/pookalam.jpg", "Students making a pookalam, a floral carpet")],
}
ZONE_ICON = {"welcome": "✺", "learning": "▤", "sports": "◎", "green": "❦", "student-life": "⌂", "culture": "✦", "amenities": "☕"}


def tour_stops():
    from pages_v4 import FAC_GROUPS
    welcome = ("welcome", "Welcome", [("Welcome to Newman", [
        "A 26-acre campus at the doorstep of Idukki district in the Western Ghats.",
        "Founded in 1964, the first institution of higher education in Idukki district.",
        "Go from place to place with Next, or jump to any place from the list."], "about.html")])
    zones = [welcome] + [(k, t, items) for k, t, items in FAC_GROUPS]
    out = []
    for k, t, items in zones:
        stops = []
        for name, det, link in items:
            sid = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
            stops.append({"id": sid, "name": name, "det": list(det or []), "link": link, "photos": TOUR_PHOTOS.get(name, [])})
        out.append((k, t, stops))
    return out


def build_campus_tour():
    zones = tour_stops()
    total = sum(len(s) for k, t, s in zones)
    route, stages = "", ""
    for k, t, stops in zones:
        route += (f'<li class="tz tz-{k}"><span class="tz-h"><i aria-hidden="true">{ZONE_ICON.get(k, "•")}</i>{e(tc(t))}</span><ol>'
                  + "".join(f'<li><a href="#{s["id"]}" data-stop="{s["id"]}">{e(tc(s["name"]))}</a></li>' for s in stops) + "</ol></li>")
        for s in stops:
            if s["photos"]:
                pics = "".join(f'<img src="{{R}}{p}" alt="{e(a)}" loading="lazy" decoding="async"{"" if i == 0 else " hidden"}>' for i, (p, a) in enumerate(s["photos"]))
                dots = ("".join(f'<button type="button" class="tp-dot{" on" if i == 0 else ""}" aria-label="Photo {i + 1} of {len(s["photos"])}" data-pic="{i}"></button>'
                                for i in range(len(s["photos"])))) if len(s["photos"]) > 1 else ""
                fig = f'<figure class="tp tp-photo">{pics}{f"<div class=tp-dots>{dots}</div>" if dots else ""}</figure>'
            else:   # no photograph yet: the zone's mark, in its colour
                fig = f'<figure class="tp tp-art tz-{k}" aria-hidden="true"><span>{ZONE_ICON.get(k, "•")}</span><b>{e(tc(s["name"]))}</b></figure>'
            det = "<ul class='ticks'>" + "".join(f"<li>{e(x)}</li>" for x in s["det"]) + "</ul>" if s["det"] else ""
            more = f'<a class="btn ghost" href="{{R}}{s["link"]}">More about it</a>' if s["link"] else ""
            stages += (f'<article class="stop tz-{k}" id="{s["id"]}">{fig}<div class="stop-text"><p class="stop-zone">'
                       f'<i aria-hidden="true">{ZONE_ICON.get(k, "•")}</i>{e(tc(t))}</p><h2>{e(s["name"])}</h2>{det}{more}</div></article>')
    body = page_hero("Campus tour", ['<a href="{R}campus-life.html">Campus Life</a>', "Campus tour"],
                     "Walk through the 26-acre campus from your phone: classrooms and laboratories, the gardens, sports, student support and everyday amenities.",
                     "", [f"{total} places", f"{len(zones) - 1} areas"]) + f'''
<section class="section tour-sec"><div class="wrap tour" data-tour>
<nav class="tour-route" aria-label="Places on the tour"><details open><summary>All places <small>({total})</small></summary><ol class="tz-list">{route}</ol></details></nav>
<div class="tour-stage">{stages}
<div class="tour-nav"><button type="button" class="btn ghost" data-prev>Previous</button><span class="tour-pos" aria-live="polite"></span><button type="button" class="btn" data-next>Next place</button></div>
</div>
</div></section>
<script src="{{R}}assets/explore.js" defer></script>'''
    st = "Campus tour explore the campus virtual tour walk " + " ".join(s["name"] + " " + " ".join(s["det"]) for k, t, ss in zones for s in ss)
    layout("campus-tour.html", "Campus tour", body, "campus",
           desc="Take a tour of the 26-acre Newman College campus in Thodupuzha: laboratories, library, gardens, sports, student support and amenities.",
           search_text=st)


# ---------------------------------------------------------------- research explorer (on the Publications page)
TOPIC_STOP = set("""a an and the of in on for to with by from at as into its their this that these those is are was were be been using use based
study studies analysis review approach effect effects role new novel some various among between towards toward via under over within case
evaluation assessment investigation comparative comparison impact impacts influence perspective perspectives aspects aspect application
applications properties characterization characterisation synthesis structural structure development system systems method methods model
models india indian kerala district selected special reference through during after before two three one first second paper research
analytical theoretical experimental behaviour behavior performance level levels factors factor towards students study's article
articles journal process processes""".split())


def pub_topics(pubs, n=18):
    """The words that recur most in the titles, for the topic buttons (a word must be in at least four titles)."""
    c = Counter()
    for p in pubs:
        words = {w for w in re.findall(r"[a-z][a-z\-]{3,}", p["title"].lower()) if w not in TOPIC_STOP}
        c.update(words)
    return [(w, k) for w, k in c.most_common(80) if k >= 4][:n]


def research_explorer(pubs):
    topics = pub_topics(pubs)
    chips = "".join(f'<button type="button" class="topic" data-topic="{e(w)}">{e(w)}<small>{k}</small></button>' for w, k in topics)
    return f'''<div class="rx" data-rx>
<div class="rx-chart"><div class="rx-head"><h2>Publications by year</h2><p class="meta">Choose a year to see its papers. The chart follows the school, department, type and search you choose below.</p></div>
<div class="rx-bars" role="group" aria-label="Publications by year"></div></div>
<div class="rx-topics"><h2>Topics</h2><p class="meta">Words that come up most often in the titles.</p><div class="topic-cloud">{chips}</div></div>
</div>'''


def explorer_script():
    return '<script src="{R}assets/explore.js" defer></script>'
