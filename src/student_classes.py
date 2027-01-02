"""The department a student belongs to, read from the class or programme beside the name (college, 1 January 2027).

The college's class codes are two or three letters and the semester: MS1 is Mathematics, semester 1. Only the codes the college
has given are here; a code that is not listed is left alone, so its students are never put under a wrong department."""
import re

CODES = {"MS": "mathematics", "PS": "physics", "KS": "commerce", "CS": "chemistry", "BS": "botany",
         "HS": "history", "ZS": "zoology", "PLS": "psychology", "MLS": "malayalam", "LS": "english", "ES": "economics", "KCS": "commerce-self-financing"}
NAMES = {"commerce-self-financing": "Commerce (Self-Financing)"}
ROMAN = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6, "VII": 7, "VIII": 8}
_CODE = re.compile(r"^([A-Z]{2,3}?)[ -]?([1-8]|VIII|VII|VI|IV|V|III|II|I)$")

# The first that is found in the programme's name decides
WORDS = [(r"literature and communication|communicative", "communicative-english"),
         (r"\bco[- ]?operati|logistics|self.?financ|(?:com\b|commerce).*\b(?:SF|self)\b", "commerce-self-financing"), (r"\bphysical education", "physical-education"),
         (r"\bb\.?\s?com\b|\bm\.?\s?com\b|commerce|finance and taxation", "commerce"),
         (r"\bmath", "mathematics"), (r"\bstatistics", "statistics"), (r"\bphysics", "physics"), (r"\bchemistry", "chemistry"),
         (r"\bbiotech", "biotechnology"), (r"\bbotany", "botany"), (r"\bzoology", "zoology"), (r"\bpsychology", "psychology"),
         (r"\beconomics", "economics"), (r"\bpolitical science|\bpolitics", "political-science"), (r"\bhistory", "history"),
         (r"\bmalayalam", "malayalam"), (r"\bhindi", "hindi"), (r"\benglish", "english")]
# A plain "BCom" or "BA English" is the self-financing department's when only that one is chosen for the item
SISTER = {"commerce": "commerce-self-financing", "english": "communicative-english"}
# What makes the words in brackets after a name a class, not something else such as "(Autonomous)" or "(English)"
_CLASSLIKE = re.compile(r"\b(B\.?\s?Sc|M\.?\s?Sc|B\.?\s?A|M\.?\s?A|B\.?\s?Com|M\.?\s?Com|Ph\.?\s?D|Department|Dept|semester|year)\b", re.I)


def read_class(text, chosen=()):
    """(department, the class in words) of "PS4" or "MSc Mathematics"; ("", text) when it cannot be told."""
    t = re.sub(r"\s+", " ", str(text or "")).strip(" .")
    m = _CODE.match(t)
    if m:
        d = CODES.get(m.group(1), "")
        words = f"Semester {ROMAN.get(m.group(2)) or m.group(2)}" if d else t
    else:
        d = next((d for pat, d in WORDS if re.search(pat, t, re.I)), "")
        words = t
    # Communicative English has no code of its own, so LS can be either; KS and KCS are always told apart
    if (not m or d == "english") and d in SISTER and SISTER[d] in chosen and d not in chosen:
        d = SISTER[d]
    if _only_department(t):       # "Physics" or "Department of Physics": nothing to add to the department's own name
        words = ""
    return d, words


_SUBJECTS = ("maths|mathematics|statistics|physics|chemistry|biotechnology|botany|zoology|psychology|economics|political science|politics|history|"
             "malayalam|hindi|english|communicative english|commerce|self.?financing commerce|commerce,? self.?financing|physical education")
_ONLY = re.compile(rf"^(?:both |all )?(?:from |of )?(?:the )?(?:(?:department|dept\.?) of (?:{_SUBJECTS})|(?:{_SUBJECTS})(?: (?:department|dept\.?))?)$", re.I)
# "Anu and Binu of the Department of Physics"; not when the department is another college's
_OF_DEPT = re.compile(rf",?\s(?:of|from)\s(?:the\s)?((?:Department|Dept\.?)\sof\s(?:{_SUBJECTS})|(?:{_SUBJECTS})\s(?:Department|Dept\.?))\b(?!,?\s(?!Newman)(?:[A-Z][\w.'’]*\s)+College)", re.I)
# Words that begin with a capital letter before a department but are not a person's name: "Essay Writing (English)"
_NOT_NAMES = re.compile(r"\b(students?|team|teams|winners?|college|university|department|dept|prize|place|essay|writing|elocution|recitation|poetry|poem|story|debate|quiz|"
                        r"speech|song|music|drama|skit|mime|competition|contest|olympiad|examination|exam|test|fest|festival|seminar|hunt|first|second|third|rank|grade|group|solo|light|extempore|reading|versification)\b", re.I)


def _only_department(t):
    return bool(_ONLY.match(re.sub(r"\s+", " ", t).strip(" .")))


def in_words(text):
    """"PS4" as "Physics, Semester 4"; anything else as it is."""
    d, words = read_class(text)
    return f"{NAMES.get(d, d.capitalize())}, {words}" if _CODE.match(str(text or "").strip(" .")) and d else str(text or "").strip()


_NAME_END = re.compile(r"((?:[A-Z][A-Za-z.'’-]*\s+)*[A-Z][A-Za-z.'’-]*)$")


def _names_before(chunk):
    """The names at the end of the words before a bracket: "won by Anu Thomas, Binu K. and Cinu P." gives all three."""
    out = []
    for part in reversed(re.split(r",\s*(?:and\s+)?|\s+and\s+|\s*&\s*", chunk.strip())):
        part = part.strip()
        if not part:
            continue
        m = _NAME_END.search(part)
        if not m:
            break
        if _NOT_NAMES.search(m.group(1)):
            break
        out.append(m.group(1))
        if m.group(1) != part:       # other words come first, so the list of names began here
            break
    return out[::-1]


def name_and_class(line):
    """"Anu Thomas, PS4" or "Anu Thomas (PS4)", as typed in the admin: ("Anu Thomas", "PS4")."""
    line = re.sub(r"\s+", " ", str(line or "")).strip()
    m = re.match(r"^([^,(]+?)\s*,?\s*\(([^()]+)\)\s*[.,;]?$", line)
    if m:
        return m.group(1), m.group(2).strip()
    n, _, c = line.partition(",")
    return n.strip(), c.strip()


def students(text, lines="", chosen=()):
    """[(name, department, class in words)]. The class can be a code, a programme or just the department. It is read from
    the Students box ("name, class" or "name (class)") and, for anyone not given one there, from the text: "Name (class)"
    or "Name of the Department of Physics". Names whose department cannot be told are left out."""
    text, in_text, at = str(text or ""), [], 0
    marks = [(m, m.group(1).strip()) for m in re.finditer(r"\(([^()]{2,80})\)", text)] + [(m, m.group(1)) for m in _OF_DEPT.finditer(text)]
    for m, c in sorted(marks, key=lambda x: x[0].start()):
        if m.start() < at:
            continue
        before, at = text[at:m.start()], m.end()
        before = re.split(r"[:;\n]|(?<=[a-z0-9]{3})[.!?]\s", before)[-1]
        if _CODE.match(c) or _CLASSLIKE.search(c) or _only_department(c):
            in_text += [(n, c) for n in _names_before(before)]
    box = [name_and_class(x) for x in str(lines or "").splitlines() if x.strip()]
    key = lambda n: re.sub(r"[^a-z]", "", n.lower())
    told = {key(n): c for n, c in in_text}
    found = [(n, c or told.get(key(n), "")) for n, c in box if n]
    if not any(c for _, c in found):
        found = in_text
    out = []
    for n, c in found:
        d, words = read_class(c, chosen)
        if d and (n, d, words) not in out:
            out.append((n, d, words))
    return out


def _and(names):
    return names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]


def text_for(people, dept):
    """The department's own students, class by class: "Anu, Binu and Cinu (MSc Mathematics); Dinu (Semester 4)."."""
    groups = {}
    for n, d, c in people:
        if d == dept:
            groups.setdefault(c, []).append(n)
    if not groups:
        return ""
    t = "From the department: " + "; ".join(_and(v) + (f" ({c})" if c else "") for c, v in groups.items())
    return t if t.endswith(".") else t + "."        # "Binu K." already ends with a full stop
