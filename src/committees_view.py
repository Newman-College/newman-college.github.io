# -*- coding: utf-8 -*-
"""Helpers for showing the 2026–27 committees (committees_2627.py) on the website.

canon(name)       -> (name as on the teacher's profile, or as printed; profile slug or None)
members(title)    -> [(name, role), ...] of a committee, found by its title (case and punctuation ignored)
mem_rows(members) -> the same, with consecutive people in the same role joined: [(role, [names])]
"""
import re
from difflib import SequenceMatcher
from committees_2627 import COMMITTEES

TITLES = {"prof", "dr", "fr", "sr", "mr", "ms", "mrs", "rev", "sri", "smt", "capt", "maj", "msgr", "principal", "the"}
SINGULAR = {"Joint Conveners": "Joint Convener", "Joint Coordinators": "Joint Coordinator", "Members": "Member", "Teacher Representatives": "Teacher Representative",
            "Teacher representatives": "Teacher Representative", "Nodal Officers": "Nodal Officer", "Joint Editors": "Joint Editor", "Associate Editors": "Associate Editor",
            "Joint Directors": "Joint Director", "Board Members": "Board Member", "Vice Principals": "Vice Principal", "Programme Officers": "Programme Officer"}
PLURAL = {v: k for k, v in SINGULAR.items() if k[0].isupper() and k != "Teacher representatives"}


def _toks(n):
    return [t for t in re.findall(r"[a-z]+", n.lower()) if t not in TITLES]


_PEOPLE = None
def _people():
    global _PEOPLE
    if _PEOPLE is None:
        import build as B
        _PEOPLE = []
        for s in B.ORDER:
            for f in B.DEPARTMENTS[s]["faculty"]:
                _PEOPLE.append((f["name"], B.fac_slug(f["name"]), frozenset(_toks(f["name"])), "".join(_toks(f["name"]))))
    return _PEOPLE


# Printed names that are another form of a teacher's name on the website
ALIASES = {"Prof. Dr. Sr. Noel Rose": "Prof. Dr. Sr. Biji M. P.", "Fr. Dr. Georgekutty K.K.": "Dr. Fr. Georgekutty Kochuchakkalackal",
           "Ms. Liz Dominic": "Ms. Liss Dominic", "Ms. Anju S.": "Ms. Anju S. Kumar", "Dr. Cintil Jose": "Dr. Cintil Jose Chirayil",
           "Ms. Bindhu Jose": "Ms. Bindu Joseph", "Fr. Dr. Georgekutty Kochuchackalckal": "Dr. Fr. Georgekutty Kochuchakkalackal",
           "Mr. Mathws M.J.": "Mr. Mathews M. J.", "Mr. Mathews M.J.": "Mr. Mathews M. J.", "Heads of the Department": "Heads of the Departments",
           "Head of the Departments": "Heads of the Departments", "Fr. Alen Alex Vellamkunnel": "Rev. Fr. Alen Alex Vellamkunnel",
           "Fr. Alen Alex Vellamkunnel": "Rev. Fr. Alen Alex Vellamkunnel"}

_CACHE = {}
def canon(name):
    """The name shown on the website: a teacher's profile name when the printed name is clearly theirs (spelling slips and
    titles such as Capt./Maj. or Ms./Dr. are put right this way); otherwise the name as printed. Words in brackets after a
    name, such as (Principal), are kept."""
    if name in _CACHE: return _CACHE[name]
    m = re.match(r"^(.*?)\s*(\([^)]*\))?\s*$", name)
    base, note = m.group(1), m.group(2) or ""
    base = ALIASES.get(base, base)
    toks = _toks(base); key = frozenset(toks); flat = "".join(toks)
    hit = None
    if len(flat) >= 6:
        hit = next((p for p in _people() if p[2] == key or p[3] == flat), None)
        if not hit:
            best = max(_people(), key=lambda p: SequenceMatcher(None, flat, p[3]).ratio())
            r = SequenceMatcher(None, flat, best[3]).ratio()
            if r >= 0.92 or (r >= 0.88 and len(best[2]) == len(set(toks))): hit = best
    if note in ("(Principal)",) and hit: note = "(Principal)"
    out = ((hit[0] if hit else base) + (" " + note if note else ""), hit[1] if hit else None)
    _CACHE[name] = out
    return out


def split_note(shown):
    """"Prof. Dr. Jenni K. Alex (Principal)" -> ("Prof. Dr. Jenni K. Alex", "Principal")"""
    m = re.match(r"^(.*?)\s*\(([^)]*)\)\s*$", shown)
    return (m.group(1), m.group(2)) if m else (shown, "")


def _norm(t):
    return re.sub(r"[^a-z0-9]+", " ", t.lower().replace("’", "'")).strip()


def find(title):
    """(section, group, committee title, members) for a committee title, or None."""
    k = _norm(title)
    for s, gs in COMMITTEES:
        for g, cs in gs:
            for c, ms in cs:
                if _norm(c) == k: return s, g, c, ms
    return None


def members(title):
    hit = find(title)
    return list(hit[3]) if hit else []


def mem_rows(ms):
    """Group consecutive people with the same role; plural or singular role names follow the number of people."""
    rows = []
    for n, r in ms:
        if rows and rows[-1][0] == r and r: rows[-1][1].append(n)
        else: rows.append([r, [n]])
    out = []
    for r, ns in rows:
        if len(ns) == 1: r = SINGULAR.get(r, r)
        elif r in PLURAL: r = PLURAL[r]
        out.append((r, ns))
    return out


def all_names():
    return [n for s, gs in COMMITTEES for g, cs in gs for c, ms in cs for n, r in ms]
