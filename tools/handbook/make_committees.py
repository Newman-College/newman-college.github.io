"""Builds src/committees_2627.py from rows.json (the Task Force tables of the Handbook & Calendar 2026-27).
    python3 make_committees.py rows.json ../../src/committees_2627.py
TITLE_FIX and MEMBER_FIX hold corrections found by checking the printed pages; review them for a new handbook."""
import json, re, itertools, pprint
import sys
rows = json.load(open(sys.argv[1]))
start = next(i for i, r in enumerate(rows) if 'TASK FORCE' in r['title'])
rows = rows[start:]

TITLE_FIX = {
 "REV. DR. JOHN VALLAMATTAM MEMORIAL / INTER-COLLEGIATE ELOCUTION": "REV. DR. JOHN VALLAMATTAM MEMORIAL INTER-COLLEGIATE ELOCUTION",
 "MAR GEORGE PUNNAKOTTIL SACERDOTAL / GOLDEN JUBILEE MEMORIAL INTER-COLLEGIATE ELOCUTION": "MAR GEORGE PUNNAKOTTIL SACERDOTAL GOLDEN JUBILEE MEMORIAL INTER-COLLEGIATE ELOCUTION",
 "PROF. C.J. THOMAS MEMORIAL INTER-COLLEGIATE / ENGLISH LITERARY QUIZ (LITT-REGATTA)": "PROF. C.J. THOMAS MEMORIAL INTER-COLLEGIATE ENGLISH LITERARY QUIZ (LITT-REGATTA)",
 "MAR GEORGE PUNNAKOTTIL SACERODOTAL GOLDEN / JUBILEE MEMORIAL LECTURE": "MAR GEORGE PUNNAKOTTIL SACERDOTAL GOLDEN JUBILEE MEMORIAL LECTURE",
 "CENTRE FOR SKILL DEVELOPMENT COURSES AND CAREER / PLANNING (CSDCCP)": "CENTRE FOR SKILL DEVELOPMENT COURSES AND CAREER PLANNING (CSDCCP)",
 "5. SC / ST CELL": "5. SC/ST CELL",
 "X. COMMON EVENTS/ PUBLIC LECTURES / DR. GEORGE JOSEPH ENDOWMENT / INTER-COLLEGIATE MATHEMATICS QUIZ": "X. X / DR. GEORGE JOSEPH ENDOWMENT INTER-COLLEGIATE MATHEMATICS QUIZ",
 "V. STUDENT SUPPORT SERVICES / AMENITIES / INDUCTION PROGRAMME": "V. X / INDUCTION PROGRAMME",
 "IX. EXTENSION / OUTREACH ACTIVITIES / NCC": "IX. X / NCC",
 "13. STUDY / TRAINING CENTRES / GANDHIAN STUDY CENTRE": "13. STUDY AND TRAINING CENTRES / GANDHIAN STUDY CENTRE",
 "10.ADD ON/ CERTIFICATE COURSES / CERTIFICATE AND VALUE ADDED COURSES": "10. ADD-ON AND CERTIFICATE COURSES / CERTIFICATE AND VALUE ADDED COURSES",
}
SECTIONS = {"I": "General administration", "II": "Academic committees", "III": "Administrative committees", "IV": "Student-related committees and cells",
            "V": "Student support services and amenities", "VI": None, "VII": "Publications", "VIII": "Student clubs", "IX": "Extension and outreach",
            "X": "Common events and public lectures", "XI": "Newman Self-Financing Forum (NESFF)", "XII": "National Digital Library of India (NDLI)"}
ROMAN = re.compile(r'^(XII|XI|X|IX|VIII|VII|VI|V|IV|III|II|I)\.?\s+(.*)$')
NUM = re.compile(r'^(\d+)\s*\.\s*(.*)$')
ACR = set("""NIRF AISHE KSHEC ERP LMS KIRF MGU UGP CIE FIST DST IIC IPR IEDC OBE CBCS ICT PG UG UGC PMUSHA PTA SPARK DBT PBAS CSDCCP CPGS ICC SGRC
SC/ST OBC SQAC PSC UPSC CPT-CA NET CSIR UBA NHRDC CSM AIACHE IJPCL IQAC NCC NSS IGNOU DRC NESFF NDLI ASAP FFF SC ST II RTI ID""".split())
SMALL = {"and", "of", "the", "for", "in", "on", "with", "to", "a", "an", "by", "under", "&"}
WORD_FIX = {"COMMITES": "Committees", "COMMITTES": "Committees", "COMMITEE": "Committee", "CEL": "Cell", "SACERODOTAL": "Sacerdotal"}
PHRASE_FIX = [("Smart Class Rooms", "Smart Classrooms"), ("On Line ", "Online "), ("Web Site", "Website"), ("IQAC - E News Letter", "IQAC e-Newsletter"),
              ("(News Letter)", "(Newsletter)"), ("Bhoomitrasena’ Project", "Bhoomithrasena Project"), ("NET- CSIR", "NET-CSIR"), ("ERP/ LMS", "ERP/LMS"),
              ("MGU – UGP", "MGU–UGP"), ("E.d. Club", "E.D. Club"), ("Liaison with the D.d. Office", "Liaison with the D.D. Office"), (" :", ""), (":", ""),
              ("Mar. Mathew", "Mar Mathew"), ("Lab a Block", "Lab A Block"), ("Lab e Block", "Lab E Block"), ("(Share a Bread)", "(Share a Bread)"), ("Self Financing", "Self-Financing"),
              ("(Kerala Startup Mission)", "(Kerala Startup Mission)"), ("Dept. of", "Department of"), ("Committee Committee", "Committee"), ("Institutional Activities Committees", "Institutional Activities Committees")]

def tc(s):
    s = re.sub(r'\s+', ' ', s).strip().rstrip(':').strip()
    s = re.sub(r'\(\s+', '(', re.sub(r'\s+\)', ')', s)).replace('ANTI - ', 'ANTI-').replace('NET- CSIR', 'NET-CSIR').replace('ERP/ LMS', 'ERP/LMS')
    out = []
    for i, w in enumerate(s.split(' ')):
        core = re.sub(r'^[(‘\'"]+|[)’\'",:]+$', '', w)
        if core.upper() in WORD_FIX: out.append(w.replace(core, WORD_FIX[core.upper()])); continue
        if core in ACR or re.fullmatch(r'(?:[A-Z]\.){2,}', core) or all(x in ACR for x in core.split('/') if x):
            out.append(w); continue
        if i > 0 and core.lower() in SMALL:
            out.append(w.lower()); continue
        def cap(m): return m.group(0)[:1].upper() + m.group(0)[1:].lower()
        out.append(re.sub(r"[A-Za-z][A-Za-z’']*", cap, w))
    t = ' '.join(out)
    t = re.sub(r"’S\b", "’s", t)
    for a, b in PHRASE_FIX: t = t.replace(a, b)
    return t.strip()

STUDENT = re.compile(r'student|scholar|senior category|freshers category', re.I)
ROLE_FIX = [(r'^\(?\s*Convener\s*\)?$', 'Convener'), (r'^\(?\s*Coordinator\s*\)?$', 'Coordinator'), (r'^Convenor$', 'Convener'), (r'Co-ordinator', 'Coordinator'),
            (r'Nodel', 'Nodal'), (r'Office Superintend$', 'Office Superintendent'), (r'^Assist\. ', 'Assistant '), (r'Chief Supt\.', 'Chief Superintendent'),
            (r'Asst\.', 'Assistant'), (r'^Admin of OET Exam$', 'Administrator, OET Examinations'), (r'Staff Incharge', 'Staff in charge'), (r'Advisor', 'Adviser'),
            (r' of CA Exam$', ', CA Examinations'), (r' of IGNOU Exam$', ', IGNOU Examinations'), (r' of Examinations$', ', University Examinations'),
            (r'^Centre Director \(Nominated by the principal\): \(Chair\)$', 'Centre Director (Chair), nominated by the Principal'),
            (r'^Janamaithri Beat officer from the local police station$', 'Janamaithri Beat Officer, local police station'),
            (r'^Representative from - ASAP$', 'Representative, ASAP'), (r'Councilor', 'Councillor'), (r'^Coordinator Member$', 'Coordinator'), (r'^Administrator of Self Financing Division$', 'Director, Self-Financing Division')]
def fix_role(r):
    r = re.sub(r'\s+', ' ', r).strip()
    for a, b in ROLE_FIX: r = re.sub(a, b, r)
    return r

def clean_name(n):
    n = re.sub(r'\s+', ' ', n).strip().lstrip('.').strip().replace(' ,', ',')
    n = n.replace('( ', '(').replace(' )', ')').replace('Prof. (Dr.)', 'Prof. Dr.').replace('Ms .', 'Ms.').replace('Dr.Sr.', 'Dr. Sr.').replace('Dr.Sona', 'Dr. Sona')
    n = re.sub(r'(?<=\.)(?=[A-Z][a-z])', ' ', n)      # "Mr.Noble" -> "Mr. Noble"
    n = re.sub(r'\bC \. ', 'C. ', n)
    return n

# Committees whose handbook rows the table reader got wrong (checked against the printed pages), and errors in the printed
# handbook confirmed by Fr. Eldho on 29 Nov 2026: the Anti-Ragging Squad's convener is Maj. Prageesh C. Mathew, and the
# Staff Adviser is Dr. M. V. Krishnakumar (not Mr. Biju Peter)
MEMBER_FIX = {
 "Library Advisory Committee": [("Prof. Dr. Jenni K. Alex (Principal)", "Chairman"), ("Ms. Liz Jacob (Librarian)", ""), ("Mr. Biju Peter", "Members"), ("Dr. Divya James", "Members"),
                                ("Ms. Sona George", "Members"), ("Dr. Anju T.R", "Members"), ("Fr. Benson N. Antony", "Members"), ("Dr. Sr. Bincy C.J.", "Members"), ("STUDENT", "")],
 "Professional Ethics & Code of Conduct Committee": [("Prof. Dr. Jenni K. Alex (Principal)", "Chairman"), ("PTA Vice President", "Vice Chairman"), ("Mr. Biju Peter", "Convener"),
      ("Fr. Benson N. Antony (Bursar)", "Members"), ("Dr. Sr. Bincy C.J. (NSS Officer)", "Members"), ("Dr. Ratheesh E.R. (NSS Officer)", "Members"), ("Maj. Prageesh C. Mathew (NCC Officer)", "Members"),
      ("Ward Councillor, Municipal Council", "Members"), ("Dr. Ajomy Maria Joseph (Coordinator, Women’s Cell)", "Members"), ("Dr. Afina Mary Saju (Coordinator, Women’s Cell)", "Members"),
      ("Mr. Noble C. Kurian", "Members"), ("STUDENT", "")],
 "College Protection Group (CPGS)": None,   # rows fixed below
 "Minority Cell": [("Dr. Sr. Leena P. Kuriakose", "Adviser"), ("Fr. Benson N. Antony", "Teacher Representatives"), ("Dr. Jerome K Jose", "Teacher Representatives"),
                   ("Dr. Alex Joseph", "Teacher Representatives"), ("Dr. Anu Mary Joseph", "Teacher Representatives"), ("STUDENT", "")],
 "Anti-Ragging Committee": [("Prof. Dr. Jenni K.Alex (Principal)", "Chairman"), ("Mr. Biju Peter", "Member"), ("Maj. Prageesh C. Mathew", "Teacher Representative"),
      ("Dr. Jerome K. Jose", "Member"), ("Ms. Jisha Jacob", "Teacher Representative"), ("Sr. Jayamol Thomas", "Office Superintendent"), ("Sub Inspector of Police, Thodupuzha", "Member"),
      ("Sri. Sabu Neyyasseri", "Representative of Local Media"), ("Mr. N. Raveendran", "Representative of NGO"), ("Mr. Joy Kizhakkel", "PTA Vice President"), ("STUDENT", "")],
 "Green Pavilion": [("Dr. Sr. Mariat George", "Convener"), ("Dr. Anju T.R.", "Joint Conveners"), ("Dr. Jaiby Cyriac", "Joint Conveners")],
}

out = []; sec = grp = None
for (title, committee), g in itertools.groupby(rows, key=lambda x: (x['title'], x['committee'])):
    g = list(g)
    title = TITLE_FIX.get(title, title)
    if title.startswith('4. ANTI-RAGGING SQUAD'): title = '4. ANTI-RAGGING SQUAD'
    parts = [p.strip() for p in title.split(' / ') if p.strip() and p.strip() != 'TASK FORCE']
    ctitle = None
    for p in parts:
        m = ROMAN.match(p)
        if m:
            if not (sec and sec.get('key') == m.group(1)):
                sec = {'key': m.group(1), 'title': SECTIONS[m.group(1)], 'groups': []}; out.append(sec); grp = None
            if m.group(1) in ("I", "XI", "XII"): ctitle = sec['title']
            continue
        m = NUM.match(p)
        if m:
            if not (grp and grp['title'] == tc(m.group(2))):
                grp = {'title': tc(m.group(2)), 'committees': []}; sec['groups'].append(grp)
            continue
        ctitle = tc(p)
    if committee: ctitle = tc(committee)
    if sec['title'] is None: continue
    if grp is None:
        grp = {'title': '', 'committees': []}; sec['groups'].append(grp)
    if ctitle is None: ctitle = grp['title']
    members = []
    for r in g:
        n = clean_name(r['name']); role = fix_role(r['role'])
        if not n: continue
        if STUDENT.search(role) or n.startswith('Two student representatives') or re.search(r'\b(I|II|III) (B\.|M\.|PG|UG)', n):
            members.append(("STUDENT", "")); continue
        if re.fullmatch(r'Advisory Committee:?', n): continue
        if n.endswith('; Advisory Committee:'): n = n[:-len('; Advisory Committee:')]
        members.append((n, role))
    if ctitle in MEMBER_FIX and MEMBER_FIX[ctitle]: members = list(MEMBER_FIX[ctitle])
    if ctitle == "College Protection Group (CPGS)":
        members = [(n, "" if n.startswith("Corporation") else r) for n, r in members]
        # The printed table gives Fr. Benson "Station House Officer (SHO)"; he is the Bursar (confirmed by Fr. Eldho, 29 Nov 2026)
        fixed = []
        for n, r in members:
            if n.startswith("Fr. Benson"): fixed += [(n, "Bursar"), ("Station House Officer (SHO)", "")]
            else: fixed.append((n, r))
        members = fixed
        members = [(("Ward Councillor, Corporation or Municipality" if n.startswith("Corporation") else n), r) for n, r in members]
    # several names in one cell
    split = []
    for n, r in members:
        if n != "STUDENT" and ', ' in n and re.search(r', (Mr|Ms|Dr|Maj|Fr|Sr|Prof|Rev)\.', n):
            split += [(x, r) for x in re.split(r', (?=(?:Mr|Ms|Dr|Maj|Fr|Sr|Prof|Rev)\.)', n)]
        else: split.append((n, r))
    members = split
    # student names are left out; one line stands for them
    if any(n == "STUDENT" for n, r in members):
        members = [m for m in members if m[0] != "STUDENT"] + [("Student representatives", "")]
    grp['committees'].append({'title': ctitle, 'members': members})

data = [(s['title'], [(g['title'], [(c['title'], c['members']) for c in g['committees']]) for g in s['groups']]) for s in out if s['title']]
n = sum(len(cs) for s, gs in data for g, cs in gs); m = sum(len(ms) for s, gs in data for g, cs in gs for c, ms in cs)
print(len(data), 'sections', n, 'committees', m, 'member rows')
with open(sys.argv[2], 'w', encoding='utf-8') as f:
    f.write('# -*- coding: utf-8 -*-\n"""Task Force 2026–27: every committee, cell, club and forum, from the college Handbook & Calendar 2026–27 (pages 31–95).\n'
            'Generated from the handbook tables, then checked against the printed pages. Names are as printed; the website shows a teacher\'s\n'
            'name as on their profile when it matches one. Student representatives are not named here (the handbook names them).\n'
            'COMMITTEES = [(section, [(group, [(committee, [(name, role), ...]), ...]), ...]), ...]; an empty group title means the\n'
            'committees stand on their own in the section."""\n\nCOMMITTEES = ')
    f.write(pprint.pformat(data, width=160, sort_dicts=False))
    f.write('\n')
for s, gs in data:
    print('##', s)
    for g, cs in gs:
        print('  #', g, '|', '; '.join(c for c, ms in cs))
