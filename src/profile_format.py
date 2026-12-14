# -*- coding: utf-8 -*-
"""One format for publications and for talks and seminars, on every teacher's profile.

    Publication:      Authors, Title, Journal or conference, Vol. 12, 2024.
    Talk or seminar:  Event, Title of the talk, Invited talk, 2024.

The title is in italics; the volume and the talk's title are left out when there is none.
The same format is used by the admin panel's preview (admin/app/lib.js formatPub, formatTalk).

normalize_pub() and split_other() also bring the entries written before this format into it
(the volume inside the journal's name, abbreviated journal names, talks written as sentences).
Both can be run again on tidy entries without changing them."""
import re
from html import escape as _e

TALK_LABELS = {"invited": "Invited talk", "paper": "Paper presented", "poster": "Poster presented",
               "resource": "Resource person", "chair": "Session chair", "panel": "Panellist",
               "organised": "Organiser", "attended": "Participation", "training": "Participation", "other": ""}


def _s(x):
    return str(x if x is not None else "").strip()


def _join(pieces):
    """Pieces joined with commas, ending in one full stop. No comma after a piece that ends in ? or !"""
    def plain(x):
        return re.sub(r"<[^>]+>|\*", "", x)
    out = ""
    for p in pieces:
        if not out:
            out = p
        else:
            out += (" " if plain(out).endswith(("?", "!")) else ", ") + p
    return out if not out or plain(out).endswith((".", "?", "!")) else out + "."


# Teachers' own entries are tidied the same way on the website and in the admin's preview (lib.js formatPub):
# no comma or colon left at the end of a field, no second "Vol." when the volume was typed as "Vol. 12", and a month
# typed in the volume box ("July") goes with the year ("July 2024") rather than after "Vol.".
_MONTH = re.compile(r"(?:jan|feb|mar|apr|may|jun|jul|aug|sep|sept|oct|nov|dec)[a-z]*\.?", re.I)


def _field(x):
    return re.sub(r"[\s,;:]+$", "", _s(x))


def pub_parts(p):
    a, t, v, vol, y = (_field(p.get(k)) for k in ("authors", "title", "venue", "volume", "year"))
    vol = re.sub(r"^vol(?:ume)?\.?\s*", "", vol, flags=re.I)
    if _MONTH.fullmatch(vol):
        y, vol = (f"{vol} {y}" if y else vol), ""
    return a, t, v, vol, y


# The kind of a publication, for the Publications page's Type column, from the tidied entry alone (so the
# website's own data and the database give the same answer): a DOI with an ISBN (Springer 10.1007/978-…,
# Elsevier 10.1016/b978-…), editors in the venue or the authors, or a venue that ends with a book publisher.
_CONFERENCE = ("conference", "proceedings", "symposium", "workshop", "congress", "seminar", "icm", "isit", "itw")
_BOOK_WORDS = ("book", "chapter", "edited", "isbn", "handbook")
_PUBLISHERS = {"Springer", "Elsevier", "Wiley", "CRC Press", "Routledge", "IGI Global", "Taylor & Francis", "Taylor and Francis",
               "Bentham Science", "Apple Academic Press", "De Gruyter"}
_PUBLISHER_WORD = re.compile(r"\b(Press|Publishers|Publishing|Publications|Publication|Books|Prakashan)$")
def pub_kind(p):
    """'Journal', 'Conference', 'Book or chapter', or '' when the entry names no journal, conference or book."""
    a, t, v, vol, y = pub_parts(p)
    if not v:
        return ""
    vl = v.lower()
    if any(k in vl for k in _CONFERENCE):
        return "Conference"
    parts = [x.strip() for x in v.split(",")]
    if len(parts) == 1 and v in _PUBLISHERS and re.search(r"\barticle\b", t, re.I):
        return "Journal"                                  # "Research article in an Elsevier journal": the journal is not named yet
    if re.search(r"/b?978-", _s(p.get("doi"))) or "(eds." in v or a.endswith("(eds.)") \
            or any(x in _PUBLISHERS or _PUBLISHER_WORD.search(x) for x in parts) or any(k in vl for k in _BOOK_WORDS):
        return "Book or chapter"
    return "Journal"


def pub_html(p, doi=None):
    a, t, v, vol, y = pub_parts(p)
    title = _e(t)
    if doi:
        title = f'<a href="https://doi.org/{_e(doi)}" target="_blank" rel="noopener">{title}</a>'
    pieces = ([_e(a)] if a else []) + ([f"<i>{title}</i>"] if t else []) + ([_e(v)] if v else []) \
        + ([f"Vol. {_e(vol)}"] if vol else []) + ([_e(y)] if y else [])
    return _join(pieces)


def pub_text(p):
    """The same line as plain text, the title between asterisks (for checking)."""
    a, t, v, vol, y = pub_parts(p)
    return _join(([a] if a else []) + ([f"*{t}*"] if t else []) + ([v] if v else []) + ([f"Vol. {vol}"] if vol else []) + ([y] if y else []))


def talk_label(kind):
    k = _s(kind)
    return TALK_LABELS.get(k, k)


# The kind of programme (the teachers' form and the admin panel list the same, in the same order). Shown after the
# event in brackets only when the event's name does not already say it: "STAM 20, MA College (conference), …".
TALK_KINDS = [  # (key, label in the form, words in the line)
    ("conference", "Conference", "conference"),
    ("seminar", "Seminar", "seminar"),
    ("webinar", "Webinar", "webinar"),
    ("symposium", "Symposium", "symposium"),
    ("workshop", "Workshop", "workshop"),
    ("fdp", "Faculty Development Programme (FDP)", "faculty development programme"),
    ("fip", "Faculty Induction Programme (FIP)", "faculty induction programme"),
    ("refresher", "Refresher Course", "refresher course"),
    ("orientation", "Orientation Programme", "orientation programme"),
    ("stc", "Short-Term Course", "short-term course"),
    ("training", "Training programme", "training programme"),
    ("summer", "Summer school", "summer school"),
    ("winter", "Winter school", "winter school"),
    ("certificate", "Certificate course", "certificate course"),
    ("online", "Online course (SWAYAM, NPTEL, MOOC)", "online course"),
    ("panel", "Panel discussion", "panel discussion"),
    ("talk", "Invited lecture or talk", ""),
]
KIND_WORDS = {
    "conference": r"conference|congress|summit", "seminar": r"seminar", "webinar": r"webinar|web seminar",
    "symposium": r"symposium", "workshop": r"workshop", "fdp": r"faculty development|\bFDP\b", "fip": r"induction|\bFIP\b",
    "refresher": r"refresher", "orientation": r"orientation", "stc": r"short[- ]term|\bSTC\b", "training": r"training",
    "summer": r"summer school", "winter": r"winter school", "certificate": r"certificate course",
    "online": r"\bMOOC\b|SWAYAM|NPTEL|online course|coursera", "panel": r"panel", "talk": r"",
}
_GUESS = ["online", "refresher", "fip", "orientation", "fdp", "stc", "webinar", "symposium", "seminar", "conference",
          "workshop", "summer", "winter", "certificate", "training", "panel"]


def guess_kind(event):
    """The kind of programme from the event's name, or ''."""
    for k in _GUESS:
        if re.search(KIND_WORDS[k], _s(event), re.I):
            return k
    return ""


def kind_note(event, kind):
    """What to add in brackets after the event: '' when the name already says the kind (or for a talk)."""
    k, ev = _s(kind), _s(event)
    if not k:
        return ""
    if k in KIND_WORDS:
        if not KIND_WORDS[k] or re.search(KIND_WORDS[k], ev, re.I):
            return ""
        return next(w for key, label, w in TALK_KINDS if key == k)
    if k.lower() in ev.lower():                            # a kind the teacher typed
        return ""
    return k if re.match(r"^[A-Z]{2,}\b", k) else k[0].lower() + k[1:]


# A title typed in quotes inside the event ("Refresher course on the theme “One Health”") becomes the title, in italics;
# if the same title was also typed as the title, the quoted copy is dropped. Other quotes become single quotes.
QUOTED_IN_EVENT = re.compile(r"\s*[,:\-–]?\s*(?:(?:on|with)\s+(?:the\s+)?(?:theme|topic|title|subject)|on|titled|entitled|theme|topic)?\s*[:\-–]?\s*[“\"]([^”\"]+)[”\"]?\s*$", re.I)


def split_quoted_event(ev, ti):
    m = QUOTED_IN_EVENT.search(ev)
    if m and ev[:m.start()].strip():
        q = m.group(1).strip()
        if not ti:
            return ev[:m.start()].strip(), q
        if q.lower() == ti.lower():
            return ev[:m.start()].strip(), ti
    ev = re.sub(r"[“\"]([^”\"]*)[”\"]", r"‘\1’", ev)
    return re.sub(r"[“\"]([^”\"]*)$", r"‘\1’", ev), ti          # a quote typed without its closing quote


def talk_parts(t):
    ev, ti = split_quoted_event(_s(t.get("event")), _s(t.get("title")))
    note = kind_note(ev, t.get("kind"))
    return (f"{ev} ({note})" if ev and note else ev), ti, talk_label(t.get("type")), _s(t.get("year") or t.get("date"))


def talk_html(t):
    ev, ti, kind, y = talk_parts(t)
    return _join(([_e(ev)] if ev else []) + ([f"<i>{_e(ti)}</i>"] if ti else []) + ([_e(kind)] if kind else []) + ([_e(y)] if y else []))


def talk_text(t):
    ev, ti, kind, y = talk_parts(t)
    return _join(([ev] if ev else []) + ([f"*{ti}*"] if ti else []) + ([kind] if kind else []) + ([y] if y else []))


# ----------------------------------------------------------------------------- publications
# Journal names written in short (PubMed style) and venues that carried the volume, issue or pages.
# Each becomes (journal, volume); the issue and the pages are not part of the format.
VENUE_FIX = {
    "Navigating the Future: Integrating Ecology, Sustainable Development and Global Economic Growth (ISBN 978-1-105-89284-4)": ("Navigating the Future: Integrating Ecology, Sustainable Development and Global Economic Growth (eds. Krishnakumar M. V., Xavier Kurian P., Bany Joy)", ""),
    "Navigating the Future: Integrating Ecology, Sustainable Development and Global Economic Growth": ("Navigating the Future: Integrating Ecology, Sustainable Development and Global Economic Growth (eds. Krishnakumar M. V., Xavier Kurian P., Bany Joy)", ""),
    "Arch Physiol Biochem. 121 (1): 1-12": ("Archives of Physiology and Biochemistry", "121"),
    "Biochem Biophys Rep. 10:46–51": ("Biochemistry and Biophysics Reports", "10"),
    "Biochem Cell Biol. 91(5): 350-356": ("Biochemistry and Cell Biology", "91"),
    "Biochem Cell Biol. 93(1):47-53": ("Biochemistry and Cell Biology", "93"),
    "Biochem Cell Biol. 96(4): 433-440": ("Biochemistry and Cell Biology", "96"),
    "Biomed J. 40 (2): 94–100": ("Biomedical Journal", "40"),
    "Can J Physiol Pharmacol. 94(9): 1015-1022": ("Canadian Journal of Physiology and Pharmacology", "94"),
    "Cell Mol Neurobiol. 30(4):599-606": ("Cellular and Molecular Neurobiology", "30"),
    "Chem Biol Interact. 201(1-3): 39-48": ("Chemico-Biological Interactions", "201"),
    "Current Trends in Biotechnology and Pharmacy. 15 (3) 233-240": ("Current Trends in Biotechnology and Pharmacy", "15"),
    "ECS Trans. 107, 799": ("ECS Transactions", "107"),
    "Fetal Pediatr Pathol. 30(5):338-49": ("Fetal and Pediatric Pathology", "30"),
    "IJBP. 4(3): 000162": ("International Journal of Biochemistry & Physiology", "4"),
    "Indian J Biochem Biophys. 46(2):166-71": ("Indian Journal of Biochemistry and Biophysics", "46"),
    "Int. J. Neurosci. 123(2):80-8": ("International Journal of Neuroscience", "123"),
    "Int. J.Bioassays. 6.01: 5218-5223": ("International Journal of Bioassays", "6"),
    "Int.J.Bio.Pharm.Res. 8 (8): 2749-2757": ("International Journal of Biological & Pharmaceutical Research", "8"),
    "J Biomed Nanotechnol. 10 (4), 622-631(10)": ("Journal of Biomedical Nanotechnology", "10"),
    "J Biomed Sci. 15(5):623-31": ("Journal of Biomedical Science", "15"),
    "J Biomed Sci. 17(1): 7": ("Journal of Biomedical Science", "17"),
    "J Biomed Sci. 18:31": ("Journal of Biomedical Science", "18"),
    "J Mol Neurosci. 43(3): 350-7": ("Journal of Molecular Neuroscience", "43"),
    "J Nutr Biochem. 26(10):1041-9": ("The Journal of Nutritional Biochemistry", "26"),
    "J Virol 94: e01692-19": ("Journal of Virology", "94"),
    "J. Pediatr Neonatal Biol. 1 (2): 1-5": ("Journal of Pediatrics and Neonatal Biology", "1"),
    "Materials Today: Proceedings. 43: 6, 3956-3960": ("Materials Today: Proceedings", "43"),
    "Med Hypotheses. 76(1):138-40": ("Medical Hypotheses", "76"),
    "Mol Cell Biochem. 343: 1- 11": ("Molecular and Cellular Biochemistry", "343"),
    "Mol Cell Biochem. 354(1-2):151-60": ("Molecular and Cellular Biochemistry", "354"),
    "Neurochem Int. 61(3):302-9": ("Neurochemistry International", "61"),
    "Neurochem Res. 34(9):1535-41": ("Neurochemical Research", "34"),
    "Neurochem Res. 37(3):629-38": ("Neurochemical Research", "37"),
    "Neurochem Res. 38(2):389-97": ("Neurochemical Research", "38"),
    "Neurochem Res. 40(1):216-25": ("Neurochemical Research", "40"),
    "Neurol Sci. 34(3):287-96": ("Neurological Sciences", "34"),
    "Neurosci Lett. 483: 23–27": ("Neuroscience Letters", "483"),
    "Neurosci Lett. 502(3):129-32": ("Neuroscience Letters", "502"),
    "Neuroscience. 236:253-61": ("Neuroscience", "236"),
    "Nutr Res. 35(9):823-33": ("Nutrition Research", "35"),
    "Pharmacol Biochem Behav. 95: 216 – 222": ("Pharmacology Biochemistry and Behavior", "95"),
    "Respir Physiol Neurobiol. 172 (3):147-153": ("Respiratory Physiology & Neurobiology", "172"),
    "Respir Physiol Neurobiol. 180(1):8-13": ("Respiratory Physiology & Neurobiology", "180"),
    "Vistas- A Multidisciplinary Res. J. 1-5": ("Vistas: A Multidisciplinary Research Journal", ""),
    "JAMB. 1(1): 72-79": ("JAMB", "1"),
    "Special Issue on Emerging Trends in Science and Technology, Vol. 7 No. 2": ("Special Issue on Emerging Trends in Science and Technology", "7"),
    "Special Issue on Innovations for Sustainable Futures, Vol. 6 No. 2": ("Special Issue on Innovations for Sustainable Futures", "6"),
    "Special Issue on Innovations for Sustainable Futures: Bridging Technology and Environmental Conservation":
        ("Special Issue on Innovations for Sustainable Futures: Bridging Technology and Environmental Conservation", ""),
    # conferences written in short
    "IEEE ISIT, Istanbul": ("IEEE International Symposium on Information Theory (ISIT), Istanbul", ""),
    "SPCOM, Bangalore": ("International Conference on Signal Processing and Communications (SPCOM), Bangalore", ""),
    "Allerton Conference, Illinois": ("Annual Allerton Conference on Communication, Control, and Computing, Illinois", ""),
    "Coding Theory and Applications, Springer LNCS": ("Coding Theory and Applications (ICMCTA 2017), Lecture Notes in Computer Science", "10495"),
    "IJPCL": ("Indian Journal of Postcolonial Literatures", ""),
    "Lecture Notes in Networks and Systems": ("Proceedings of the 15th International Conference on Soft Computing and Pattern Recognition (SoCPaR 2023), "
                                              "Lecture Notes in Networks and Systems, Springer", ""),
    "preprint, arXiv": ("arXiv (preprint)", ""),
    "preprint, SSRN Electronic Journal": ("SSRN (preprint)", ""),
    "National Seminar on Green Perceptions (St. Paul's College, Kalamassery & CUSAT)": ("National Seminar on Green Perceptions, St. Paul's College, Kalamassery and CUSAT", ""),
    # one book or journal, written two ways: one name, with its publisher
    "Paschimaghattam: Jeevanam, Athijeevanam": ("Pashchimaghattam: Jeevanam, Athijeevanam, Jeevan Books", ""),
    "Conservation, Development and Displacement": ("Conservation, Development and Displacement, Scholars' Press", ""),
    "Land Rights, Conservation and People": ("Land Rights, Conservation and People, Notion Press", ""),
    "Ecology Environment and Conservation": ("Ecology, Environment and Conservation", ""),
    "International Journal of Multicultural Literature": ("International Journal on Multicultural Literature", ""),
    "Applications of Biopolymers in Science, Biotechnology and Engineering": ("Applications of Biopolymers in Science, Biotechnology, and Engineering, Wiley", ""),
    "chapter in The Art of Life: Essential Skills for a Meaningful Journey": ("The Art of Life: Essential Skills for a Meaningful Journey, Jeevan Books", ""),
    "Thudi (Kannur University research journal)": ("Thudi", ""),
    "Ikkeesveen Sadi ke Vividh Sahitya Vimarsh (Geena Prakashan), book chapter": ("Ikkeesveen Sadi ke Vividh Sahitya Vimarsh, Geena Prakashan", ""),
    "Book, Book Publisher International (ISBN 978-81-19761-35-9)": ("Book Publisher International", ""),
    "Book (ISBN 9789388951371)": ("", ""),
    "Book (ISBN 9789388951999)": ("", ""),
    "book chapter": ("", ""),
    "Navigating the Future: Integrating Ecology, Sustainable Development and Global Economic Growth (ISBN 978-1-105-89284-4)":
        ("edited by Krishnakumar M. V., Xavier Kurian P. and Bany Joy", ""),
    "Navigating the Future: Integrating Ecology, Sustainable Development and Global Economic Growth (edited book)":
        ("Navigating the Future: Integrating Ecology, Sustainable Development and Global Economic Growth (eds. Krishnakumar M. V., Xavier Kurian P., Bany Joy)", ""),
    "The Fragile Web: Climate Change, Biodiversity, Ecosystem Health and Sustainability (ISBN 978-1-105-48642-5)":
        ("edited by Brilliant R. and Vincy M. V.", ""),
    "Man, Nature and Sustainability (Scholars' Press), pp. 174–183": ("Man, Nature and Sustainability, Scholars' Press", ""),
}

# Chapters listed as "Springer eBooks" or by the book series: the book, from the chapter's DOI (checked with Crossref).
BOOK_BY_DOI = {
    "10.1007/978-3-031-81896-7": "Plant Nanotechnology: Fundamentals and Methodologies, Springer",
    "10.1007/978-3-031-84643-4": "Nanomaterial Green Synthesis, Springer",
    "10.1007/978-3-031-90506-3": "Nanotechnology Applications in Modern Agriculture, Springer",
    "10.1007/978-3-031-90766-1": "Green Nanotechnology Applications for Ecosystem Sustainability, Springer",
    "10.1007/978-3-031-56011-8": "Plant Quarantine Challenges under Climate Change Anxiety, Springer",
    "10.1007/978-981-97-4300-1": "Handbook of Advanced Biomass Materials for Environmental Remediation, Springer",
    "10.1007/978-981-96-9501-0": "Green Chemistry Methods for Producing Biopolymeric Nanomaterials, Springer",
    "10.1007/978-981-95-4216-1": "Nanotechtonics, Springer",
    "10.1007/978-3-031-35828-9": "Artificial Intelligence and Transforming Digital Marketing, Springer",
    "10.1007/978-981-99-5245-8": "Sustainable Utilization and Conservation of Plant Genetic Diversity, Springer",
    "10.1007/978-981-99-6727-8": "Handbook of Biomass, Springer",
    "10.1007/978-981-19-0710-4": "Handbook of Biopolymers, Springer",
    "10.1016/b978-0-443-36619-2": "Microbial Exopolysaccharides, Elsevier",
    "10.1016/b978-0-443-26733-8": "Processing of Nanocellulose and Nanocellulose-Based Composites, Elsevier",
    "10.1016/b978-0-323-99452-1": "Handbook of Thermosetting Foams, Aerogels, and Hydrogels, Elsevier",
    "10.1016/b978-0-323-99856-7": "Handbook of Natural Polymers, Volume 2, Elsevier",
    "10.1016/b978-0-443-40559-4": "Diabetes and Alzheimer's Disease, Elsevier",
    "10.1016/b978-0-443-34178-6": "Harnessing Quorum Quenching for Disease Management, Elsevier",
    "10.1016/b978-0-443-13332-9": "Nanofertilizer Delivery, Effects and Application Methods, Elsevier",
    "10.1002/9781119783473": "Applications of Biopolymers in Science, Biotechnology, and Engineering, Wiley",
    "10.1002/9781394234318": "Novel Anti-Corrosion and Anti-Fouling Coatings and Thin Films, Wiley",
}
_SERIES = re.compile(r"^(chapter in )?(Springer|Elsevier|Wiley) eBooks$|^chapter in (Materials Horizons|Smart Nanomaterials Technology|Engineering Materials|"
                     r"Studies in Systems, Decision and Control|Sustainable Development and Biodiversity) \(Springer\)$")

# Authors written as notes rather than as a list
AUTHOR_FIX = {
    "Anju T. R. (editor); chapters by Cintil Jose Chirayil, Alex Joseph, Cincy George, Anu Mary Joseph and others":
        "Jameel M. Al-Khayri, Anju T. R., Shri Mohan Jain (eds.)",
    "S. B. Bernadsha et al., N. J. Simi": "S. B. Bernadsha et al. (including N. J. Simi)",
    "Anju T. R., Peeysh KT, Paulose CS": "Anju T. R., Peeyush KT, Paulose CS",
    "Dr. Sr. Noel Rose (editor)": "Noel Rose (ed.)",
    "Sabu Thomas, Mahesh Hosur, Daniel Pasquini, Cintil Jose Chirayil": "Sabu Thomas, Mahesh Hosur, Daniel Pasquini, Cintil Jose Chirayil (eds.)",
    "Sabu Thomas, A. R. Ajitha, Cintil Jose Chirayil, Bejoy Thomas": "Sabu Thomas, A. R. Ajitha, Cintil Jose Chirayil, Bejoy Thomas (eds.)",
    "Celine Mylx LI, Guangzhe Frank Yuan, Edward K. S. Wang, Vedat Şar, Stanley Kam Ki Lam, Marc Eric S. Reyes et al.":
        "Celine Mylx Li, Guangzhe Frank Yuan, Edward K. S. Wang, Vedat Şar, Stanley Kam Ki Lam, Marc Eric S. Reyes et al.",
    "Celine Mylx LI, Guangzhe Frank Yuan, Stanley Kam Ki Lam, Marc Eric S. Reyes, Edo Sebastian Jaya, Firdaus Mukhtar et al.":
        "Celine Mylx Li, Guangzhe Frank Yuan, Stanley Kam Ki Lam, Marc Eric S. Reyes, Edo Sebastian Jaya, Firdaus Mukhtar et al.",
    "Hong Wang Fung, Stanley Kam Ki Lam, Celine Mylx LI, Cherry Tin Yan Cheung, Marc Eric S. Reyes, Edo Sebastian Jaya et al.":
        "Hong Wang Fung, Stanley Kam Ki Lam, Celine Mylx Li, Cherry Tin Yan Cheung, Marc Eric S. Reyes, Edo Sebastian Jaya et al.",
}

TITLE_FIX = {
    "Articles in Navigating the Future: Integrating Ecology, Sustainable Development and Global Economic Growth (edited by Dr. Krishnakumar M. V., Mr. Xavier Kurian P. and Dr. Bany Joy)":
        "Articles in Navigating the Future: Integrating Ecology, Sustainable Development and Global Economic Growth",
    "Article in The Fragile Web: Climate Change, Biodiversity, Ecosystem Health and Sustainability (edited by Brilliant R. and Vincy M. V.)":
        "Article in The Fragile Web: Climate Change, Biodiversity, Ecosystem Health and Sustainability",
}


# The same work, listed with fewer details in one profile than in another: the full entry.
SAME_AS = {
    "Innovative Strategies for Sustainable Agriculture: The Role of Integrated Farming System":
        {"authors": "Alison Shaji Jacob, Souji S., Jisha Jacob", "title": "Innovative strategies for sustainable agriculture: the role of integrated farming system",
         "venue": "African Journal of Biomedical Research", "volume": "27", "year": "2024"},
}
# Listed twice in a profile: once in full and once again as below. These are left out.
DROP_TITLES = {
    "Eco-anxiety without borders",                                      # in full: Eco-Anxiety Without Borders: A Cross-National Study ... (2025)
    "Synthetic biopolymers: properties, fabrication and applications",   # in full: Synthetic Biopolymers (Wiley, 2024)
}


def tidy_authors(a):
    a = _s(a)
    a = AUTHOR_FIX.get(a, a)
    a = re.sub(r"\s+and co-authors$", " et al.", a)
    a = re.sub(r"\s*\(co-author\)$", " et al.", a)
    a = re.sub(r"\s*\((?:editor|ed\.)\)$", " (ed.)", a)
    a = re.sub(r"\s*\((?:editors|eds\.)\)$", " (eds.)", a)
    a = re.sub(r"\b([A-Z])\.(?=[A-Z])", r"\1. ", a)          # C.M. Sreejit -> C. M. Sreejit

    def name(n):
        words = n.split(" ")
        if len(words) < 2:
            return n
        out = []
        for w in words:
            if re.fullmatch(r"[A-Z]", w):                         # Naijil G -> Naijil G.
                w += "."
            elif re.fullmatch(r"[A-Z]{2,3}", w):                  # Paulose CS -> Paulose C. S.
                w = " ".join(c + "." for c in w)
            out.append(w)
        return " ".join(out)
    return ", ".join(name(n) for n in a.split(", "))


def tidy_title(t):
    t = _s(t)
    t = TITLE_FIX.get(t, t)
    t = re.sub(r"\s*\((?:book|edited book|co-editor)\)$", "", t)
    return re.sub(r"\s{2,}", " ", t)


def _book_from_doi(doi):
    d = _s(doi).lower()
    for prefix, book in BOOK_BY_DOI.items():
        if d.startswith(prefix.lower()):
            return book
    return None


def tidy_venue(v, doi=None):
    """(venue, volume, doi found in the venue)"""
    v = _s(v)
    found = None
    m = re.search(r"\s*\(doi:\s*([^)\s]+)\)", v)
    if m:
        found, v = m.group(1), (v[:m.start()] + v[m.end():]).strip()
    if v in VENUE_FIX:
        name, vol = VENUE_FIX[v]
        return name, vol, found
    if _SERIES.match(v):
        book = _book_from_doi(doi or found)
        if book:
            return book, "", found
    v = re.sub(r"\s*\(ISBN[^)]*\)", "", v)
    v = re.sub(r"\s*\(UGC-CARE\)$", "", v)
    if v in VENUE_FIX:                                                # the same venue, once its ISBN is taken off
        name, vol = VENUE_FIX[v]
        return name, vol, found
    m = re.match(r"^chapter in (.+?) \(([^()]+)\)$", v)                 # chapter in Handbook of Biomass (Springer)
    if m:
        return f"{m.group(1)}, {m.group(2)}", "", found
    v = re.sub(r"^chapter in ", "", v)
    m = re.match(r"^(.+?) \((Scholars' Press|Selvi Publications|Soba Publications|Authors Press|Edinburgh University Press|"
                 r"Cambridge Scholars Publishing)\)$", v)                 # Book (Publisher) -> Book, Publisher
    if m:
        return f"{m.group(1)}, {m.group(2)}", "", found
    m = re.match(r"^(.*[A-Za-z)]),\s*(\d{1,4})(?:\s*\([^)]*\))?(?:\s*[:,]\s*[A-Za-z]?[\d–-]+)?$", v)   # Journal, 10(4): 1–9
    if m:
        return m.group(1), m.group(2), found
    return v, "", found


def normalize_pub(x, doi=None):
    """A publication as {authors, title, venue, volume, year} (with doi when there is one); None for one listed twice."""
    if isinstance(x, dict):
        a, t, v, y = x.get("authors"), x.get("title"), x.get("venue"), x.get("year")
        vol, doi = _s(x.get("volume")), _s(x.get("doi")) or doi
    else:
        a, t, v, y, vol = (list(x) + ["", "", "", "", ""])[:5]
        vol = _s(vol)
    if _s(t) in DROP_TITLES:
        return None
    if _s(t) in SAME_AS:
        out = dict(SAME_AS[_s(t)])
        if doi:
            out["doi"] = _s(doi)
        return out
    venue, vol2, found = tidy_venue(v, doi)
    out = {"authors": tidy_authors(a), "title": tidy_title(t), "venue": venue, "volume": vol or vol2, "year": _s(y)}
    if doi or found:
        out["doi"] = _s(doi or found)
    # An edited book never links to one of its chapters: a chapter can carry the book's own title, so a
    # look-up by title could otherwise hand the editors' entry a chapter's DOI.
    if out["authors"].endswith("(eds.)") and re.search(r"(_\d+|\.ch\d+)$", out.get("doi", "")):
        del out["doi"]
    return out


# ----------------------------------------------------------------------------- talks and other activities
def _t(event, kind, year="", title=""):
    return {"event": event, "title": title, "type": kind, "year": year}


RAMANUJAN = "Ramanujan College, University of Delhi"
ARM = "Refresher Course in Advanced Research Methodology, " + RAMANUJAN

# Lines written before this format: each becomes talks (the event first) and lines of other activities.
# A line not listed here is kept as it is, as an activity.
OTHER_TO_TALKS = {
    "Faculty induction programme (2021) and refresher course in advanced research methodology, Ramanujan College, University of Delhi (2022)":
        [_t("Faculty Induction Programme, " + RAMANUJAN, "attended", "2021"), _t(ARM, "attended", "2022")],
    "Took part in preparing the FYUGP syllabus of Mahatma Gandhi University": ["Took part in preparing the FYUGP syllabus of Mahatma Gandhi University."],
    "11 extension activities (2019–2023)": ["11 extension activities, 2019–2023."],
    "6 conference presentations": ["Six conference presentations."],
    "2 book chapters": ["Two book chapters."],
    "Resource person, workshops on quantitative data analysis, Mount Carmel College (2025, 2026)":
        [_t("Workshop on Quantitative Data Analysis, Mount Carmel College", "resource", "2025"),
         _t("Workshop on Quantitative Data Analysis, Mount Carmel College", "resource", "2026")],
    "Twelve years of teaching experience": ["12 years of teaching experience."],
    "Resource person, Floresco Lecture Series, Mar Thoma College, Malappuram": [_t("Floresco Lecture Series, Mar Thoma College, Malappuram", "resource")],
    "Resource person, national seminar on biodiversity and the importance of kavu (sacred groves), organised with the Kerala Forest Department and the National and State Medicinal Plant Boards":
        [_t("National Seminar on Biodiversity and the Importance of Kavu (Sacred Groves), with the Kerala Forest Department and the National and State Medicinal Plant Boards", "resource")],
    "Research paper writing, Research Foundation of India, 2025": [_t("Research Paper Writing, Research Foundation of India", "attended", "2025")],
    "FDPs on statistical applications and data analytics, SRM Institute of Science and Technology, 2024": [],   # the same programme is listed in full
    "Coordinator, KSCSTE-supported World Ozone Day seminar (2019)": [_t("World Ozone Day Seminar, supported by KSCSTE", "organised", "2019")],
    "4 conference presentations": ["Four conference presentations."],
    "3 book chapters": ["Three book chapters."],
    "Resource person and jury member, International Conference on Medical Biotechnology (ICoMB 2026), Amity University, Noida (January 2026)":
        [_t("International Conference on Medical Biotechnology (ICoMB 2026), Amity University, Noida", "Resource person and jury member", "2026")],
    "Invited speaker, national seminar on materials for a sustainable future, Al Ameen College, Aluva (February 2026)":
        [_t("National Seminar on Materials for a Sustainable Future, Al Ameen College, Aluva", "invited", "2026")],
    "Session chair, international conference on biotechnological applications in Ayurveda and biomedical sciences, Mahayogi Gorakhnath University, Gorakhpur (2025)":
        [_t("International Conference on Biotechnological Applications in Ayurveda and Biomedical Sciences, Mahayogi Gorakhnath University, Gorakhpur", "chair", "2025")],
    "Invited lecture, 'Neuro-narratives of epilepsy', Institute of Science, Nirma University, Ahmedabad (May 2024)":
        [_t("Institute of Science, Nirma University, Ahmedabad", "invited", "2024", "Neuro-narratives of epilepsy")],
    "Invited talk, 'Ethical framework of synthetic biology', Mar Augusthinose College, Ramapuram (July 2024)":
        [_t("Mar Augusthinose College, Ramapuram", "invited", "2024", "Ethical framework of synthetic biology")],
    "Session chair, national conference on healthcare biotechnology, Regional Cancer Centre, Thiruvananthapuram (2023)":
        [_t("National Conference on Healthcare Biotechnology, Regional Cancer Centre, Thiruvananthapuram", "chair", "2023")],
    "35 book chapters (Springer, Elsevier, Wiley and others) and 6 papers in conference proceedings":
        ["35 book chapters (Springer, Elsevier, Wiley and others) and six papers in conference proceedings."],
    "Designed the certificate course in plant tissue culture for the DASP of Mahatma Gandhi University, and the e-content of the MGU second-semester MDC in Biotechnology (KSHEC repository)":
        ["Designed the certificate course in plant tissue culture for the DASP of Mahatma Gandhi University, and the e-content of the MGU second-semester MDC in Biotechnology (KSHEC repository)."],
    "Research collaborations with Nirma University, NIT Raipur, King Faisal University (Saudi Arabia) and the Institute of Advanced Virology, Kerala":
        ["Research collaborations with Nirma University, NIT Raipur, King Faisal University (Saudi Arabia) and the Institute of Advanced Virology, Kerala."],
    "Workshop on the operation and maintenance of analytical instruments, Western Regional Instrumentation Centre, Mumbai, and Newman College (2025)":
        [_t("Workshop on the Operation and Maintenance of Analytical Instruments, Western Regional Instrumentation Centre, Mumbai, and Newman College", "attended", "2025")],
    "Refresher courses: Kannur University (2024), Ramanujan College, University of Delhi (2022), SGTB Khalsa College (ARPIT, 2020–21) and Radhadevi Goenka College for Women (2021); induction programme, Ramanujan College (2020)":
        [_t("Refresher Course, Kannur University", "attended", "2024"), _t("Refresher Course, " + RAMANUJAN, "attended", "2022"),
         _t("Refresher Course (ARPIT), SGTB Khalsa College", "attended", "2020–21"), _t("Refresher Course, Radhadevi Goenka College for Women", "attended", "2021"),
         _t("Faculty Induction Programme, " + RAMANUJAN, "attended", "2020")],
    "Seven book chapters (Springer, Elsevier, Central West Publishing) and seven conference presentations":
        ["Seven book chapters (Springer, Elsevier, Central West Publishing) and seven conference presentations."],
    "UGC orientation programme, UGC-HRDC, MANUU, Hyderabad (2018); refresher course, University of Kerala (2020); refresher course in advanced research methodology, Ramanujan College, University of Delhi (2022)":
        [_t("UGC Orientation Programme, UGC-HRDC, MANUU, Hyderabad", "attended", "2018"), _t("Refresher Course, University of Kerala", "attended", "2020"), _t(ARM, "attended", "2022")],
    "Five edited books and about 20 book chapters (Elsevier, Springer, Wiley, CRC Press, RSC and Apple Academic Press)":
        ["Five edited books and about 20 book chapters (Elsevier, Springer, Wiley, CRC Press, RSC and Apple Academic Press)."],
    "Research consultancy: one": ["One research consultancy."],
    "Panellist at the national conference of St. Teresa's College, Ernakulam (December 2025).": [_t("National Conference, St. Teresa's College, Ernakulam", "panel", "2025")],
    "refresher courses at NEHU (2023) and CUH (2018)": [_t("Refresher Course, NEHU", "attended", "2023"), _t("Refresher Course, CUH", "attended", "2018")],
    "About 18 plenary and invited talks": ["About 18 plenary and invited talks."],
    "8 sessions chaired": ["Eight sessions chaired."],
    "about 14 seminars and workshops organised": ["About 14 seminars and workshops organised."],
    "4 theatre productions directed, adapted or written": ["Four theatre productions directed, adapted or written."],
    "28 paper presentations": ["28 paper presentations."],
    "35 seminars and lectures organised": ["35 seminars and lectures organised."],
    "7 refresher, orientation and faculty development courses": ["Seven refresher, orientation and faculty development courses."],
    "Eight years of teaching and four years of research experience": ["Eight years of teaching and four years of research experience."],
    "Four journal papers, one book, five book chapters and four conference papers listed in her profile; one patent":
        ["Four journal papers, one book, five book chapters, four conference papers and one patent."],
    "Designed two new courses": ["Designed two new courses."],
    "Resource person, workshop on research methodology and recent trends in literature, Akal University, Punjab (February 2023)":
        [_t("Workshop on Research Methodology and Recent Trends in Literature, Akal University, Punjab", "resource", "2023")],
    "Resource person, workshop on research methodology, JPM Arts and Science College, Labbakkada (November 2023)":
        [_t("Workshop on Research Methodology, JPM Arts and Science College, Labbakkada", "resource", "2023")],
    "Faculty induction programme (2022) and refresher course in advanced research methodology, Ramanujan College, University of Delhi; international FDP, Kristu Jayanti College, Bengaluru (2022)":
        [_t("Faculty Induction Programme, " + RAMANUJAN, "attended", "2022"), _t(ARM, "attended"),
         _t("International Faculty Development Programme, Kristu Jayanti College, Bengaluru", "attended", "2022")],
    "6 conference presentations (2 international, 4 national), 2015–2017": ["Six conference presentations (two international, four national), 2015–2017."],
    "UGC orientation programme, HRDC, Kannur University (2020); refresher courses at the University of Calicut (2020), Ramanujan College, University of Delhi (2021, 2022) and Sardar Patel University (2023)":
        [_t("UGC Orientation Programme, HRDC, Kannur University", "attended", "2020"), _t("Refresher Course, University of Calicut", "attended", "2020"),
         _t("Refresher Course, " + RAMANUJAN, "attended", "2021"), _t("Refresher Course, " + RAMANUJAN, "attended", "2022"),
         _t("Refresher Course, Sardar Patel University", "attended", "2023")],
    "NEP 2020 orientation programme, UGC Malaviya Mission Teacher Training Centre, University of Calicut (December 2025); national workshop on the operation and maintenance of analytical instruments (2025)":
        [_t("NEP 2020 Orientation Programme, UGC Malaviya Mission Teacher Training Centre, University of Calicut", "attended", "2025"),
         _t("National Workshop on the Operation and Maintenance of Analytical Instruments", "attended", "2025")],
    "Papers and posters at eight conferences, including the 103rd Indian Science Congress (2016) and the Kerala Science Congress":
        ["Papers and posters at eight conferences, including the 103rd Indian Science Congress (2016) and the Kerala Science Congress."],
    "Seven years of research experience; four and a half years of teaching":
        ["Seven years of research experience and four and a half years of teaching experience."],
    "Talk on fuzzy sets (2024) and on career opportunities in mathematics (2022), Nirmala College, Muvattupuzha; webinar on recent advances in graph theory, Mount Carmel College, Karukadom (2021)":
        [_t("Nirmala College, Muvattupuzha", "invited", "2024", "Fuzzy sets"), _t("Nirmala College, Muvattupuzha", "invited", "2022", "Career opportunities in mathematics"),
         _t("Webinar on Recent Advances in Graph Theory, Mount Carmel College, Karukadom", "invited", "2021")],
    "UGC orientation programme, HRDC, Osmania University (2019); refresher course in mathematics, HRDC, University of Kerala (2020); refresher course in advanced research methodology, Ramanujan College, University of Delhi (2022)":
        [_t("UGC Orientation Programme, HRDC, Osmania University", "attended", "2019"), _t("Refresher Course in Mathematics, HRDC, University of Kerala", "attended", "2020"),
         _t(ARM, "attended", "2022")],
    "UGC orientation programme, Jawaharlal Nehru University (2015); refresher courses, University of Kerala (2010) and Guru Nanak Dev University (2018)":
        [_t("UGC Orientation Programme, Jawaharlal Nehru University", "attended", "2015"), _t("Refresher Course, University of Kerala", "attended", "2010"),
         _t("Refresher Course, Guru Nanak Dev University", "attended", "2018")],
    "More than 100 talks on All India Radio; external expert for All India Radio auditions (2017)":
        ["More than 100 talks on All India Radio; external expert for All India Radio auditions (2017)."],
    "Directed documentaries and short films, among them a documentary on Mudiyettu, the short film 'U Turn' and 'Arivu' for the Department of Women and Child Development, Idukki":
        ["Directed documentaries and short films, among them a documentary on Mudiyettu, the short film 'U Turn' and 'Arivu' for the Department of Women and Child Development, Idukki."],
    "Founded Sahridaya Kootam and Ezhuthukootam, literary groups that train students to speak and write on current issues":
        ["Founded Sahridaya Kootam and Ezhuthukootam, literary groups that train students to speak and write on current issues."],
    "Twenty journal articles and nine book chapters in Malayalam": ["20 journal articles and nine book chapters in Malayalam."],
    "UGC faculty induction programme, HRDC, University of Calicut (2023); refresher course in advanced research methodology, Ramanujan College, University of Delhi (2022)":
        [_t("UGC Faculty Induction Programme, HRDC, University of Calicut", "attended", "2023"), _t(ARM, "attended", "2022")],
    "Twelve book chapters, among them in Folklore Puthuvaayanakal (Femingo Books), Gurumozhikal and Being Newman Being Human (Jeevan Books)":
        ["12 book chapters, among them in Folklore Puthuvayanakal (Femingo Books), Gurumozhikal and Being Newman Being Human (Jeevan Books)."],
    "Courses taught: Nuclear Physics": ["Courses taught: Nuclear Physics, Optics, Mathematical Methods and Digital Electronics."],
    "Optics": [], "Mathematical Methods": [], "Digital Electronics": [],
    "Collaborations with the National Center for Atmospheric Research (USA) and the Space Physics Laboratory, VSSC, ISRO":
        ["Collaborations with the National Center for Atmospheric Research (USA) and the Space Physics Laboratory, VSSC, ISRO."],
    "6 online courses completed, including Transgender Medicine for General Medical Providers and Masterpieces of World Literature (HarvardX)":
        ["Six online courses completed, including Transgender Medicine for General Medical Providers and Masterpieces of World Literature (HarvardX)."],
    "Invited lectures in Kerala (2020–2023) on mathematics, coding theory and batch codes": ["Invited lectures in Kerala on mathematics, coding theory and batch codes, 2020–2023."],
    "Refresher and faculty development courses, Ramanujan College, University of Delhi (2021–2022)":
        [_t("Refresher Course and Faculty Development Programmes, " + RAMANUJAN, "attended", "2021–2022")],
    "Talks at the University of Tartu, the Estonian Winter School and Estonian-Latvian Theory Days (2016–2019)":
        ["Talks at the University of Tartu, the Estonian Winter School and the Estonian-Latvian Theory Days, 2016–2019."],
    "Conference presentations at ISIT (2013), SPCOM (2012, 2014) and NUS/IISc (2014–2015)":
        [_t("IEEE International Symposium on Information Theory (ISIT), Istanbul", "paper", "2013"),
         _t("International Conference on Signal Processing and Communications (SPCOM), Bangalore", "paper", "2012"),
         _t("International Conference on Signal Processing and Communications (SPCOM), Bangalore", "paper", "2014"),
         "Presentations at NUS/IISc, 2014–2015."],
    "Seven papers presented at international conferences (2022)": ["Seven papers presented at international conferences, 2022."],
    "FDPs on statistical applications and data analytics (SRM Institute of Science and Technology, 2024) and research paper writing (Research Foundation of India, 2025)":
        [_t("Faculty Development Programme on Statistical Applications and Data Analytics for Modern Research, SRM Institute of Science and Technology, Chennai", "attended", "2024"),
         _t("Research Paper Writing, Research Foundation of India", "attended", "2025")],
    "Invited talk, 'Mathematics: pathways to possibilities', Nirmala College, Muvattupuzha (June 2025)":
        [_t("Nirmala College, Muvattupuzha", "invited", "2025", "Mathematics: pathways to possibilities")],
    "NEP 2020 orientation and sensitisation programme, UGC-MMTTC, University of Calicut (2025)":
        [_t("NEP 2020 Orientation and Sensitisation Programme, UGC-MMTTC, University of Calicut", "attended", "2025")],
    "PhD research scholar in Mathematics under Dr. Fr. Eldho K. Thomas": ["PhD research scholar in Mathematics under Dr. Fr. Eldho K. Thomas."],
    "Submitted his PhD thesis at YMCA College of Physical Education, Tamil Nadu Physical Education and Sports University, Chennai (June 2026)":
        ["Submitted his PhD thesis at YMCA College of Physical Education, Tamil Nadu Physical Education and Sports University, Chennai (June 2026)."],
    "3 edited books": ["Three edited books."],
    "1 completed research project": ["One completed research project."],
    "Paper presented at the international conference, Newman College (1–2 December 2022)": [_t("International Conference, Newman College", "paper", "2022")],
    "Oral paper, 35th Kerala Science Congress (2023)": [_t("35th Kerala Science Congress", "paper", "2023")],
    "Paper, International Conference on Material Science, Bharata Mata College (2023)": [_t("International Conference on Material Science, Bharata Mata College", "paper", "2023")],
    "Oral paper, STAM 20, MA College, Kothamangalam (2020)": [_t("STAM 20, MA College, Kothamangalam", "paper", "2020")],
    "Resource person, KSCSTE environment teachers' training (2019)": [_t("KSCSTE Environment Teachers' Training", "resource", "2019")],
    "1 book chapter and 4 popular articles": ["One book chapter and four popular articles."],
    "Collaborations with Tamil Nadu Agricultural University, Coimbatore, and Bharata Mata College, Thrikkakara":
        ["Collaborations with Tamil Nadu Agricultural University, Coimbatore, and Bharata Mata College, Thrikkakara."],
    "8 paper presentations (6 national, 2 international), 2011–2019": ["Eight paper presentations (six national, two international), 2011–2019."],
    "8 conference papers": ["Eight conference papers."],
    "21 conferences and workshops attended": ["21 conferences and workshops attended."],
    "Eleven years of teaching experience": ["11 years of teaching experience."],
    "3 faculty development and refresher courses (UGC-HRDC Mysore 2017, UGC-HRDC Kerala 2019, research methodology FDP 2021)":
        ["Three faculty development and refresher courses: UGC-HRDC, Mysore (2017), UGC-HRDC, Kerala (2019) and a research methodology FDP (2021)."],
    "Papers at sixteen international and national seminars, among them the Animal Taxonomy Summit of the Zoological Survey of India (2024) and AIST 2025 at Newman College":
        ["Papers at 16 international and national seminars, among them the Animal Taxonomy Summit of the Zoological Survey of India (2024) and AIST 2025 at Newman College."],
    "3 paper presentations": ["Three paper presentations."],
    "9 faculty development, orientation and refresher programmes": ["Nine faculty development, orientation and refresher programmes."],
    "6 MOOCs": ["Six MOOCs."],
    "8 programmes organised": ["Eight programmes organised."],
    "Talk on organic reaction mechanisms at the association inauguration, St. Joseph's College, Moolamattom (December 2024)":
        [_t("Association Inauguration, St. Joseph's College, Moolamattom", "invited", "2024", "Organic reaction mechanisms")],
    "Merit Day lecture, 'Celebrating excellence: the power of perseverance and purpose', St. Sebastian's High School, Thodupuzha (January 2024)":
        [_t("Merit Day, St. Sebastian's High School, Thodupuzha", "invited", "2024", "Celebrating excellence: the power of perseverance and purpose")],
    "Skill development programme for non-teaching staff, Nirmala College of Pharmacy, Muvattupuzha (2017)":
        [_t("Skill Development Programme for Non-Teaching Staff, Nirmala College of Pharmacy, Muvattupuzha", "resource", "2017")],
    "UGC orientation course (University of Kerala, 2001) and refresher courses (University of Kerala, 2002 and 2006; University of Calicut, 2005)":
        [_t("UGC Orientation Course, University of Kerala", "attended", "2001"), _t("Refresher Course, University of Kerala", "attended", "2002"),
         _t("Refresher Course, University of Calicut", "attended", "2005"), _t("Refresher Course, University of Kerala", "attended", "2006")],
    "5 conference presentations (2 national, 3 international)": ["Five conference presentations (two national, three international)."],
}

# Talks saved in the admin panel before this format, by type and "title, event" as they were shown: the event first,
# and the talk's title only when one was given.
OLD_TALKS = {
    ("attended", "Data Analysis with R Studio, Training Workshop, Commacad Data Analysis Training Platform"):
        _t("Training Workshop on Data Analysis with R Studio, Commacad Data Analysis Training Platform", "attended"),
    ("attended", "AI-Powered Research, International Faculty Development Programme, IIRA, Mumbai"):
        _t("International Faculty Development Programme on AI-Powered Research, IIRA, Mumbai", "attended"),
    ("attended", "Ethical Use of Artificial Intelligence in Academic Research, International Online Workshop, Global Research and Training Centre and A V College of Arts and Science"):
        _t("International Online Workshop on Ethical Use of Artificial Intelligence in Academic Research, Global Research and Training Centre and A V College of Arts and Science", "attended"),
    ("attended", "Data Analysis Using JAMOVI, National-Level Faculty Development Programme, IIRA, Thane, Mumbai"):
        _t("National-Level Faculty Development Programme on Data Analysis Using JAMOVI, IIRA, Thane, Mumbai", "attended"),
    ("training", "NEP 2020 Orientation and Sensitization ProgrammeNEP 2020 Orientation and Sensitization Programme, MMTTC, University of Calicut"):
        _t("NEP 2020 Orientation and Sensitization Programme, MMTTC, University of Calicut", "attended"),
    ("attended", "Statistical Applications and Data Analytics for Modern Research, Faculty Development Programme, SRM Institute of Science and Technology, Chennai"):
        _t("Faculty Development Programme on Statistical Applications and Data Analytics for Modern Research, SRM Institute of Science and Technology, Chennai", "attended"),
    ("attended", "Basic Statistical Analysis and Its Interpretation Using SPSS, International Workshop, Global Institute of Statistical Solutions"):
        _t("International Workshop on Basic Statistical Analysis and Its Interpretation Using SPSS, Global Institute of Statistical Solutions", "attended"),
    ("paper", "Panel Data Modeling of COVID-19 Cases and Deaths, Sixth International Conference on Recent Trends in Statistical Theory and Applications, University of Kerala, Thiruvananthapuram"):
        _t("Sixth International Conference on Recent Trends in Statistical Theory and Applications, University of Kerala, Thiruvananthapuram", "paper", "",
           "Panel Data Modeling of COVID-19 Cases and Deaths"),
    ("paper", "Estimating Trends in COVID-19 Monthly Infected Cases and Deaths Based on Panel Data Modeling, nternational Conference on Recent Trends in Stochastic Modeling and Its Applications, Manonmaniam Sundaranar University"):
        _t("International Conference on Recent Trends in Stochastic Modeling and Its Applications, Manonmaniam Sundaranar University", "paper", "",
           "Estimating Trends in COVID-19 Monthly Infected Cases and Deaths Based on Panel Data Modeling"),
}


def normalize_talk(t):
    """A talk as {event, title, type, year} and its kind of programme when given."""
    t = t if isinstance(t, dict) else {}
    year = _s(t.get("year") or t.get("date"))
    key = (_s(t.get("type")), ", ".join(x for x in (_s(t.get("title")), _s(t.get("event"))) if x))
    if key in OLD_TALKS:
        out = dict(OLD_TALKS[key])
        out["year"] = year
    else:
        part = _s(t.get("type"))
        if part == "training":
            part = "attended"
        if part == "other":
            part = ""
        out = {"event": _s(t.get("event")), "title": _s(t.get("title")), "type": part, "year": year}
    if _s(t.get("kind")):
        out["kind"] = _s(t.get("kind"))
    return out


def tidy_line(s):
    """An activity line: a capital letter first and a full stop at the end."""
    s = re.sub(r"\s{2,}", " ", _s(s))
    if not s:
        return s
    s = s[0].upper() + s[1:]
    return s if s.endswith((".", "?", "!")) else s + "."


# ---------------------------------------------------------------- Education, Experience and roles: one way of writing
# Teachers type these as they come: "Nirmala college, Muvattupuzha, Mahatma gandhi university,Kottayam." The profile
# shows them one way (college, 14 December 2026):
# - names with a capital on every word but the small ones (of, and, in, the, ...): "Mahatma Gandhi University"; words
#   inside brackets or quotes are left as typed ("(thesis submitted)", "(A grade)");
# - a space after every comma, and no comma doubled;
# - no full stop at the end of the line (a short form such as "Ltd." or "St." keeps its own);
# - in Education and Experience, "Newman College Thodupuzha" without a comma.
# The teachers' form does the same when it saves (assets/profile-form-core.js tidyEntry).
SMALL_WORDS = {"and", "of", "in", "the", "for", "with", "to", "on", "at", "by", "a", "an", "or", "from", "under", "as", "via", "into",
               "onto", "upon", "over", "per", "than", "about", "between", "among", "across", "through", "towards", "toward", "nor", "but"}
CAPS_WORDS = {"ugc", "csir", "icar", "icmr", "icssr", "drdo", "isro", "ncert", "scert", "aicte", "nit", "iit", "iim", "iiit", "mgu", "ktu",
              "jnu", "naac", "hrdc", "kscste", "dst", "dbt", "serb", "cms", "nss", "ncc", "iqac", "barc", "cusat", "ignou", "iiser", "hod",
              "uk", "usa", "ii", "iii", "iv", "pg", "ug", "it"}
_KEEP_STOP = {"ltd", "co", "inc", "pvt", "st", "dr", "no", "jr", "sr", "dept", "govt", "corp", "bros", "univ", "inst", "rev", "fr", "prof"}
_INSTITUTION = re.compile(r"\b(?:universit(?:y|ies)|college|institute|school|board|council|academy|centre|center|department|"
                          r"campus|seminary|polytechnic|hospital|society|foundation|trust|ministry|government|committee|commission)\b", re.I)


def _cap_word(w, first):
    """One word: a word typed all in small letters gets its capital, unless it is a small word; a short form such as
    "ugc" becomes "UGC". A word with a capital already is left as typed ("MSc", "IISc", "St.")."""
    m = re.match(r"^([^\w]*)([\w.'’-]*)(.*)$", w)
    lead, core, tail = m.groups()
    if not core or not core[0].isalpha() or core != core.lower():
        return w
    if core.rstrip(".") in CAPS_WORDS:
        return lead + core.upper() + tail
    if not first and core in SMALL_WORDS:
        return w
    return lead + core[:1].upper() + core[1:] + tail          # "e-content" -> "E-content"


def name_case(text, start=True):
    """Capitals on the words of a name, outside brackets and quotes: "Mahatma gandhi university (Kariavattom campus)"
    -> "Mahatma Gandhi University (Kariavattom campus)". Text typed all in capitals is set in this case first."""
    t = text
    if t == t.upper() and re.search(r"[A-Z]{3}", t) and not re.fullmatch(r"[A-Z0-9 .,&()/-]{1,12}", t):
        t = t.lower()
    out, depth, quote, first = [], 0, False, start
    for w in t.split(" "):
        if depth == 0 and not quote and w and not w.startswith(("(", "[")):
            out.append(_cap_word(w, first))
        else:
            out.append(w)
        depth += w.count("(") - w.count(")")
        depth = max(depth, 0)
        if w.count('"') % 2 or (w[:1] in "'‘" and not w.endswith(("'", "’"))) or (w.endswith(("'", "’")) and w[:1] not in "'‘" and len(w) > 1 and quote):
            quote = not quote
        first = first and not w                                  # a small word keeps its small letter after the first word
    return " ".join(out)


_PLACE_WORD = re.compile(r"^(?:university|college|institute|school|board|council|academy|seminary|polytechnic)$")


def places_case(text):
    """A role is a phrase, written as the teacher likes it; only a name in it gets its capitals: "Mahatma gandhi
    university" -> "Mahatma Gandhi University", "Kerala board of studies" -> "Kerala Board of studies". A word for an
    institution after a word with a capital takes one, then a small-letter word between two words with capitals."""
    words = text.split(" ")
    up = lambda w: bool(re.match(r"^[^\w(\[]*[A-Z]", w or ""))
    def cap(i):
        w = words[i]
        m = re.match(r"^([^\w]*)(\w)", w)
        if m and not w.startswith(("(", "[")):
            words[i] = w[:m.start(2)] + w[m.start(2)].upper() + w[m.start(2) + 1:]
    place = lambda w: bool(_PLACE_WORD.match(re.sub(r"[^\w]", "", w)))
    joined = lambda w: not w.endswith((",", ";", ":", ")"))
    for i in range(1, len(words) - 1):          # "Mahatma gandhi university": the middle word first
        core = re.sub(r"[^\w]", "", words[i])
        if core and core == core.lower() and core.isalpha() and core not in SMALL_WORDS and not place(words[i]) \
                and up(words[i - 1]) and (up(words[i + 1]) or place(words[i + 1])) and joined(words[i - 1]) and joined(words[i]):
            cap(i)
    for i in range(2, len(words)):              # then "university" after a name (not after the line's first word)
        if place(words[i]) and up(words[i - 1]) and joined(words[i - 1]):
            cap(i)
    return " ".join(words)


def tidy_entry(text, case="", college=False):
    """A line of Education, Experience or roles written one way (above). case: "name" for the whole line (a degree,
    a post, an institution), "places" for only the names in it (a role: "Member of Valuation camp, Mahatma gandhi
    university" -> "Member of Valuation camp, Mahatma Gandhi University"; places_case); college: Education and
    Experience, where Newman College is written without a comma before Thodupuzha."""
    t = re.sub(r"\s+", " ", _s(text)).strip()
    if not t:
        return t
    t = re.sub(r"\s*,(\s*,)+", ",", t)                      # "Reviewer,, Journal" -> "Reviewer, Journal"
    t = re.sub(r"\s+,", ",", t)
    t = re.sub(r",(?=[^\s\d])", ", ", t)                    # "University,Kottayam" -> "University, Kottayam"
    t = re.sub(r"\.\s*(\((?:[^()]*\d{4}[^()]*)\))$", r" \1", t)  # "Society. (2026)" -> "Society (2026)"
    if re.search(r"[)\]\"”’]\.$", t):
        t = t[:-1]                                             # "(2017–present)." -> "(2017–present)"
    m = re.search(r"([\w’']+)\.$", t)
    if m and not (m.group(1).lower() in _KEEP_STOP or len(m.group(1)) == 1 or re.search(r"\.\w+\.$", t)):
        t = t[:-1]                                             # no full stop at the end of the line
    if case == "name":
        t = name_case(t)
    elif case == "places":
        t = places_case(t)
    if college:
        t = re.sub(r"\bNewman College\s*,\s*Thodupuzha\b", "Newman College Thodupuzha", t, flags=re.I)
    return t


def split_other(lines):
    """Lines of 'other activities' written before this format -> (talks, lines that stay as activities)."""
    talks, other = [], []
    for line in lines or []:
        s = _s(line)
        if s in OTHER_TO_TALKS:
            for x in OTHER_TO_TALKS[s]:
                (talks if isinstance(x, dict) else other).append(x)
        elif s:
            other.append(tidy_line(s))
    return talks, other


# ---------------------------------------------------------------- Experience: posts only
# Experience lists posts: Principal, Vice-Principal, Bursar, Head of the Department, Postdoctoral Fellow, Assistant
# Professor, Assistant Professor on Contract, Associate Professor, Guest Lecturer, ... A role held inside an institution
# (IQAC Coordinator, a convener, coordinator or mentor) goes to College roles; work that is neither goes to Other activities.
# Head of the Department: department and college, with years. Vice-Principal, Bursar, Principal: the institution only.
# "Assistant Professor & Head, Department of Hindi, 2018–" becomes two posts with the same years.
COLLEGE = "Newman College Thodupuzha"          # in Experience: no comma (tidy_entry)
OFFICE_POSTS = {"principal": "Principal", "vice principal": "Vice-Principal", "vice-principal": "Vice-Principal", "bursar": "Bursar"}
ROLE_POSTS = {"iqac coordinator", "student mentor, ugc stride project"}
OTHER_POSTS = {"research work", "academic counsellor in economics"}
POST_RENAME = {"UGC JRF/SRF": "Junior and Senior Research Fellow (UGC)"}
_ROLE_WORDS = re.compile(r"\b(coordinator|co-ordinator|convener|convenor|nodal officer|mentor|warden|"
                         r"programme officer|program officer|iqac)\b", re.I)
_HEAD = re.compile(r"\s*(&|and)\s*Head\b|^Head\s*(&|and)\s*", re.I)


def _key(t):
    return re.sub(r"[^a-z0-9]", "", _s(t).lower())


def is_head_post(post):
    """Head of the Department as a post of its own: "Head, Department of Hindi" or "Head of the Department"."""
    return bool(re.match(r"^head(\s+of\s+the\s+department)?(\s*,|$)", _s(post), re.I))


def is_office_post(post):
    return _s(post).lower() in OFFICE_POSTS or is_head_post(post)


def office_rank(post):
    p = _s(post).lower()
    return {"principal": 0, "vice-principal": 1, "bursar": 2}.get(p, 3 if is_head_post(post) else 9)


def is_role(post):
    """A role inside an institution rather than a post, or two posts written as one ("Assistant Professor & Head"):
    for the teacher's form and the admin panel (profile-form-core.js and lib.js isRolePost say the same)."""
    p = _s(post)
    return p.lower() in ROLE_POSTS or bool(_ROLE_WORDS.search(p) or _HEAD.search(p))


def split_experience(exp, roles=None, other=None):
    """(posts, roles, other): Experience rows (post, organisation, years) with the posts written as one taken apart,
    roles moved to College roles and other work to Other activities; Vice-Principal and Bursar listed under College
    roles become posts (and leave College roles)."""
    posts, roles, other = [], list(roles or []), list(other or [])
    have_roles, have_other = {_key(r) for r in roles}, {_key(o) for o in other}
    for row in exp or []:
        post, org, years = (list(row) + ["", "", ""])[:3]
        post, org, years = _s(post), _s(org), _s(years)
        post = POST_RENAME.get(post, post)
        post = OFFICE_POSTS.get(post.lower(), post)
        if post.lower() in OTHER_POSTS:
            line = tidy_line(", ".join(x for x in (post, org, years) if x))
            if _key(line) not in have_other:
                other.append(line); have_other.add(_key(line))
            continue
        if is_role(post) and not _HEAD.search(post):
            line = post + (f" ({years})" if years and not years.endswith("–") and years.lower() != "present" else "")
            if _key(post) not in have_roles and _key(line) not in have_roles:
                roles.append(line); have_roles.add(_key(line))
            continue
        head = bool(_HEAD.search(post))
        post = _HEAD.sub("", post).strip(" ,")
        dept = ""
        if org.startswith("Department of ") and ", " in org:            # "Department of Economics, Newman College, Thodupuzha"
            dept, org = org.split(", ", 1)
            post = f"{post}, {dept}"
        m = re.search(r",\s*((?:Department of )?[A-Z][^,]*)$", post)
        if head:
            d = m.group(1) if m else ""
            d = d if not d or d.startswith("Department of ") else f"Department of {d}"
            posts.append((f"Head, {d}" if d else "Head of the Department", org, years))
        posts.append((post, org, years))
    # Vice-Principal, Bursar or Principal listed only under College roles: a post; and never in both places
    for r in list(roles):
        k = re.sub(r"\s*\(.*\)$", "", _s(r)).lower()
        if k in OFFICE_POSTS or is_head_post(r):
            roles.remove(r)
            name = OFFICE_POSTS.get(k, _s(r))
            if not any(_key(p) == _key(name) for p, o, y in posts):
                posts.insert(0, (name, COLLEGE, ""))
    return posts, roles, other


# A range still running is shown ending in "present": "2020–" -> "2020–present". The data keeps "2020–" (the teachers'
# form and the admin store it so); only the profile page shows the word. Used on the finished page, so every list on it
# (education, experience, roles, projects, awards and the rest) reads the same.
OPEN_RANGE = re.compile(r"\b((?:19|20)\d\d)\s?–(?=<|\)|$)")


def open_years(text):
    return OPEN_RANGE.sub(r"\1–present", text or "")


def tidy_years(y):
    """Years written one way: "2026 Onwards" or "2026-" -> "2026–", "2024-2026" -> "2024–2026"."""
    t = _s(y)
    m = re.fullmatch(r"(\d{4})\s*(?:[-–]\s*)?(?:onwards|till date|to date|-|–)", t, re.I)
    if m:
        return m.group(1) + "–"
    m = re.fullmatch(r"(\d{4})\s*[-–]\s*(\d{4})", t)
    if m:
        return f"{m.group(1)}–{m.group(2)}"
    return t


# ---------------------------------------------------------------- a degree in one shape
# Every line of Education reads the same way: "Degree, Subject", then for a PhD not yet awarded "(ongoing)" or
# "(thesis submitted)", and for another degree its class or grade if given ("(First Class)", as the teachers' form asks
# it); under it the college or research centre and the university; then the years ("2019–", shown as "2019–present").
# Other notes in brackets (a fellowship, the thesis, the guide, a specialisation) are left out of the line; a JRF among
# them is listed under Qualifying examinations. The admin panel does the same (app/lib.js cleanDegree), and the teachers'
# form opens older lines in this shape (assets/profile-form-core.js formFromProfile).
PHD_START = re.compile(r"^ph\.?\s?d\.?(?=\W|$)", re.I)
_ONGOING_NOTE = re.compile(r"^(?:ongoing|pursuing|in progress)$", re.I)
_SUBMITTED_NOTE = re.compile(r"^thesis submitted$", re.I)
_CENTRE = re.compile(r"^(?:centre|center|department|school|institute|research centre)\b", re.I)
_PLACE_NOTE = re.compile(r"\s+—\s+.*$|\s*[—–-]\s*thesis\b.*$|\s*\((?:advis[eo]r|guide|supervisor|thesis)\b[^()]*\)", re.I)
GRADES = ["First Class with Distinction", "Distinction", "First Class", "Second Class", "Third Class", "Pass"]
_GRADE_NOTE = re.compile(r"^((first|second|third)\s+class(\s+with\s+distinction)?|distinction|pass|O|A\+|A|B\+|B|C\+?)(\s+grade)?$", re.I)
_DEGREE_ABBR = {"ba": "BA", "bsc": "BSc", "bcom": "BCom", "bba": "BBA", "bca": "BCA", "bed": "BEd", "bped": "BPEd", "btech": "BTech",
         "blisc": "BLISc", "ma": "MA", "msc": "MSc", "mcom": "MCom", "mba": "MBA", "mca": "MCA", "med": "MEd", "mped": "MPEd",
         "mtech": "MTech", "mlisc": "MLISc", "msw": "MSW", "mphil": "MPhil", "llb": "LLB", "llm": "LLM", "pgdca": "PGDCA"}


def is_phd(degree):
    return bool(PHD_START.match(_s(degree)))


def _abbr(token):
    """ "M.Sc." -> "MSc", "Bed" -> "BEd"; None for a word that is not a degree."""
    return _DEGREE_ABBR.get(re.sub(r"[.\s]", "", _s(token)).lower())


def canon_grade(t):
    v = re.sub(r"\s+", " ", _s(t))
    return next((g for g in GRADES if g.lower() == v.lower()), v)


def clean_place(institution):
    """The college or centre and the university, without notes: "Nirmala College (Mahatma Gandhi University)" ->
    "Nirmala College, Mahatma Gandhi University"; a thesis title or a guide's name after it is left out."""
    inst = _PLACE_NOTE.sub("", _s(institution)).strip(" ,")
    m = re.fullmatch(r"(.*?)\s*\(([^()]*\bUniversity\b[^()]*)\)", inst)
    return f"{m.group(1).strip(' ,')}, {m.group(2).strip()}" if m else inst


def degree_row(degree, institution, years):
    """(degree, institution, years, jrf): an Education line in the one shape above."""
    inst, y = _s(institution), _s(years)
    phd = is_phd(degree)
    found = {"status": "", "grade": "", "jrf": False}

    def note(m):
        v = m.group(1).strip()
        if phd and _ONGOING_NOTE.match(v):
            found["status"] = found["status"] or "ongoing"
        elif phd and _SUBMITTED_NOTE.match(v):
            found["status"] = "submitted"
        elif not phd and not found["grade"] and _GRADE_NOTE.match(v):
            found["grade"] = canon_grade(v)
        if re.search(r"\bJRF\b", v):
            found["jrf"] = True
        return ""
    text = re.sub(r"\s*\(([^()]*)\)", note, _s(degree)).strip()
    m_in = re.match(r"^(.+?)\s+in\s+(.+)$", text)
    m_sp = re.match(r"^(\S+)\s+(.+)$", text)
    if phd:
        deg, subject = "PhD", re.sub(r"^(?:[,.:;–-]\s*|in\s+)", "", PHD_START.sub("", text).strip(), flags=re.I)
    elif "," in text:
        deg, subject = text.split(",", 1)
    elif m_in:                                  # "PG Diploma in Journalism"
        deg, subject = m_in.group(1), m_in.group(2)
    elif m_sp and _abbr(m_sp.group(1)):         # "MA Economics"
        deg, subject = m_sp.group(1), m_sp.group(2)
    else:
        deg, subject = text, ""
    deg, subject = deg.strip(" ,"), subject.strip(" ,")
    deg = _abbr(deg) or deg
    if _CENTRE.match(subject):                  # "MPhil, Centre for Historical Studies": that is where, not the subject
        inst = f"{subject}, {inst}" if inst else subject
        subject = ""
    if phd:
        status = found["status"] or ("ongoing" if re.fullmatch(r"(?:19|20)\d\d\s*–", y) else "")
        tail = {"ongoing": " (ongoing)", "submitted": " (thesis submitted)"}.get(status, "")
    else:
        tail = f" ({found['grade']})" if found["grade"] else ""
    return deg + (f", {subject}" if subject else "") + tail, clean_place(inst), y, found["jrf"]


# ---------------------------------------------------------------- qualifying examinations
# NET, SET, SLET, GATE and JRF are not degrees: the website lists them under Qualifying examinations, not Education.
TEST_ROW = re.compile(r"^(?:(?:UGC|CSIR|ICAR|ICMR|DBT|Kerala|K)[-/ ]*)*(?:NET|SET|SLET|GATE|JEST|JRF)\b")


def is_test_row(degree, level=""):
    return _s(level) == "net" or bool(TEST_ROW.match(_s(degree)))


# Only the names are shown, no subject, year or body: NET, SET, JRF (then GATE, if any), each once.
_TEST_NAMES = [("NET", r"\bNET\b"), ("SET", r"\b(?:K-?)?SET\b|\bSLET\b"), ("JRF", r"\bJRF\b"), ("GATE", r"\bGATE\b")]


def test_names(degrees):
    text = " | ".join(_s(d) for d in degrees)
    return [name for name, rx in _TEST_NAMES if re.search(rx, text)]


# ---------------------------------------------------------------- research supervision
# Stored as {guide, subject, university, centre, since, scholars: [{name, mode, status, year}], other: [lines]};
# an older profile may hold one paragraph instead. Shown as bullet points:
#   Research guide in Chemistry, Mahatma Gandhi University, Kottayam, since 2019.
#   Research centre: Department of Chemistry, Newman College, Thodupuzha.
#   Current research scholars (2): A (part-time, since 2023) and B.
#   Theses submitted (1): C.            PhDs awarded (1): D (2025).
SCHOLAR_STATUS = [("ongoing", "Current research scholars"), ("submitted", "Theses submitted"), ("awarded", "PhDs awarded")]
_ABBR = re.compile(r"(?:^|[\s(])(?:[A-Z]|Sr|Dr|Fr|Mr|Mrs|Ms|Prof|Rev|St|No|Vol|Smt|Sri|Shri|Mt)\.$")


def sentences(text):
    """A paragraph -> its sentences, each with a capital first and a full stop (initials and titles kept whole)."""
    out = []
    for part in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9(])", re.sub(r"\s+", " ", _s(text))):
        if out and _ABBR.search(out[-1]):
            out[-1] += " " + part
        elif part:
            out.append(part)
    return [tidy_line(x) for x in out]


def _and(names):
    return names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]


def _end(s):
    return s if s.endswith((".", "?", "!")) else s + "."


def _scholar(r, status):
    notes = [x for x in (_s(r.get("mode")),) if x]
    if _s(r.get("year")):
        notes.append(("since " if status == "ongoing" else "") + _s(r.get("year")))
    return _s(r.get("name")) + (f" ({', '.join(notes)})" if notes else "")


def guidance_items(g):
    """Research supervision as bullet points (the admin panel's guidanceItems says the same)."""
    if not g:
        return []
    if isinstance(g, str):
        return sentences(g)
    items = []
    if g.get("guide"):
        items.append(_end("Research guide" + (f" in {_s(g.get('subject'))}" if _s(g.get("subject")) else "")
                          + (f", {_s(g.get('university'))}" if _s(g.get("university")) else "")
                          + (f", since {_s(g.get('since'))}" if _s(g.get("since")) else "")))
    centre = _s(g.get("centre"))
    if centre:                                       # "Research Centre, Newman College" is not labelled twice
        items.append(_end(centre if re.match(r"research cent(re|er)\b", centre, re.I) else f"Research centre: {centre}"))
    scholars = [r for r in (g.get("scholars") or []) if isinstance(r, dict) and _s(r.get("name"))]
    for status, label in SCHOLAR_STATUS:
        rows = [r for r in scholars if (_s(r.get("status")) or "ongoing") == status]
        if not rows:
            continue
        notes = {_scholar(r, status)[len(_s(r.get("name"))):] for r in rows}
        if len(rows) > 1 and len(notes) == 1 and next(iter(notes)):    # the same note for all: said once
            items.append(_end(f"{label} ({len(rows)}, {next(iter(notes)).strip()[1:-1]}): " + _and([_s(r.get("name")) for r in rows])))
        else:
            items.append(_end(f"{label} ({len(rows)}): " + _and([_scholar(r, status) for r in rows])))
    items += [tidy_line(x) for x in (g.get("other") or []) if _s(x)]
    return items
