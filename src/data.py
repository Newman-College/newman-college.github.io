# -*- coding: utf-8 -*-
"""
Content for the Newman College website model.
Every fact here was taken from newmancollege.ac.in (read 24 Nov 2026).
Where the current site has no data, the field is left empty and the page
shows a "to be added by the department" placeholder instead of invented content.
"""

SITE = "https://newmancollege.ac.in"
U = SITE + "/uploads/"

COLLEGE = {
    "name": "Newman College",
    "place": "Thodupuzha",
    "full": "Newman College, Thodupuzha",
    "tagline": "First institution of higher education in Idukki district · Since 1964",
    "logo": U + "2024/05/newmancollege.png",
    "favicon": U + "2017/08/cropped-fav-newman-270x270.png",
    "address": "Newman College, Thodupuzha, Idukki District, Kerala – 685 585",
    "phones": ["04862-222686", "04862-229797"],
    "ignou_phone": "04862-229086",
    "fax": "04862-229797",
    "email": "principal@newmancollege.ac.in",
    "facebook": "https://www.facebook.com/profile.php?id=61577917393732&mibextid=ZbWKwL",
    "instagram": "https://www.instagram.com/newmancollegeofficial/",
    "youtube": "https://www.youtube.com/@NewmanCollegeThodupuzha",
    "map_embed": "https://www.google.com/maps/embed?pb=!1m14!1m8!1m3!1d15721.674575029103!2d76.7244532!3d9.8990472!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x0%3A0x53af8f0183da83dc!2sNewman+College+Thodupuzha!5e0!3m2!1sen!2sin!4v1501657845742",
    "map_link": "https://maps.google.com/maps?ll=9.899047,76.724453&z=14&t=m&hl=en-US&gl=IN&mapclient=embed&cid=6030195662742258652",
    "jubilee_video": "https://www.youtube.com/watch?v=IRg8XbM_KlY",
    "fee_portal": "https://feebook.southindianbank.bank.in/FeeBookUser/userhome",
    "linways": SITE + "/linways-app/",
    "admission_portal": "https://newmancollegev4.linways.com/v4/adm-applicant/login",
    "mgu_cap": "https://cap.mgu.ac.in",
    "alumni_login": SITE + "/alumni-login/",
    "opac": "https://newman.libsoft.org/",
    "digital_library": "https://newmandigital.libsoft.org/",
}

# Hero / banner images (hot-linked from the live site; the design falls back

STATS = [
    ("1964", "Established"),
    ("A++", "NAAC 4th cycle (CGPA 3.71)"),
    ("6", "Research centres"),
    ("14", "UG Honours programmes"),
    ("6", "PG programmes"),
    ("26", "Acre campus"),
    ("50,431", "Library books"),
    ("3", "Journals with ISSN"),
]

ANNOUNCEMENTS = [
    ("2026-07-31", "Admission 2026: PG", "/news-events/admission-2026-pg/"),
    ("2026-07-31", "Congratulations to our PG rank holders", "/news-events/congratulations-to-our-pg-rank-holders/"),
    ("2026-07-29", "Congratulations on patent publication", "/news-events/congratualtions-to-patent-publication/"),
    ("2026-06-30", "Admission 2026: Important dates", "/news-events/admission-important-dates/"),
    ("2026-06-30", "Admission 2026: Community quota", "/news-events/admission-2026-community-quota/"),
    ("2026-06-30", "Admission 2026: Programmes", "/news-events/admission-2026-programmes/"),
    ("2026-06-30", "Admission 2026: Important details", "/news-events/admission-2026-important/"),
    ("2026-06-25", "Congratulations on patent publication", "/news-events/congratulations-for-patent-publication/"),
    ("2026-06-18", "Admission 2026: Help desk", "/news-events/admission-help/"),
    ("2026-06-12", "Workshop on Computational Chemistry", "/news-events/workshop-on-computational-chemistry/"),
    ("2026-06-10", "Congratulations to our UG rank holders", "/news-events/congratulations-to-our-ug-rank-holders/"),
    ("2026-06-09", "Career orientation seminar in Statistics", "/news-events/career-orientations-seminar-in-statistics/"),
    ("2026-06-08", "World Environment Day: Invited talk", "/news-events/world-environment-day-invited-talk/"),
    ("2026-06-05", "Environment Day: E-poster competition", "/news-events/environment-day-e-poster-competition/"),
    ("2026-04-30", "Congratulations to our placement achievers", "/news-events/congratulations-to-placement-achieviers/"),
    ("2026-04-30", "CM-Prathibha Scholarship winners", "/news-events/congratulations-to-the-cm-prathibha-scholarship-winners/"),
    ("2026-03-31", "Department of Economics elevated as Research Centre", "/news-events/economics-department-elevated-as-research-centre/"),
    ("2026-03-02", "Newman College excels in KIRF ranking", "/news-events/newman-college-excels-in-kirf-ranking/"),
    ("2026-02-22", "Patent by Dr. Sr. Mariat George published", "/news-events/congratulations-to-dr-sr-mariat-george-for-securing-patent/"),
    ("2025-12-19", "AIST 2025", "/news-events/aist-2025/"),
    ("2025-12-03", "E-Newsletter", "/news-events/e-newsletter/"),
]

# --------------------------------------------------------------------------
# History and governance
# --------------------------------------------------------------------------
ABOUT_PARAS = [
    "Newman College, Thodupuzha, founded in 1964, is the first institution of higher education in Idukki district. "
    "It is a first-grade, aided, minority Christian college run by the Corporate Educational Agency of the Diocese of "
    "Kothamangalam and named after St. John Henry Newman. The college is affiliated to Mahatma Gandhi University, "
    "Kottayam, and recognised by the UGC under Sections 2(f) and 12(B).",
    "The college was established to serve students from economically weaker rural and tribal communities of the high "
    "ranges, and admits students of all communities without discrimination. Its 26-acre campus sits at the doorstep of "
    "Idukki district in the Western Ghats.",
    "Newman was first accredited by NAAC in 2000 with Three Star status, re-accredited with an 'A' grade in 2007 and in 2016 (CGPA 3.32), and in the fourth cycle (2024) "
    "with A++ and a CGPA of 3.71, the highest grade in Idukki district. It was a DBT Star College (2021–2025), is a UGC Paramarsh mentor institution, and has received support from DST-FIST, RUSA, "
    "UGC STRIDE and KSCSTE-SARD.",
]

SOCIAL_IDEALS = [
    "Instilling spiritual and moral values in students.",
    "Training in socially productive services to build socially responsible citizens.",
    "Promoting ecological awareness through biodiversity, organic farming, vermicompost and recycling.",
]

MILESTONES = [
    ("1963", "Application for the college submitted to the University (21 October)."),
    ("1964", "Provisional sanction (5 May); foundation stone laid by Rev. Fr. Thomas Peechatt (9 May)."),
    ("1964", "College office opened in the town church building by Rev. Dr. John Vallamattam, Founder Secretary (27 May)."),
    ("1964", "Rev. Dr. Theobald C.M.I. takes charge as the first Principal (21 June)."),
    ("1964", "Inaugurated by H.E. Rt. Rev. Dr. Mathew Pothanamuzhy with 400 students (7 July); moves to the permanent campus (15 December)."),
    ("1965", "Ten thousand volumes added to the library through Rev. Fr. Paul Tharaniyil (3 December)."),
    ("1967", "First-grade status: degree programmes begin in Mathematics, Chemistry, Zoology, English, Economics and History."),
    ("1984", "MSc Mathematics launched."),
    ("1993", "Physics becomes a postgraduate department."),
    ("1998", "English becomes a postgraduate department."),
    ("2000", "First NAAC accreditation with Three Star status."),
    ("2002", "Alumni Association inaugurated by Dr. D. Babu Paul IAS (9 February)."),
    ("2005", "Dr. A.P.J. Abdul Kalam visits the college (18 December)."),
    ("2006", "Physics recognised as a Research Centre of MG University."),
    ("2007", "NAAC re-accreditation with 'A' grade."),
    ("2009", "English recognised as a Research Centre (14 July)."),
    ("2016", "NAAC re-accreditation with 'A' grade, CGPA 3.32."),
    ("2018", "Chemistry recognised as a Research Centre; first PhD awarded (Physics)."),
    ("2021", "DBT Star College scheme sanctioned; Department of Psychology established."),
    ("2024", "NAAC 4th cycle: A++ with CGPA 3.71; Diamond Jubilee celebrations."),
    ("2025", "Commerce and Mathematics (21 October) recognised as Research Centres."),
    ("2026", "Economics recognised as a Research Centre; KIRF recognition."),
]

MANAGEMENT = [
    ("Mar George Madathikandathil", "Patron · Bishop of Kothamangalam", U + "2017/08/Patron-Mar-GEORGE-MADATHIKANDATHIL-Bishop-Koyhamangalam-Dioceses-240x300.png"),
    ("Rev. Dr. Msgr. Pius Malekandathil", "Manager", U + "2017/08/IMG-20210605-WA0038-780x470-1.jpg"),
    ("Rev. Dr. Paul Parathazham", "Secretary, Higher Education", U + "2023/08/Paul.png"),
    ("Prof. Dr. Jenni K. Alex", "Principal", U + "2026/11/jenni-k-alex-office.jpg"),
    ("Prof. Biju Peter", "Vice-Principal", U + "2024/06/Biju.jpg"),
    ("Capt. Prageesh C. Mathew", "Vice-Principal", U + "2019/01/facebook_1544278979630.jpg"),
    ("Rev. Fr. Benson N. Antony", "Bursar", U + "2023/08/benson.png"),
    ("Rev. Fr. Alen Alex Vellamkunnel", "Director, Self-Financing Division", U + "2026/11/fr-alan-vellamkunnel.jpg"),
]

PRINCIPAL = {
    "name": "Prof. Dr. Jenni K. Alex",
    "role": "Principal",
    "qual": "MA (Economics), MA (Sociology), BEd, PhD",
    "photo": U + "2024/06/jenni-sir_2326x1797_acf_cropped.jpg",
    "message": [
        "Newman stands for education that is holistic, professional and socially relevant. Each student is unique, and "
        "our task as educators is to nurture that uniqueness and prepare them for life. We remember with gratitude the "
        "founders, administrators, faculty, non-teaching staff and alumni whose work built this institution.",
        "Quality assurance must shape every part of what we do, so that our students become competent, morally upright "
        "and socially responsible people who can thrive anywhere in the world and serve their communities.",
    ],
}


# --------------------------------------------------------------------------
# Programmes
# --------------------------------------------------------------------------
UG = [
    ("BA (Hons) History", "history", ""),
    ("BA (Hons) Economics", "economics", ""),
    ("BA (Hons) English", "english", ""),
    ("BA (Hons) Malayalam", "malayalam", ""),
    ("BSc (Hons) Psychology", "psychology", ""),
    ("BSc (Hons) Mathematics", "mathematics", ""),
    ("BSc (Hons) Physics", "physics", ""),
    ("BSc (Hons) Chemistry", "chemistry", ""),
    ("BSc (Hons) Botany", "botany", ""),
    ("BSc (Hons) Zoology", "zoology", ""),
    ("BCom (Hons) Finance and Taxation with Financial Markets", "commerce", ""),
    ("BCom (Hons) Finance and Taxation with Co-operation", "commerce-self-financing", "SF"),
    ("BCom (Hons) Co-operation with Financial Markets", "commerce-self-financing", "SF"),
    ("BCom (Hons) Logistics Management with Marketing", "commerce-self-financing", "SF"),
]
PG = [
    ("MSc Mathematics", "mathematics"),
    ("MSc Physics", "physics"),
    ("MSc Chemistry", "chemistry"),
    ("MCom Finance and Taxation", "commerce"),
    ("MA English", "english"),
    ("MA Economics", "economics"),
]
PHD = [
    ("Physics", "physics", "2006"),
    ("English", "english", "2009"),
    ("Chemistry", "chemistry", "2018"),
    ("Commerce", "commerce", "2025"),
    ("Mathematics", "mathematics", "2025"),
    ("Economics", "economics", "2026"),
]

# --------------------------------------------------------------------------
# Schools of the college (as decided by the college, November 2026)
# --------------------------------------------------------------------------
SCHOOLS = [
    ("School of Languages and Literature (SLL)", "Languages & Literature", ["english", "malayalam", "hindi"]),
    ("School of Social Sciences (SSS)", "Social Sciences", ["economics", "history", "political-science"]),
    ("School of Physical and Mathematical Sciences (SPMS)", "Physical & Mathematical Sciences", ["mathematics", "physics", "chemistry", "statistics"]),
    ("School of Life and Behavioural Sciences (SLBS)", "Life & Behavioural Sciences", ["botany", "zoology", "psychology", "biotechnology"]),
    ("School of Commerce (SCOM)", "Commerce", ["commerce", "commerce-self-financing"]),
    ("School of Physical Education (SPE)", "Physical Education", ["physical-education"]),
]

# --------------------------------------------------------------------------
# Departments
# --------------------------------------------------------------------------
def _CS(name, guide, topic="", year="", status="Under supervision"):
    """A research scholar at the college's own research centre."""
    return {"name": name, "topic": topic, "year": year, "guide": guide, "status": status, "centre": "Newman College"}

def F(name, desig, qual, photo="", email="", head=False):
    return {"name": name, "desig": desig, "qual": qual, "photo": (U + photo) if photo and not photo.startswith("http") else photo,
            "email": email, "head": head}


DEPARTMENTS = {}

DEPARTMENTS["mathematics"] = {
    "name": "Mathematics",
    "title": "Department of Mathematics",
    "badge": "PG & Research Department",
    "est": "1964",
    "icon": "∑",
    "hero": "",
    "about": [
        "The department began in 1964 with the Pre-Degree programme. It gained First Grade status with affiliation for "
        "BSc Mathematics in 1967, and its first BSc batch graduated in 1970. MSc Mathematics was launched in 1984.",
        "On 21 October 2025 Mahatma Gandhi University recognised the department as a Research Centre. Current research "
        "covers graph theory and its applications, and algebraic coding theory and its connections with abstract "
        "algebra. The department was one of the four departments supported under the DBT Star College scheme (2021–2025).",
        "Students are encouraged to take part in NSS and NCC programmes on and off campus, including socially conscious "
        "initiatives, and alumni of the department work in many fields around the world.",
    ],
    "vision": "To provide educational outreach and community engagement that builds advanced knowledge across mathematics and supports progress in science and technology.",
    "mission": ["To identify, mentor and nurture mathematically inclined students in a supportive setting that encourages collaborative research and applications of mathematical theory."],
    "milestones": [
        ("1964", "Department begins with the Pre-Degree programme."),
        ("1967", "First Grade status with affiliation for BSc Mathematics."),
        ("1970", "First BSc Mathematics batch graduates."),
        ("1984", "MSc Mathematics launched."),
        ("2021", "Department supported under the DBT Star College scheme."),
        ("2025", "Recognised as a Research Centre of MG University (21 October)."),
    ],
    "programmes": [
        ("UG", "BSc (Hons) Mathematics", "Honours programme, 3–4 years (MGU-UGP, 2024 admission onwards)"),
        ("PG", "MSc Mathematics", "Two-year postgraduate programme, since 1984"),
        ("PhD", "PhD in Mathematics", "Research Centre of MG University"),
    ],
    "faculty": [
        F("Dr. Sona Jose", "Assistant Professor & Head · Research Guide", "MSc, PhD", "2017/10/WhatsApp-Image-2025-10-08-at-13.09.46.jpeg", "sona.jose@newmancollege.ac.in", True),
        F("Ms. Dary John", "Assistant Professor", "MSc, BEd, NET", "2025/10/DSC2039-scaled_150x150_acf_cropped.jpg"),
        F("Dr. Fr. Eldho K. Thomas", "Assistant Professor · Research Guide", "MSc, PhD, PDF", "2025/10/DSC2120-scaled_150x150_acf_cropped.jpg", "fr.dr.eldhokthomas@newmancollege.ac.in"),
        F("Mr. Mohammed Sinan C. C.", "Assistant Professor", "MSc, NET", "2025/03/WhatsApp-Image-2025-10-07-at-14.49.37.jpeg", "sinan@newmancollege.ac.in"),
        F("Dr. Visakh Narayanan", "Assistant Professor on Contract", "BSMS, PhD, PDF", "2026/06/WhatsApp-Image-2026-06-08-at-16.12.30.jpeg"),
        F("Ms. Amrutha Venugopal", "Assistant Professor on Contract", "MSc, BEd", "2025/10/WhatsApp-Image-2025-10-08-at-12.50.28.jpeg"),
    ],
    "research": {
        "centre": "Research Centre of Mahatma Gandhi University",
        "areas": ["Graph theory and its applications", "Algebraic coding theory and its connection with abstract algebra"],
        "guides": [
            ("Dr. Sona Jose", "Assistant Professor, Newman College"),
            ("Dr. Fr. Eldho K. Thomas", "Assistant Professor, Newman College"),
            ("Dr. Tony Augustine", "Assistant Professor, Nirmala College, Muvattupuzha"),
            ("Dr. Merin Jose", "Assistant Professor, Govt. Polytechnic College, Vandiperiyar"),
        ],
        "guides_note": "",
        "scholars": [],
        "phds": [],
        "projects": [
            ("A Study on the Limit Classifications of the Third-order Formally Symmetric Differential Expressions", "Dr. K. V. Alice", "UGC", "1,00,000"),
            ("A Study of Hopf Algebras", "M. C. Thomas", "UGC", "1,50,000"),
        ],
    },
    "publications": [
        ("Sona Jose, Germina K. A.", "On the distance pattern distinguishing number of a graph", "Journal of Applied Mathematics (Hindawi)", "2014"),
        ("Germina K. A., Sona Jose", "A creative review on distance pattern distinguishing sets in a graph", "Journal of Combinatorics, Information and System Sciences, 35, 219–228", "2012"),
        ("Germina K. A., Sona Jose", "Distance neighbourhood pattern matrices of trees", "International Mathematical Forum, 6(12), 591–604", "2011"),
        ("Germina K. A., Sona Jose", "Identifying graph automorphisms using dpd-sets", "Proc. International Conference on Algebra and its Applications (ICOAA 2011)", "2011"),
        ("Alphy Joseph, Germina K. A., Sona Jose", "Distance neighbourhood pattern matrices in graphs", "European Journal of Pure and Applied Mathematics, 3(4), 748–764", "2010"),
        ("Sona Jose, Germina K. A., Alphy Joseph", "Characterization of distance pattern distinguishing trees using matrices", "Proc. First International Conference on Mathematics and Statistics (AUS-ICMS'10)", "2010"),
    ],
    "highlights": [
        "A Research Centre of MG University.",
        "Two approved research guides on the department faculty.",
        "Supported under the DBT Star College scheme, 2021–2025 (with Botany & Biotechnology, Chemistry and Physics).",
        "UGC-funded minor research projects by faculty in differential equations and Hopf algebras.",
    ],
    "activities": [
        "Student participation in NSS and NCC programmes and community initiatives.",
    ],
    "facilities": [],
    "former": ["T. S. Chacko", "P. K. Joseph Panjikaran", "P. V. Joseph", "K. Bhaskaran Nair", "George Joson", "Sr. Mary Jacob",
               "Thomas Paily", "M. M. George", "Sr. Gracy Joseph", "Sr. Gracy Sebastian", "Aney Joseph",
               "Marykutty Thomas", "M. C. Thomas", "Rani John", "Baby Joseph", "Geetha Joseph",
               "Dr. K. V. Alice", "Prof. Nancy Jacob", "Pratheesh Mathew"],
    "src": SITE + "/departments-faculty/mathematics/",
}

DEPARTMENTS["physics"] = {
    "name": "Physics",
    "title": "Department of Physics",
    "badge": "PG & Research Department",
    "est": "1965",
    "icon": "⚛",
    "hero": "",
    "about": [
        "The department began in 1965, teaching supporting physics courses for other degree programmes. It became a full "
        "undergraduate department in 1981 and a postgraduate department in 1993, and has functioned as a Research Centre "
        "of Mahatma Gandhi University since 2006–07.",
        "Research spans nanomaterials, conducting polymers, photopolymers, photonics, opto-electronics, microwave "
        "electronics, astrophysics and quantum transport — including computational work on extremely scaled transistors "
        "using non-equilibrium Green's function methods. The college's first PhD was awarded in Physics in 2018, and the "
        "centre has produced eight PhD theses and more than 80 international peer-reviewed publications.",
        "The department is an IUCAA Centre for Astronomy Research and Development (ICARD), runs two telescopes for public "
        "sky-watch programmes, and is active in observational astronomy. A research team led by Dr. Joe Jacob was part of "
        "the discovery of the 'Saraswati' supercluster of galaxies.",
    ],
    "vision": "",
    "mission": [],
    "milestones": [
        ("1965", "Department begins, teaching supporting subjects for other degree courses."),
        ("1981", "Becomes a full department with undergraduate courses."),
        ("1993", "Elevated to a postgraduate department."),
        ("2006", "Recognised as a Research Centre of MG University (the department page gives 2007)."),
        ("2018", "First PhD of the college awarded (three theses in 2018)."),
        ("2022", "Two-week DBT STAR workshop hosted (February)."),
    ],
    "programmes": [
        ("UG", "BSc (Hons) Physics", "Honours programme, 3–4 years (MGU-UGP)"),
        ("PG", "MSc Physics", "Postgraduate programme since 1993"),
        ("PhD", "PhD in Physics", "Research Centre of MG University"),
    ],
    "faculty": [
        F("Mr. Noble C. Kurian", "Assistant Professor & Head", "MSc, BEd, NET, MTech, PGDHRM", "2024/02/DSC5373-scaled_150x150_acf_cropped.jpg", head=True),
        F("Dr. Beena Mary John", "Assistant Professor", "MSc, PhD, PDF", "2024/02/DSC5387-scaled_150x150_acf_cropped.jpg"),
        F("Dr. Indu Sebastian", "Assistant Professor", "MSc, PhD", "2017/10/Indhu_150x150_acf_cropped.jpg"),
        F("Dr. Sr. Simi N. J.", "Assistant Professor · Research Guide", "MSc, PhD", "2024/02/DSC6592-scaled_150x150_acf_cropped.jpg", "dr.sr.siminj@newmancollege.ac.in"),
        F("Dr. Subin Jose", "Assistant Professor", "MSc, PhD, PDF", "2024/02/DSC5378-scaled_150x150_acf_cropped.jpg", "drsubinjose@newmancollege.ac.in"),
        F("Dr. Jeen Maria Mathews", "Assistant Professor", "MSc, PhD", "2024/02/DSC00912-scaled_150x150_acf_cropped.jpg"),
    ],
    "research": {
        "centre": "Research Centre of Mahatma Gandhi University · IUCAA Centre for Astronomy Research and Development (ICARD)",
        "areas": ["Nanomaterials", "Conducting polymers", "Photopolymers", "Photonics and opto-electronics", "Microwave electronics", "Astrophysics", "Quantum transport (NEGF)", "Biophysics"],
        "guides": [("Dr. Sr. Simi N. J.", "Assistant Professor, Newman College")],
        "guides_note": "",
        "scholars": [
            ("Krishnaprasad K. R.", "Photonic quantum information processing", "2020"),
        ],
        "phds": [
            ("Aloysius Sabu N.", "Synthesis, characterization and electron beam irradiation studies of selected nanocrystalline tungstates and their polyaniline composites", "2018"),
            ("Babitha K. Kuniyil", "Synthesis and characterisation of cerium oxide nanoparticles and their composites", "2018"),
            ("Biju K. G.", "Radio and optical studies of a selected sample of giant radio galaxies and a merging galaxy Abell 407", "2018"),
            ("Sheena P. A.", "Studies on the properties of pristine and doped nickel oxide nanoparticles", "2021"),
            ("Umadevi K. S.", "Resonant properties of flexible split ring resonator metamaterial structures for different structural and dielectric parameters", "2021"),
            ("Sitha H.", "Title to be added", "2021"),
            ("Seenamol K. Stephen", "Synthesis and characterization of pristine and doped nanocrystalline BaWO4", "2022"),
            ("Francis Xavier P. A.", "Investigations on certain highly conducting polymer nanocomposites for technologically important applications", "2022"),
        ],
        "projects": [],
    },
    "publications": [],
    "pub_note": "More than 80 international peer-reviewed publications (per the Research Centres page); the itemised list is to be added.",
    "highlights": [
        "Eight PhDs awarded (2018–2022) — the first doctorates of the college.",
        "IUCAA Centre for Astronomy Research and Development (ICARD) with two telescopes for public sky-watch.",
        "Faculty part of the team that identified the 'Saraswati' supercluster of galaxies.",
        "Over 30 international research papers by faculty in five years (department page).",
        "Supported under DST-FIST, and under the DBT Star College scheme from 2021 to 2025.",
    ],
    "activities": [
        "Observational astronomy projects and public astronomy popularisation.",
        "Two-week DBT STAR workshop (February 2022).",
    ],
    "facilities": [
        "Computational facility for quantum transport in extremely scaled transistors (NEGF formalism).",
        "Two telescopes for sky-watch programmes.",
    ],
    "former": [],
    "src": SITE + "/departments-faculty/physics/",
}

DEPARTMENTS["chemistry"] = {
    "name": "Chemistry",
    "title": "Department of Chemistry",
    "badge": "PG & Research Department",
    "est": "1964",
    "icon": "❋",
    "hero": U + "2018/01/chemistry-cover_1445x346_acf_cropped.jpg",
    "about": [
        "The department began academic work in 1964 teaching intermediate chemistry, set up its pre-degree laboratory in "
        "1966, and introduced the three-year degree course in 1967 under Prof. V. A. Mathew (HOD) and Fr. Mathew "
        "Palamattam (Principal). MSc Chemistry followed in 2001, and the department became a Research Centre of MG "
        "University in 2018.",
        "Research focuses on biopolymers, electrochemistry for clean energy, amphiphilic biopolymers and eco-design, "
        "(bio)polymeric nanocomposites and nanomaterials for biomedical applications. The department has produced about "
        "100 publications (2012–2021) with funding from KSCSTE, UGC and DST (FIST, SERC), and was supported under the DBT "
        "Star College scheme from 2021 to 2025.",
        "It maintains separate BSc and MSc laboratories and a project/research laboratory, and has offered dry "
        "rubber content testing to local farmers since 2011. Alumni and retired faculty remain closely connected through "
        "an active alumni forum.",
    ],
    "vision": "",
    "mission": [],
    "milestones": [
        ("1964", "Department begins, teaching intermediate chemistry."),
        ("1966", "Pre-degree laboratory set up."),
        ("1967", "Three-year degree course in Chemistry introduced."),
        ("2001", "MSc Chemistry introduced."),
        ("2011", "Dry rubber content testing offered to local farmers."),
        ("2018", "Recognised as a Research Centre of MG University."),
    ],
    "programmes": [
        ("UG", "BSc (Hons) Chemistry", "Honours programme, 3–4 years (MGU-UGP)"),
        ("PG", "MSc Chemistry", "Postgraduate programme since 2001"),
        ("PhD", "PhD in Chemistry", "Research Centre of MG University"),
    ],
    "faculty": [
        F("Mr. Biju Peter", "Vice-Principal, Associate Professor & Head", "MSc, NET", "2024/02/DSC5542-scaled_150x150_acf_cropped.jpg", head=True),
        F("Ms. Sona John", "Assistant Professor", "MSc, NET", "2017/10/Elegant-Indian-Saree-Portrait.png"),
        F("Dr. Cincy George", "Associate Professor · Research Guide", "MSc, PhD", "2024/02/DSC7019-scaled_150x150_acf_cropped.jpg"),
        F("Dr. Alex Joseph", "Assistant Professor · Research Guide", "MSc, PhD, PDF", "2024/02/DSC6885-scaled_150x150_acf_cropped.jpg"),
        F("Dr. Cintil Jose Chirayil", "Assistant Professor · Research Guide", "MSc, PhD, PDF", "2026/02/Cintil-Jose-1.JPG-scaled_150x150_acf_cropped.jpeg"),
        F("Dr. Jithin Joy", "Assistant Professor · Research Guide", "MSc, PhD, BEd", "2026/02/WhatsApp-Image-2026-02-25-at-3.55.47-PM_150x150_acf_cropped-1.jpeg", "jithin.joy@newmancollege.ac.in"),
        F("Dr. Anu Mary Joseph", "Assistant Professor · Research Guide", "MSc, PhD", "2024/02/DSC5478-2-scaled_150x150_acf_cropped.jpg", "dranumaryjoseph@newmancollege.ac.in"),
        F("Dr. Robina Antony", "Assistant Professor on Contract", "MSc, PhD", "2024/02/DSC5568-scaled_150x150_acf_cropped.jpg"),
    ],
    "research": {
        "centre": "Research Centre of Mahatma Gandhi University",
        "areas": ["Biopolymers", "Electrochemical research for clean energy", "Amphiphilic biopolymers and eco-design", "(Bio)polymeric nanocomposites", "Nanomaterials for biomedical applications"],
        "guides": [
            ("Dr. Alex Joseph", "Assistant Professor, Newman College"),
            ("Dr. Cintil Jose Chirayil", "Assistant Professor, Newman College"),
            ("Dr. Cincy George", "Associate Professor, Newman College"),
            ("Dr. Jithin Joy", "Assistant Professor, Newman College"),
            ("Dr. Anu Mary Joseph", "Assistant Professor, Newman College"),
        ],
        "guides_note": "",
        # Scholars and guides as listed by the department (30 November 2026), merged with the topics and years on the current website.
        # Dr. Bejoy Thomas is no longer a guide, but his scholars still have him as guide, so he is kept as their guide.
        "scholars": [
            _CS("C. S. Keerthana", "Dr. Bejoy Thomas"),
            _CS("Albin James", "Dr. Bejoy Thomas"),
            _CS("Sharon Varghese", "Dr. Bejoy Thomas"),
            _CS("Liz George", "Dr. Cincy George", "Functionalised graphene-based composites for electronic and biomedical applications", "2019"),
            _CS("Sr. Emy Tomy", "Dr. Cincy George", "Metal oxide semiconductor nanocomposites for electronics and biomedical applications", "2019"),
            _CS("Joicy George", "Dr. Cincy George", "Functionally modified graphene oxide and reduced graphene oxide for electrochemical, biological and environmental applications", "2020"),
            # listed as "Meenu Varghese" on the current website; the same scholar as the department's "Meenu Eldhose" (confirmed 30 November 2026)
            _CS("Meenu Eldhose", "Dr. Alex Joseph", "Synthesis and characterisation of novel metal/polymer/graphene oxide ternary nanocomposites for electric applications", "2020"),
            _CS("Roshny Roy", "Dr. Alex Joseph"),
            _CS("Tijo Antony", "Dr. Cintil Jose Chirayil", "Nanocellulose/polylactic acid nanocomposite for packaging applications: the role of interface modification on the barrier properties", "2020", "Thesis submitted; awaiting defence"),
            _CS("Rini Thresia Varghese", "Dr. Cintil Jose Chirayil", "", "", "Thesis submitted; awaiting defence"),
        ],
        # (name, thesis title, year awarded, guide)
        "phds": [
            ("Reeba Mary Cherian", "", "2025", "Dr. Cintil Jose Chirayil"),
            ("Rubiah M. H.", "", "2025", "Dr. Bejoy Thomas"),
        ],
        "projects": [
            ("Selective Augmentation of Research & Development (SARD)", "Dr. Alex Joseph", "KSCSTE", "32,00,000"),
            ("Chemically modified electroactive polymer nanoparticles for electrochemical [sensing] of heavy metals", "Dr. Alex Joseph", "DST", "29,00,000"),
            ("Nano-cellulose phosphate", "Dr. Bejoy Thomas", "UGC", "11,50,800"),
            ("Development of low-temperature cured NR latex nanocomposites", "Ms. Sona John", "UGC", "1,60,000"),
        ],
    },
    "publications": [],
    "pub_note": "About 100 publications between 2012 and 2021 (per the Research Centres page); the itemised list is to be added.",
    "highlights": [
        "Research Centre of MG University, with five approved research guides.",
        "Major projects from KSCSTE (SARD, ₹32 lakh) and DST (₹29 lakh).",
        "DST-FIST materials science laboratory and a KSCSTE-supported cellulose nanocomposites laboratory.",
        "Many top university ranks over several decades.",
        "Workshop on Computational Chemistry (June 2026).",
    ],
    "activities": [
        "Annual V. A. Mathew Memorial Endowment Lecture.",
        "Annual Sr. Jose Mary Memorial Quiz Competition.",
        "Chemistry alumni forum meets every year on 26 December.",
        "Dry rubber content (latex) testing for local farmers since 2011.",
    ],
    "facilities": [
        "DST-FIST materials science lab: IR spectrometer, UV-Vis-DRS spectrometer, electrochemical workstation, fluorescence spectrometer, UV spectrophotometer, low-temperature ultracentrifuge, rotary evaporators, shaker.",
        "KSCSTE-supported lab for cellulose nanocomposites: digital autoclave, homogeniser, inoculum hood, deep freezer.",
        "Physical chemistry lab: colorimetry, potentiometry, conductivity, refractometry and polarimetry.",
        "Separate BSc and MSc teaching labs and a project/research lab; electronic balances (2-, 3- and 4-digit).",
    ],
    "former": [],
    "src": SITE + "/departments-faculty/chemistry/",
}

DEPARTMENTS["english"] = {
    "name": "English",
    "title": "Department of English",
    "badge": "PG & Research Department",
    "est": "1964",
    "icon": "✒",
    "hero": U + "2017/11/Lit-Regatta-Banner_1800x332_acf_cropped.jpg",
    "about": [
        "The Department of English has been part of the college since its founding in 1964. It became an undergraduate "
        "department on 24 July 1967 under Prof. T. S. Thomas, a postgraduate department in 1998, and a Research Centre "
        "of Mahatma Gandhi University on 14 July 2009. It is the only English department of its kind in Kerala's high "
        "ranges.",
        "Around 200 undergraduate and 38 postgraduate students study here. The department publishes the Indian Journal "
        "of Postcolonial Literatures (IJPCL, ISSN 0974-7370), a refereed bi-annual journal running since 2000, and "
        "organises national seminars, workshops and international conferences.",
        "Students are encouraged towards research, creative writing, drama, film and youth festivals. The department "
        "runs the inter-collegiate Litt Regatta quiz, IELTS coaching, a Spoken English Club and the Summer Showers "
        "outreach programme for Malayalam-medium school pupils.",
    ],
    "vision": "Developing competency and taste in English Language and Literature.",
    "mission": ["Grooming young men and women to be academically proficient and socially sensitive individuals."],
    "milestones": [
        ("1964", "Department begins with the college under Rev. Dr. Mathew Palamattom."),
        ("1967", "Becomes an undergraduate department under Prof. T. S. Thomas (24 July)."),
        ("1998", "Upgraded to a postgraduate department."),
        ("2000", "Indian Journal of Postcolonial Literatures (IJPCL) launched."),
        ("2009", "Recognised as a Research Centre of MG University (14 July)."),
    ],
    "programmes": [
        ("UG", "BA (Hons) English", "Honours programme, 3–4 years (MGU-UGP), with a bridge course for first-year students"),
        ("PG", "MA English", "Postgraduate programme since 1998, with NET coaching"),
        ("PhD", "PhD in English", "Research Centre of MG University"),
        ("Add-on", "Communicative English", "Add-on course; certificate courses for UG students; IELTS coaching"),
    ],
    "faculty": [
        F("Dr. Princy Jacob", "Assistant Professor & Head", "MA, BEd, PhD", "2017/10/Princy_150x150_acf_cropped.jpg", head=True),
        F("Dr. Jerome K. Jose", "Associate Professor · Research Guide", "MA, MPhil, PhD", "2024/02/DSC2020-scaled_150x150_acf_cropped-1.jpg"),
        F("Ms. Ajomy Maria Joseph", "Assistant Professor", "MA, MPhil, NET", "2026/09/IMG-20260912-WA0024.jpg_150x150_acf_cropped.jpeg"),
        F("Ms. Sona George", "Assistant Professor", "MA, MPhil, NET", "2024/02/DSC2673-scaled_150x150_acf_cropped-1.jpg"),
        F("Dr. George Sebastian", "Assistant Professor · Research Guide", "MA, BEd, PhD, PGDJC", "2024/10/WhatsApp-Image-2024-10-22-at-11.21.14_a2cb76f1_150x150_acf_cropped.jpg"),
        F("Ms. Bindu Joseph", "Assistant Professor", "MA, BEd", "2024/02/DSC1971-scaled_150x150_acf_cropped-1.jpg"),
        F("Dr. Sr. Leena P. Kuriakose", "Assistant Professor", "MA, BEd, NET, PhD", "2017/10/Sr-Leena_150x150_acf_cropped.jpg"),
        F("Fr. Benson N. Antony", "Assistant Professor · Bursar", "MA, NET", "2023/08/benson.png", "benson@newmancollege.ac.in"),
        F("Dr. Teena Tomson", "Assistant Professor", "MA, MPhil, BEd, PhD", "2024/02/DSC1908-scaled_150x150_acf_cropped-1.jpg", "teenatomson@newmancollege.ac.in"),
        F("Dr. Meera Mathews", "Assistant Professor", "MA, PhD, UGC-NET", "2024/02/DSC1917-scaled_150x150_acf_cropped-1.jpg", "meeramathews@newmancollege.ac.in"),
    ],
    "research": {
        "centre": "Research Centre of Mahatma Gandhi University",
        "areas": ["Cultural Studies", "Gender Studies", "Environmental Humanities"],
        "guides": [
            ("Dr. George Sebastian", "Assistant Professor, Newman College"),
            ("Dr. Anju K. N.", "Professor, T. M. Jacob Memorial Govt. College, Manimalakkunnu"),
            ("Dr. Jerome K. Jose", "Associate Professor, Newman College"),
            ("Dr. Bijimol Thomas", "Professor (Retd.), Newman College"),
        ],
        "guides_note": "",
        # From the department's "List of Research Guides and Scholars" (handwritten, December 2026): the year of
        # registration, and the date each joined the research centre
        "scholars": [
            {"name": "Jerin Jose", "year": "2022", "joined": "2023-03-01", "guide": "Dr. Bijimol Thomas"},
            {"name": "Sneha Maria Mathew", "year": "2022", "joined": "2023-03-01", "guide": "Dr. Bijimol Thomas"},
            {"name": "Fathima Begum", "year": "2022", "joined": "2023-03-01", "guide": "Dr. Bijimol Thomas"},
            {"name": "Kiran Jose", "year": "2022", "joined": "2023-03-01", "guide": "Dr. Bijimol Thomas"},
            {"name": "Anu Joy Chemparathy", "year": "2022", "joined": "2023-03-01", "guide": "Dr. Bijimol Thomas"},
            {"name": "Karishma Suresh", "year": "2023", "joined": "2024-01-16", "guide": "Dr. George Sebastian"},
            {"name": "Hridya Joly", "year": "2023", "joined": "2024-01-16", "guide": "Dr. George Sebastian"},
            {"name": "Eldho Thankachan", "year": "2024", "joined": "2025-04-10", "guide": "Dr. George Sebastian"},
            {"name": "Anupriya P. B.", "year": "2021", "joined": "2022-04-18", "guide": "Dr. Anju K. N."},
            {"name": "Kiran Maria Jose", "year": "2022", "joined": "2023-03-01", "guide": "Dr. Anju K. N."},
            {"name": "Merin Sabu", "year": "2023", "joined": "2024-01-16", "guide": "Dr. Anju K. N."},
            {"name": "Revathy S.", "year": "2023", "joined": "2024-01-16", "guide": "Dr. Anju K. N."},
            {"name": "Sona George", "year": "2025", "joined": "2026-01-09", "guide": "Dr. Anju K. N."},
        ],
        "phds": [
            ("Clint Peter Roy", "Imagined religions: constructing new atheism in select postmodern fiction (registered topic; guide: Dr. George Sebastian)", ""),
            ("Ashraf Shah C. M.", "Rereading multiculturalism: a Foucauldian reading of select Canadian narratives (registered topic; guide: Dr. George Sebastian)", ""),
            ("Rasuna M. Rasheed", "Constructing the female Muslim self: gender and sexuality in select South Asian women's fiction (registered topic; guide: Dr. George Sebastian)", ""),
        ],
        "projects": [
            ("Black Consciousness and the Politics of Empowerment", "Dr. Bijimol Thomas", "UGC", "1,25,000"),
            ("Reconstructive Post Theory and Eco-Concerns", "Dr. Princy Jacob", "UGC", "1,00,000"),
        ],
        "journal": ("Indian Journal of Postcolonial Literatures (IJPCL)", "ISSN 0974-7370 · Bi-annual (June & December) · since 2000", "https://www.newmanijpcl.in/"),
    },
    "publications": [],
    "pub_note": "",
    "highlights": [
        "IJPCL — an international refereed journal published by the department for over two decades.",
        "Faculty serve on university Boards of Studies and syllabus reform committees.",
        "Students win prizes at university youth festivals and short-film competitions.",
        "Language Lab with 30 web-enabled computers.",
    ],
    "activities": [
        "Litt Regatta: inter-collegiate literary quiz in memory of Dr. C. J. Thomas (prizes ₹5,000 / ₹3,000 / ₹2,000).",
        "Summer Showers: free summer spoken-English classes for Malayalam-medium school pupils.",
        "IELTS coaching for students and the public; NET coaching for PG students.",
        "Spoken English Club, Film Club and Drama Club.",
        "Annual department magazine and 'Expressions', the monthly wall magazine.",
        "Mentoring, remedial coaching, tutorials and peer teaching.",
    ],
    "facilities": ["Language Lab"],
    "former": ["Rev. Dr. Mathew Palamattom", "Prof. T. S. Thomas", "Dr. Bijimol Thomas"],
    "src": SITE + "/departments-faculty/english/",
}

DEPARTMENTS["economics"] = {
    "name": "Economics",
    "title": "Department of Economics",
    "badge": "PG & Research Department",
    "est": "1967",
    "icon": "₹",
    "hero": U + "2017/11/cover.jpg",
    "about": [
        "The Department of Economics was founded in 1967 with a BA Economics programme under Prof. T. M. Mani, its first "
        "head. It became a postgraduate department in 2013 and a Research Centre of Mahatma Gandhi University in March "
        "2026.",
        "The department combines learning and research with social service, ethical decision-making and socially "
        "responsible experiential learning. A post-admission test identifies slow and advanced learners: slow learners "
        "receive remedial coaching and peer tutoring, while advanced learners present papers at seminars and conferences.",
        "Its students have an outstanding record of university ranks in MA Economics, its activities run under the "
        "Newman Economic Forum, and its alumni association is among the most active in the college.",
    ],
    "vision": "To contribute to society through learning and research, foster commitment to social service, and help students understand global, national and local economic issues in a collaborative environment of social responsibility and ethical decision-making.",
    "mission": [
        "Inspire teaching and learning and enrich human values.",
        "Pursue excellence in teaching, research and consultancy.",
        "Conduct socio-economic research for regional development and build a socio-economic database.",
        "Develop students' interpersonal communication and leadership skills.",
        "Mentor students and encourage pre-university students to pursue Economics.",
    ],
    "milestones": [
        ("1967", "Department established with BA Economics; first HOD Prof. T. M. Mani."),
        ("1970", "First batch of BA Economics graduates."),
        ("2013", "Elevated to a postgraduate department."),
        ("2018", "First rank and four more ranks in MA Economics."),
        ("2026", "Recognised as a Research Centre of MG University (March)."),
    ],
    "programmes": [
        ("UG", "BA (Hons) Economics", "Honours programme, 3–4 years (MGU-UGP)"),
        ("PG", "MA Economics", "Postgraduate programme since 2013"),
        ("PhD", "PhD in Economics", "Research Centre of MG University"),
    ],
    "faculty": [
        F("Prof. Dr. Jenni K. Alex", "Principal & Professor · Research Guide", "MA (Economics), MA (Sociology), BEd, PhD", "2024/06/jenni-sir_2326x1797_acf_cropped_2326x1797_acf_cropped-e1791221384513.jpg"),
        F("Dr. Xavier Kurian P.", "Assistant Professor & Head", "MA, BEd, NET", "2024/02/DSC5673-scaled_150x150_acf_cropped-1.jpg", head=True),
        F("Ms. Deepa Abraham", "Assistant Professor", "MA, BEd, NET", "2024/02/DSC1790-scaled_150x150_acf_cropped.jpg", "deepaabraham@newmancollege.ac.in"),
        F("Ms. Rosemary Varghese", "Assistant Professor", "MA, BEd, NET", "2024/02/DSC1785-scaled_150x150_acf_cropped.jpg"),
        F("Mr. Ratheesh E. R.", "Assistant Professor", "MA, BEd, NET, SET", "2025/03/DSC5679-scaled_150x150_acf_cropped_150x150_acf_cropped.jpg"),
        F("Ms. Sandhya Mol V. S.", "Assistant Professor on Contract", "MA", ""),
    ],
    "research": {
        "centre": "Research Centre of Mahatma Gandhi University",
        "areas": ["Ecotourism", "Financial economics", "Applied econometrics", "Public policy and governance"],
        "guides": [
            ("Prof. Dr. Jenni K. Alex", "Principal, Newman College"),
            ("Dr. Arunkumar T. A.", "Assistant Professor, Government College, Kattappana"),
        ],
        "guides_note": "",
        "scholars": [],
        "phds": [],
        "projects": [],
    },
    "publications": [
        ("Ratheesh E. R.", "Performance analysis of agriculture and food processing sector in Kerala", "Man, Nature and Sustainability, 205–258", "2023"),
        ("Ratheesh E. R.", "Food processing industries in India: a socio-economic analysis", "Indian Journal of Politics and International Relations, 15, 190", "2022"),
        ("Ratheesh E. R.", "The role of food processing industries in rejuvenating the rural economy", "Conservation, Development and Displacement, 211–217", "2022"),
        ("Ratheesh E. R.", "The export performance of value-added agro products: experience of Kerala", "Juni Khyat, 10, 99–105", "2020"),
    ],
    "highlights": [
        "MA Economics ranks — 2017–18: Akhila G (I), Ashina Nazeer (III), Rajalakshmi C. H. (V), Jimy Joy (VI), Teenumol Tomy (VII).",
        "2019–20: Minziya K. S. — First Rank, MA Economics. 2019: Laya Maria Jaison (X).",
        "2022: Ammu V. Shaji (III), Don P. Thankachan (V), Anjaly P. Ashokan (VIII) in MA; Angel Mary Soy (VI) in BA",
        "UGC-NET / SET qualifiers: Ashly George (NET 2019), Jithin John, Anu Shaji, George Kurian, Bibin Baby, Sunu Sajeev (SET).",
    ],
    "activities": [
        "Newman Economic Forum (NEF) — umbrella for curricular and co-curricular activities.",
        "Talent Scan — annual quiz for higher secondary students.",
        "Newman Youth Excellence Award and Newman Youth Icon Award.",
        "International conference 'Conservation, Displacement and Development' (10–11 August 2022).",
        "International seminar 'Meet an International Researcher and Erudite Scholar' (2 December 2022).",
        "First Friday Food Collection, with Providence Home, Ezhumuttom.",
        "Alumni Day on the first Sunday of December; alumni-funded endowments for students.",
    ],
    "facilities": [],
    "former": ["Prof. T. M. Mani"],
    "src": SITE + "/departments-faculty/economics/",
}

DEPARTMENTS["commerce"] = {
    "name": "Commerce",
    "title": "Post Graduate and Research Department of Commerce",
    "badge": "PG & Research Department",
    "est": "1964",
    "icon": "◈",
    "hero": U + "2017/11/WhatsApp-Image-2018-02-09-at-9.09.08-PM.jpeg",
    "about": [
        "One of the oldest departments of the college, Commerce has run undergraduate programmes since 1980 and "
        "postgraduate work since 1995, and was recognised as a Research Centre in 2025. It offers BCom and MCom in "
        "Finance and Taxation and a PhD in Commerce, taught by seven full-time permanent faculty.",
        "The curriculum pairs academic rigour with practical experience through industry visits, field trips, corporate "
        "talks and seminars by business leaders and academics. Alumni work as chartered accountants, business "
        "professionals and academics, and students have earned university ranks and high-level placements.",
        "The department publishes Trade Wind (ISSN 2320-5393), a peer-reviewed annual journal of commerce, business, "
        "management and legal practice, and hosts ESPRIT, an annual inter-collegiate commerce fest.",
    ],
    "vision": "To become a centre of excellence in commerce education that meets global standards, preparing scholars for industry, public service and entrepreneurship.",
    "mission": ["To support the holistic development of students through globally competitive commerce education and values-based learning, contributing to the social capital of the wider world."],
    "milestones": [
        ("1964", "Department established with the college."),
        ("1980", "BCom course introduced."),
        ("1995", "Elevated to a postgraduate department."),
        ("2004", "Trade Wind journal launched."),
        ("2025", "Recognised as a Research Centre."),
    ],
    "programmes": [
        ("UG", "BCom (Hons) Finance and Taxation with Financial Markets", "Honours programme, 3–4 years (MGU-UGP)"),
        ("PG", "MCom Finance and Taxation", "Postgraduate programme since 1995"),
        ("PhD", "PhD in Commerce", "Research Centre of MG University"),
    ],
    "faculty": [
        F("Capt. Prageesh C. Mathew", "Head, Assistant Professor & NCC Officer · Vice-Principal", "MCom, MEd, MBA, MSc (Psychology), PGDHRM, MSW", "2019/01/facebook_1544278979630.jpg", head=True),
        F("Dr. Divya James", "Assistant Professor", "MCom, MPhil, PhD, NET", "2024/02/DSC5532-scaled_150x150_acf_cropped-1.jpg"),
        F("Dr. Beena Deepthi Louis", "Assistant Professor", "MCom, NET, PhD", ""),
        F("Mr. Aby Thomas", "Assistant Professor", "MCom, BEd, NET", "2024/02/DSC5515-scaled_150x150_acf_cropped.jpg", "abythomas@newmancollege.ac.in"),
        F("Dr. Joel George", "Assistant Professor", "MCom, NET", "2020/12/WhatsApp-Image-2025-10-08-at-12.53.15.jpeg"),
        F("Dr. Boney Bose", "Assistant Professor & Research Director", "MCom, MBA, PhD", "2024/02/DSC5505-scaled_150x150_acf_cropped.jpg"),
        F("Ms. Fiona Benny", "Assistant Professor", "MCom, NET", "2025/06/WhatsApp-Image-2025-06-03-at-18.43.45_66f6c47f_150x150_acf_cropped.jpg"),
    ],
    "research": {
        "centre": "Research Centre of Mahatma Gandhi University",
        "areas": [],
        "guides": [],
        "guides_note": "Names of approved research guides are to be added.",
        "scholars": [],
        "phds": [],
        "projects": [
            ("A Study of Bank Mergers in India", "Dr. Sony Kuriakose", "UGC", "1,40,000"),
            ("Role of the National Rural Employment Guarantee Scheme in Rural Development", "Capt. Prageesh C. Mathew", "UGC", "1,00,000"),
            ("Entry of Corporates into Retailing", "Benny K. P.", "UGC", "90,000"),
        ],
        "journal": ("Trade Wind", "ISSN 2320-5393 · Annual · peer reviewed · since 2004", "https://trade-wind-newman.netlify.app/"),
    },
    "publications": [],
    "pub_note": "",
    "highlights": [
        "University ranks and high-level placements (details to be added).",
        "Department journal Trade Wind, published since 2004.",
        "Head of Department also leads the college NCC unit (Best NCC unit, Kerala & Lakshadweep Directorate, 2018 and 2019).",
    ],
    "activities": [
        "ESPRIT — annual inter-collegiate commerce and management fest.",
        "Industry visits, field trips and corporate talks.",
        "Seminars and lectures by business leaders and academics.",
    ],
    "facilities": [],
    "former": ["Dr. Sony Kuriakose", "Benny K. P."],
    "src": SITE + "/departments-faculty/commerce/",
}

DEPARTMENTS["commerce-self-financing"] = {
    "name": "Commerce (Self-Financing)",
    "title": "Department of Commerce (SF)",
    "badge": "Self-Financing Division",
    "est": "",
    "icon": "◇",
    "hero": "",
    "about": [
        "The Self-Financing Division offers three BCom (Honours) programmes (3–4 years) under the MGU Undergraduate "
        "Programme: Finance and Taxation with Co-operation, Co-operation with Financial Markets, and Logistics Management "
        "with Marketing.",
        "Students of the division share the college's full infrastructure — library, computer centre, sports facilities, "
        "NCC, NSS and the Placement Cell — and take part in the activities of the Department of Commerce.",
    ],
    "vision": "",
    "mission": [],
    "milestones": [],
    "programmes": [
        ("UG", "BCom (Hons) Finance and Taxation with Co-operation", "Self-financing · Honours, 3–4 years"),
        ("UG", "BCom (Hons) Co-operation with Financial Markets", "Self-financing · Honours, 3–4 years"),
        ("UG", "BCom (Hons) Logistics Management with Marketing", "Self-financing · Honours, 3–4 years"),
    ],
    "faculty": [
        F("Ms. Sobha Thomas", "Assistant Professor on Contract · Course Co-ordinator", "MCom", "2024/02/DSC6411-scaled_150x150_acf_cropped.jpg", head=True),
        F("Mr. Sachin Jacob", "Assistant Professor on Contract", "MCom", "2024/02/DSC6470-scaled_150x150_acf_cropped.jpg"),
        F("Ms. Rintu Jose", "Assistant Professor on Contract", "MCom, NET", "2024/02/DSC6418-scaled_150x150_acf_cropped.jpg"),
        F("Ms. Lakshmi Suresh", "Assistant Professor on Contract", "MCom, UGC-NET, SET", "2024/02/DSC6445-scaled_150x150_acf_cropped.jpg", "lakshmisuresh@newmancollege.ac.in"),
        F("Ms. Maria Mathews", "Assistant Professor on Contract", "MCom", "2024/02/DSC6454-scaled_150x150_acf_cropped.jpg"),
        F("Ms. Sona Liz Mathews", "Assistant Professor on Contract", "MCom", "2024/02/DSC6405-scaled_150x150_acf_cropped.jpg", "sonalizmathew@newmancollege.ac.in"),
        F("Ms. Renjitha K. R.", "Assistant Professor on Contract", "MCom", "2024/02/DSC6436-scaled_150x150_acf_cropped.jpg"),
    ],
    "research": None,
    "publications": [],
    "pub_note": "",
    "highlights": [],
    "activities": [],
    "facilities": [],
    "former": [],
    "src": SITE + "/wp_department/commerce-self-financing/",
}

DEPARTMENTS["communicative-english"] = {
    "name": "Communicative English (Self-Financing)",
    "title": "Department of Communicative English (Self-Financing)",
    "badge": "Self-Financing",
    "est": "2015",
    "icon": "❝",
    "hero": "",
    "about": [
        "The department launched the self-financing BA English Literature and Communication Studies in 2015 under a "
        "university order approved by MG University. The first batch of 18 students joined in August 2015 against a "
        "sanctioned intake of 24.",
        "The Double Main (Model III) course blends literary study with linguistic and communication training, with a "
        "strong focus on media. Teaching combines lectures with field visits, tours, seminars, audio-video lessons, a "
        "media lab and film work in the college theatre, supported by industry guest speakers. Students of all four "
        "graduating batches have secured university ranks.",
    ],
    "vision": "To equip students with the skills needed to take on responsibilities in their personal, social and national lives.",
    "mission": ["To use the department's facilities to build a love of literature and sharpen communication skills, preparing students for competitive job markets."],
    "milestones": [
        ("2015", "BA English Literature and Communication Studies launched; first batch of 18 students (August)."),
        ("2019", "First Rank — Bismi Nizar."),
        ("2020", "Best NSS Volunteer, MG University (2019–20) — Arun Tomy."),
    ],
    "programmes": [
        ("UG", "BA English Literature and Communication Studies", "Model III Double Main · self-financing (as listed on the department page)"),
    ],
    "faculty": [
        F("Ms. Romy Thomas", "Assistant Professor on Contract & Head", "MA English, BEd", "2024/02/DSC6669-scaled_150x150_acf_cropped.jpg", head=True),
        F("Ms. Liss Dominic", "Assistant Professor on Contract", "MA", "2024/02/DSC6701-scaled_150x150_acf_cropped.jpg", "lissdominic@newmancollege.ac.in"),
    ],
    "research": None,
    "publications": [],
    "pub_note": "",
    "highlights": [
        "University ranks in all four graduating batches.",
        "First Rank 2019: Bismi Nizar.",
        "Best NSS Volunteer, MG University (2019–20): Arun Tomy.",
    ],
    "activities": [
        "World Cinema screenings and teacher-guided film-making.",
        "Field visits, educational tours, seminars and industry expert sessions.",
        "NCC, NSS, career guidance, job training and personality development programmes.",
    ],
    "facilities": ["Media lab", "College theatre (world cinema and film-making)"],
    "former": ["Prof. P. A. John (Honorary Professor)", "Prof. Baby George (Honorary Professor)", "Sri. Shibin Paul S.", "Ms. Monica Devasia"],
    "src": SITE + "/departments-faculty/communicative-english/",
}

DEPARTMENTS["history"] = {
    "name": "History",
    "title": "Department of History",
    "badge": "UG Department",
    "est": "1967",
    "icon": "⌛",
    "hero": "",
    "about": [
        "The undergraduate programme in History has run since 1967, three years after the college was founded under the "
        "Corporate Educational Agency of the Diocese of Kothamangalam. The department trains future teachers and scholars "
        "of history, building a strong grounding in historical study together with an appreciation of India's diversity "
        "and an integrated view of knowledge.",
        "It works with other academic communities to examine contemporary cultural change. The department has a "
        "sanctioned strength of 180 students; the college library holds more than 1,600 history books and eight journals. "
        "Faculty also serve as approved research guides in History, and the Head of the Department is Executive Editor of "
        "the college journal New Man & Society.",
    ],
    "vision": "To address foundational questions in the humanities and social sciences through the study of history.",
    "mission": ["To train future teachers and scholars of history, build awareness of India's diversity, balance specialised historical knowledge with the unity of knowledge, and respond thoughtfully to contemporary cultural shifts."],
    "milestones": [
        ("1967", "Undergraduate degree programme in History begins."),
    ],
    "programmes": [
        ("UG", "BA (Hons) History", "Honours programme, 3–4 years (MGU-UGP)"),
    ],
    "faculty": [
        F("Dr. Krishnakumar M. V.", "Associate Professor & Head · Research Guide", "MA, MPhil, PhD", "2025/05/KK-for-web_150x150_acf_cropped.jpg", head=True),
        F("Mr. Joby Thomas", "Assistant Professor", "MA, BEd, NET, SET", "2018/08/Joby-Thomas-History-1_150x150_acf_cropped.jpg"),
    ],
    "research": {
        "centre": "",
        "areas": [],
        "guides": [("Dr. M. V. Krishnakumar", "Associate Professor, Newman College — guide at the Research Centre, Union Christian College, Aluva (4 registered candidates)")],
        "guides_note": "",
        "scholars": [],
        "phds": [],
        "projects": [
            ("Imperial Forestry: Ambiguities and Contradictions", "Dr. M. V. Krishnakumar", "UGC (Major)", "9,44,600"),
            ("A Historic Perspective on Tourism Development", "Benny K. A.", "UGC", "73,000"),
        ],
    },
    "publications": [],
    "pub_note": "",
    "highlights": [
        "UGC major research project on imperial forestry (₹9.45 lakh).",
        "Head of Department is Executive Editor of New Man & Society (ISSN 2231-6698).",
        "History e-contents for students on the college website.",
    ],
    "activities": [],
    "facilities": ["Over 1,600 history books and 8 journals in the college library."],
    "former": ["Benny K. A."],
    "src": SITE + "/departments-faculty/history/",
}

DEPARTMENTS["political-science"] = {
    "name": "Political Science",
    "title": "Department of Political Science",
    "badge": "Department",
    "est": "",
    "icon": "⚖",
    "hero": "",
    "about": [],
    "vision": "",
    "mission": [],
    "milestones": [],
    "programmes": [],
    "faculty": [
        F("Mr. Tony George", "Assistant Professor", "MA, MPhil, NET", "2025/03/WhatsApp-Image-2025-10-08-at-21.05.38.jpeg"),
    ],
    "research": None,
    "publications": [],
    "pub_note": "",
    "highlights": [],
    "activities": [],
    "facilities": [],
    "former": [],
    "src": SITE + "/departments-faculty/political-science/",
}

DEPARTMENTS["malayalam"] = {
    "name": "Malayalam",
    "title": "Department of Malayalam",
    "badge": "UG Department",
    "est": "1964",
    "icon": "മ",
    "hero": "",
    "about": [
        "The Department of Malayalam began in 1964 with Prof. A. T. John as its sole member and has taught Malayalam as "
        "a second language ever since. Its BA Malayalam programme, approved by Mahatma Gandhi University, admitted its "
        "first batch in 2014 with a sanctioned intake of 28.",
        "The department aims at strong language skills in standard Malayalam, awareness of Kerala's linguistic and "
        "cultural diversity, appreciation of Malayalam literature, research orientation and the all-round development "
        "of students.",
    ],
    "vision": "To improve students' communication in standard Malayalam, build understanding of linguistic and cultural diversity, encourage positive attitudes towards Malayalam literature, and develop well-rounded graduates.",
    "mission": [
        "Stay connected to Kerala's long-standing traditions.",
        "Improve teaching and learning methods for current needs.",
        "Promote research in language and culture, and document Kerala's linguistic and cultural diversity.",
        "Sustain traditional values and nurture student talent in Malayalam literature.",
    ],
    "milestones": [
        ("1964", "Department begins with Prof. A. T. John; Malayalam offered as second language."),
        ("1970", "Prof. P. J. Joseph becomes head."),
        ("1992", "Sr. Elsamma Joseph becomes head."),
        ("2014", "First batch of BA Malayalam admitted (intake 28)."),
        ("2022", "Dr. Sr. Bincy C. J. appointed Head (1 April); Dr. Sr. Biji M. P. and Dr. Annie Thomas join."),
    ],
    "programmes": [
        ("UG", "BA (Hons) Malayalam", "Honours programme, 3–4 years (MGU-UGP); first BA batch 2014"),
        ("Language", "Malayalam (second language)", "For all UG programmes"),
    ],
    "faculty": [
        F("Dr. Sr. Bincy C. J.", "Assistant Professor & Head", "MA, PhD", "2023/09/WhatsApp_Image_2025-10-09_at_12.20.55-removebg-preview.png", "dr.sr.bincy@newmancollege.ac.in", True),
        F("Prof. Dr. Sr. Biji M. P.", "Professor", "MA, PhD", "2023/09/Picture1-removebg-preview-1.png", "dr.sr.bijimp@newmancollege.ac.in"),
        F("Dr. Annie Thomas", "Associate Professor", "MA, PhD", "2024/02/DSC2026-scaled_150x150_acf_cropped.jpg", "dr.anniethomas@newmancollege.ac.in"),
        F("Dr. Afina Mary Saju", "Assistant Professor", "MA, BEd, PhD", "2024/02/DSC1929-scaled_150x150_acf_cropped.jpg"),
        F("Ms. Sibi Mohanan", "Assistant Professor on Contract", "MA, BEd", "2024/02/DSC1947-scaled_150x150_acf_cropped.jpg"),
    ],
    "research": None,
    "publications": [],
    "pub_note": "",
    "highlights": [],
    "activities": [],
    "facilities": [],
    "former": ["Prof. A. T. John", "Sr. Elsamma Joseph", "Prof. P. J. Joseph", "Prof. K. I. Antony", "Prof. M. T. Joseph", "K. M. Mathew",
               "P. M. Ulahannan", "Fr. Dr. Raju Jacob", "T. J. Joseph", "Fr. Jestin K. Kuriakose", "Fr. Dr. Vincent Joseph", "Dr. Sobhitha Joy"],
    "src": SITE + "/departments-faculty/malayalam/",
}

DEPARTMENTS["hindi"] = {
    "name": "Hindi",
    "title": "Department of Hindi",
    "badge": "Language Department",
    "est": "1964",
    "icon": "अ",
    "hero": "",
    "about": [
        "The Department of Hindi was founded in 1964 with Prof. N. V. Thomas (Head) and Prof. K. A. Sivaraman. It offers "
        "Hindi as an additional language for undergraduate students. Dr. Neerada Maria Kurian has headed the department "
        "since March 2018.",
    ],
    "vision": "",
    "mission": [],
    "milestones": [
        ("1964", "Department founded with Prof. N. V. Thomas (Head) and Prof. K. A. Sivaraman."),
        ("1989", "Prof. E. J. Margaret becomes Head."),
        ("2000", "Dr. Elsy Augustine becomes Head."),
        ("2018", "Dr. Neerada Maria Kurian becomes Head (March)."),
    ],
    "programmes": [],        # Hindi as an additional language: under Courses offered (data_pages.COURSES_OFFERED)
    "faculty": [
        F("Dr. Neerada Maria Kurian", "Assistant Professor & Head", "MA, BEd, PhD", "2024/02/DSC1893-scaled_150x150_acf_cropped.jpg", head=True),
        F("Ms. Thara Benny", "Assistant Professor on Contract", "MA", ""),
    ],
    "research": None,
    "publications": [],
    "pub_note": "",
    "highlights": [],
    "activities": [],
    "facilities": [],
    "former": ["Prof. N. V. Thomas", "Prof. K. A. Sivaraman", "Prof. E. J. Margaret", "Prof. T. M. Jose", "Dr. Elsy Augustine",
               "Dr. N. Sasidharan Nair", "Smt. Lally Thomas", "Smt. Shini Mathew", "Smt. Sheela Isac"],
    "src": SITE + "/departments-faculty/hindi/",
}

DEPARTMENTS["botany"] = {
    "name": "Botany",
    "title": "Department of Botany",
    "badge": "UG Department",
    "est": "1964",
    "icon": "❦",
    "hero": U + "2018/01/Profile-pic-1-_1301x263_acf_cropped.jpg",
    "about": [
        "The department traces its roots to the founding of the college in 1964, when it taught Botany to pre-degree "
        "science students. It became a full department in 1999 with a BSc Botany programme (Model II) under Mahatma "
        "Gandhi University, pairing core Botany with Plant Biotechnology as a vocational subject, and was later renamed "
        "the Department of Botany & Biotechnology. Botany and Biotechnology are now separate departments.",
        "Students learn through field trips, nature camps, one-month on-job training and research projects, and are "
        "selected for UGC STRIDE trans-disciplinary research. The department has DST-FIST supported laboratories, a "
        "botanical garden and a museum of preserved specimens, and was supported under the DBT Star College scheme "
        "from 2021 to 2025.",
    ],
    "vision": "To produce graduates with strong theoretical knowledge and practical skills in plant science and technology, while promoting scientific research and community service.",
    "mission": ["To combine comprehensive academic study with practical training and exposure to nature, preparing students for productive research with a strong commitment to nature and community."],
    "milestones": [
        ("1964", "Botany taught to pre-degree science students."),
        ("1967", "Botany subsidiary course for Zoology degree students."),
        ("1999", "Full department with BSc Botany (Model II) and Plant Biotechnology vocational."),
        ("2015", "UGC add-on course in Plant Tissue Culture (to 2021)."),
        ("2021", "Supported under the DBT Star College scheme."),
        ("2026", "Patent by Dr. Sr. Mariat George published (February)."),
    ],
    "programmes": [
        ("UG", "BSc (Hons) Botany", "Honours programme, 3–4 years (MGU-UGP)"),
        ("Add-on", "Plant Tissue Culture", "UGC-sponsored add-on course, 2015–2021"),
        ("Certificate", "Fundamentals of Microbial Techniques (2019–20) · Floriculture Management (2020–21) · Ecologically Friendly Tourism and Ecosystem Conservation (2021–22)", "Skill-oriented certificate courses"),
    ],
    "faculty": [
        F("Dr. Jaiby Cyriac", "Assistant Professor & Head", "MSc, BEd, PhD", "2026/08/DSC7055-scaled_150x150_acf_cropped.jpg", "jaiby.cyriac@newmancollege.ac.in", True),
        F("Dr. Sr. Mariat George", "Assistant Professor", "MSc, PhD", "2026/08/WhatsApp-Image-2026-02-24-at-15.52.54_150x150_acf_cropped.jpeg", "mariatgeorge@newmancollege.ac.in"),
        F("Ms. Devika Vijayan", "Assistant Professor on Contract", "MSc, NET", "2026/08/WhatsApp-Image-2026-08-02-at-22.37.47_150x150_acf_cropped.jpeg"),
    ],
    "research": {
        "centre": "",
        "areas": [],
        "guides": [],
        "guides_note": "",
        "scholars": [],
        "phds": [],
        "projects": [],
    },
    "publications": [],
    "pub_note": "",
    "highlights": [
        "DBT Star College scheme support, 2021–2025.",
        "Students selected for UGC STRIDE trans-disciplinary research.",
        "DST-FIST supported laboratories; RUSA infrastructure augmentation.",
    ],
    "activities": [
        "Field trips, nature camps and one-month on-job training.",
        "Student research projects and extension activities.",
    ],
    "facilities": ["DST-FIST supported Botany laboratory", "Botanical garden", "Museum of preserved botanical specimens"],
    "former": ["Prof. Rev. Sr. Lisieux", "Prof. Rev. Sr. Bertha", "Prof. Cicily Sebastian", "Prof. K. J. John", "Prof. Mary V. D.",
               "Prof. Louis Ninan", "Prof. Biniamma Abraham", "Prof. Philomina T. V.", "Dr. Leena John", "Dr. Stephen Joseph"],
    "src": SITE + "/departments-faculty/botany-biotechnology/",
}

# Biotechnology and Statistics were taught within the departments of Botany and of Mathematics; on the website they are
# separate departments, as Political Science and Hindi are (decided by the college, 12 December 2026). They offer no
# programme of their own: their pages list the minor courses they offer (to be added by the college).
DEPARTMENTS["biotechnology"] = {
    "name": "Biotechnology",
    "title": "Department of Biotechnology",
    "badge": "Department",
    "est": "1999",
    "icon": "✲",
    "hero": "",
    "about": [
        "The Department of Biotechnology teaches Biotechnology to students of other programmes, and its teachers guide PhD "
        "research in Biotechnology. Biotechnology has been taught at Newman College since 1999.",
    ],
    "vision": "",
    "mission": [],
    "milestones": [
        ("1999", "Plant Biotechnology taught as the vocational subject of BSc Botany (Model II)."),
        ("2018", "Dr. Anju T. R. joins the department."),
        ("2021", "Supported, with Botany, under the DBT Star College scheme (2021–2025)."),
    ],
    "programmes": [],
    "faculty": [
        F("Dr. Anju T. R.", "Assistant Professor & Head", "MSc, PhD", "2018/07/Dr-Anju-T-R-photo_150x150_acf_cropped.jpg", "", True),
        F("Dr. Bijosh M. G.", "Assistant Professor on Contract", "MSc, NET, PhD", "2026/08/WhatsApp-Image-2026-08-02-at-22.38.08_150x150_acf_cropped.jpeg"),
    ],
    "research": None,
    "publications": [],
    "pub_note": "",
    "highlights": [
        "Dr. Anju T. R. was the Programme Coordinator of the DBT Star College scheme (2021–2025).",
        "Dr. Anju T. R. led the IQAC during the 2024 NAAC A++ accreditation.",
    ],
    "activities": [],
    "facilities": ["DST-FIST supported Biotechnology laboratory"],
    "former": [],
    "src": SITE + "/departments-faculty/botany-biotechnology/",
}

DEPARTMENTS["statistics"] = {
    "name": "Statistics",
    "title": "Department of Statistics",
    "badge": "Department",
    "est": "",
    "icon": "σ",
    "hero": "",
    "about": [
        "The Department of Statistics teaches Statistics to students of other programmes. Statistics was long taught within "
        "the Department of Mathematics.",
    ],
    "vision": "",
    "mission": [],
    "milestones": [],
    "programmes": [],
    "faculty": [
        F("Dr. Anju J. B.", "Assistant Professor & Head", "MSc, PhD", "2026/10/Anju-j-b-photo-2026-july.jpg_150x150_acf_cropped.jpeg", "anjujb@newmancollege.ac.in", True),
        F("Ms. Alby Joseph", "Assistant Professor on Contract", "MSc, BEd", "2024/11/WhatsApp-Image-2025-10-07-at-15.27.31.jpeg", "albyjoseph@newmancollege.ac.in"),
    ],
    "research": None,
    "publications": [
        ("Prof. Dr. Jane A. Luke, K. K. Jose", "Comparison between two process capability indices using generalized confidence intervals", "International Journal of Advanced Manufacturing Technology, 69, 2793–2798", "2013"),
        ("Prof. Dr. Jane A. Luke, K. K. Jose", "Comparing two process capability indices under balanced one-way random effect model", "Quality and Reliability Engineering International, 29, 165–172", "2013"),
        ("Prof. Dr. Jane A. Luke, Dais George", "Sampling distributions of the estimators of Pareto distribution", "Vimala International Research Journal (Pure & Applied Sciences), Vol. I", "2013"),
        ("Prof. Dr. Jane A. Luke, Dais George", "Fuzzy process capability indices", "Proc. National Seminar on Process Capability Studies, 15–26", "2013"),
        ("Prof. Dr. Jane A. Luke, Dais George", "Lower confidence limits for process capability indices", "Catholicate Journal of Studies and Research, 4(1&2), 25–32", "2015"),
        ("Prof. Dr. Jane A. Luke, K. K. Jose", "On confidence intervals for process capability indices in one-way random model", "Communications in Statistics: Simulation and Computation, 41(10), 1805–1815", "2012"),
        ("Prof. Dr. Jane A. Luke, K. K. Jose", "Confidence intervals for process capability indices for the unbalanced one-way random effect ANOVA model", "Quality and Reliability Engineering International, 28, 371–375", "2012"),
        ("Prof. Dr. Jane A. Luke", "Confidence intervals for process capability index Cpk", "Proc. UGC National Seminar on Discrete Mathematics & Computational Statistics, 41–53", "2011"),
        ("Prof. Dr. Jane A. Luke", "Generalized confidence intervals for variance components in two-way random effect model with balanced data", "Proc. UGC–KSCSTE Seminar on New Trends in Applied Statistical Methodology, 59–72", "2010"),
    ],
    "pub_note": "",
    "highlights": [],
    "activities": [
        "Career orientation seminar in Statistics (June 2026).",
    ],
    "facilities": [],
    "former": ["Sr. Vincent Mary", "Dr. K. J. John", "Prof. Dr. Jane A. Luke"],
    "src": SITE + "/departments-faculty/mathematics/",
}

DEPARTMENTS["zoology"] = {
    "name": "Zoology",
    "title": "Department of Zoology",
    "badge": "UG Department",
    "est": "1967",
    "icon": "❀",
    "hero": "",
    "about": [
        "The Department of Zoology began in 1967 with 38 students under Prof. N. V. John, and its first BSc Zoology "
        "batch completed the programme in 1970. Over the decades it has grown through successive appointments and has "
        "been led by heads promoted from within and from sister institutions.",
        "Today the department has 110 students, supported by faculty members and a laboratory assistant. Faculty also "
        "serve as approved research guides in Zoology.",
    ],
    "vision": "",
    "mission": [],
    "milestones": [
        ("1967", "Department starts with 38 students under Prof. N. V. John."),
        ("1970", "First BSc Zoology batch graduates."),
        ("2016", "Dr. Kochurani K. C. appointed Head."),
        ("2017", "Ms. Jisha Jacob appointed Head."),
    ],
    "programmes": [
        ("UG", "BSc (Hons) Zoology", "Honours programme, 3–4 years (MGU-UGP)"),
    ],
    "faculty": [
        F("Ms. Jisha Jacob", "Assistant Professor & Head", "MSc, BEd, NET", "2024/02/DSC5435-scaled_150x150_acf_cropped.jpg", head=True),
        F("Dr. Bany Joy", "Assistant Professor · MGU-UGP Nodal Officer", "MSc, PhD", "2025/01/20241017_144856-scaled_150x150_acf_cropped.jpg", "banyjoy@newmancollege.ac.in"),
        F("Dr. Souji S.", "Assistant Professor on Contract", "MSc, PhD", "2024/02/DSC5432-scaled_150x150_acf_cropped.jpg", "soujis@newmancollege.ac.in"),
    ],
    "research": {
        "centre": "",
        "areas": [],
        "guides": [],
        "guides_note": "Faculty serve as approved research guides in Zoology (Research Highlights page); names to be listed.",
        "scholars": [],
        "phds": [],
        "projects": [],
    },
    "publications": [],
    "pub_note": "",
    "highlights": [],
    "activities": [],
    "facilities": [],
    "former": ["Prof. N. V. John", "Prof. V. M. Ouseph", "Prof. K. C. Joseph", "Sri. Thampi Varghese", "Prof. Annamma Mathew",
               "Mathew M. Maliekal", "Kochutresia Joseph", "Laly Paul", "Dr. Kochurani K. C."],
    "src": SITE + "/departments-faculty/zoology/",
}

DEPARTMENTS["psychology"] = {
    "name": "Psychology",
    "title": "Department of Psychology",
    "badge": "UG Department · Aided",
    "est": "2021",
    "icon": "Ψ",
    "hero": "",
    "about": [
        "The Department of Psychology was set up in 2021 and is one of the college's newest departments — the only "
        "aided Psychology department in the high ranges of Kerala. It opened with a BSc Psychology programme that "
        "combines theoretical study with practical exposure.",
        "Learning happens through seminars, laboratory work, field studies, workshops, film discussions and interaction "
        "with experts. The department runs monthly awareness programmes, webinars, invited talks and experience-sharing "
        "sessions, and supports each student according to a post-admission test.",
    ],
    "vision": "To help students discover themselves and grow into socially responsible professionals who contribute to community wellbeing.",
    "mission": [
        "Pursue academic excellence and hands-on experience across areas of psychology.",
        "Raise mental health awareness and help students find their path in mental health work.",
        "Share knowledge with the community and support the mental wellbeing of all students.",
    ],
    "milestones": [
        ("2021", "Department established with BSc Psychology (aided)."),
    ],
    "programmes": [
        ("UG", "BSc (Hons) Psychology", "Honours programme, 3–4 years (MGU-UGP) · Aided"),
    ],
    "faculty": [
        F("Dr. Fr. Georgekutty Kochuchakkalackal", "Assistant Professor on Contract & Head", "MSc, PhD", "2025/03/305920233_511831287611503_8833865149062703750_n-removebg-preview.png", head=True),
        F("Dr. Sr. Cinjumol Thomas", "Assistant Professor on Contract", "MSc, PhD", "2024/02/DSC5453-scaled_150x150_acf_cropped.jpg", "srtherese@newmancollege.ac.in"),
        F("Mr. Thomas Chacko", "Assistant Professor on Contract", "MSc, NET", "2026/10/WhatsApp-Image-2026-09-29-at-3.09.30-PM_150x150_acf_cropped.jpeg", "thomaschacko@newmancollege.ac.in"),
    ],
    "research": None,
    "publications": [],
    "pub_note": "",
    "highlights": ["The only aided Psychology department in the high ranges of Kerala."],
    "activities": [
        "Monthly awareness programmes, poster making, discussions, invited talks and webinars.",
        "Internships (experiential learning) and extension activities.",
        "Induction programme and bridge course; post-admission test with specialised training.",
        "Guidance for master's programmes in each specialisation of psychology.",
        "Weekly value-based discussions; peer tutoring, research projects and remedial coaching.",
    ],
    "facilities": ["Psychology laboratory with inventories and psychological scales", "Collection of psychology books and journals"],
    "former": [],
    "src": SITE + "/science/psychology-6/",
}

DEPARTMENTS["physical-education"] = {
    "name": "Physical Education",
    "title": "Department of Physical Education",
    "badge": "Centre for Sports",
    "est": "1964",
    "icon": "⚑",
    "hero": "",
    "about": [
        "Physical Education has been part of Newman College since its founding on 10 July 1964. The department serves "
        "the whole college through a wide range of indoor and outdoor disciplines, and its teams have won many district, "
        "state and MG University titles. Students have reached national-level competition, particularly in volleyball.",
        "Facilities include a 4-acre ground for outdoor games and athletics, a fitness centre and courts for "
        "volleyball, basketball, football, badminton, cricket, handball and table tennis, with a multipurpose indoor "
        "stadium under construction. The department also offers courses in first aid, safety and life skills.",
    ],
    "vision": "",
    "mission": [],
    "milestones": [
        ("1964", "Department begins with the college (10 July)."),
        ("1967", "Degree course introduced."),
        ("1996", "Smt. K. A. Mary becomes Head."),
        ("2013", "Dr. Thomson Joseph joins."),
    ],
    "programmes": [
        ("Add-on", "First Aid and Safety Education", "UGC-supported add-on course"),
        ("Open course", "Physical, Health and Life Skills Education", "Open course for 5th-semester undergraduates"),
    ],
    "faculty": [
        F("Mr. Abin Wilson", "Assistant Professor", "MPEd", "2021/06/WhatsApp-Image-2026-02-23-at-4.57.28-PM.jpeg", "abinwilson@newmancollege.ac.in"),
        F("Dr. Alphonsia N. A.", "Assistant Professor", "MPEd, NET", ""),
    ],
    "research": None,
    "publications": [],
    "pub_note": "",
    "highlights": [
        "2023–24 national level: 1 gold, 2 silver, 1 bronze. State level: 3 gold, 10 silver, 1 bronze. District level: 25 gold, 16 silver, 19 bronze.",
        "All India Inter-University: 5 bronze medals in tug of war (2023–24).",
        "MG University champions in men's weightlifting, powerlifting, roller hockey and tug of war.",
        "Notable players: S. Gopinath IPS, Jose Varghese, Joji, K. Rajeevan Nair, Binu Jose.",
    ],
    "activities": [
        "Newman Cup — inter-school All Kerala football tournament.",
        "Inter-collegiate competitions, state coaching camps and district championships (2023–24).",
        "MG University inter-collegiate weightlifting and roller sports championships.",
        "Men's and women's cycle polo state camps.",
    ],
    "facilities": ["4-acre ground for outdoor games and athletics", "Fitness centre: powerlifting, weightlifting, wrestling",
                   "Courts: volleyball, basketball, football, badminton, cricket, handball, table tennis", "Multipurpose indoor stadium (under construction)"],
    "former": ["Sri. Jacob Jose", "Smt. K. A. Mary", "Sri. Benny Mathew", "Sri. Sinu K. Thomas"],
    "src": SITE + "/departments-faculty/physical-education/",
    "report": U + "2025/03/SPORTS-ANNUAL-REPORT-2021.pdf",
}

ORDER = ["english", "malayalam", "hindi", "economics", "history", "political-science",
         "mathematics", "physics", "chemistry", "statistics", "botany", "zoology", "psychology", "biotechnology",
         "commerce", "commerce-self-financing", "physical-education"]

# --------------------------------------------------------------------------
# Campus, services and community
# --------------------------------------------------------------------------



NCC = {
    "est": "1965",
    "strength": "108 cadets",
    "officer": "Capt. Prageesh C. Mathew (Department of Commerce), since 2011",
    "achievements": [
        "Best NCC unit, Kerala & Lakshadweep Directorate (2018, 2019).",
        "Best NCC institution award, 2019–20.",
        "Best Institution Award of the Kerala & Lakshadweep Directorate for the third time, 2024–25 (249 points).",
        "Guard of Honour for DG NCC Lt. Gen. Vinod Vashisht (2017–18).",
        "Cadets at Republic Day, Thal Sainik, Mavlankar and National Integration camps.",
    ],
    "activities": [
        "Share a Bread (2021–22): daily food parcels for Divyarakshalayam.",
        "Housing project (2020–21) and COVID-19 response.",
        "Yuva Haritha Bhumi (2018–19) and adoption of Ward 5, Kumaramangalam Panchayat (declared plastic-free).",
        "Flood relief in Kuttanad (2018) and relief for Cyclone Gaja victims.",
    ],
}

JOURNALS = [
    ("New Man & Society", "Interdisciplinary · bi-annual · ISSN 2231-6698", "Published by the college. Chief Editor: Prof. Dr. Jenni K. Alex; Executive Editor: Dr. M. V. Krishnakumar.", "https://newmansociety.netlify.app/"),
    ("Indian Journal of Postcolonial Literatures (IJPCL)", "Refereed · bi-annual · ISSN 0974-7370", "Published by the PG & Research Department of English since 2000.", "https://www.newmanijpcl.in/"),
    ("Trade Wind", "Peer reviewed · annual · ISSN 2320-5393", "Published by the Research & PG Department of Commerce since 2004.", "https://trade-wind-newman.netlify.app/"),
]

TESTIMONIALS = [
    ("Adv. Sunny Joseph", "Hon. Minister of Electricity, Keralam"),
    ("Adv. Joice George", "Former M.P., Idukki"),
    ("Ameya Mathew", "Film actress"),
    ("Late Adv. P. T. Thomas", "Former MLA and M.P."),
    ("Shri. Jeevan Babu IAS", "Director, Sports Department, MoYAS, New Delhi"),
]

RECRUITERS = ["TCS", "Infosys", "Wipro", "Accenture", "Capgemini", "Cognizant", "Federal Bank", "ICICI Bank", "South Indian Bank", "MRF", "Syngene",
              "Avant Tax", "Intelligen Immigration and Language Academy", "ZEST", "Goan Institute", "International Veterinary Hospital"]

FUNDING = ["DST-FIST", "DBT Star College", "MHRD-RUSA", "KSCSTE-SARD", "UGC", "UGC STRIDE", "UGC Paramarsh", "SERB"]

# Funded research projects and grants, latest first (college, 15 December 2026): from the IQAC list 3.1.1 (grants for
# research projects, 2016–2022), the Kerala Women's Commission order 937/2025/KWC (Dr. Jenni K. Alex), and the earlier
# Projects page (UGC projects whose year was not given there, listed after the dated ones).
# (year, project, investigator, department, agency, amount in rupees, duration)
PROJECTS_ALL = [
    ("2025", "Mental Health Issues of Female Bank Employees (Nationalized Banks)", "Prof. Dr. Jenni K. Alex", "Economics",
     "Kerala Women's Commission, Government of Kerala", "2,00,000", "—"),
    ("2022", "Understanding the Role Entrainment on Warm Clouds over South Asia using Lagrangian Cloud Model", "Dr. Subin Jose", "Physics",
     "Science and Engineering Research Board (SERB), Department of Science and Technology, Government of India", "25,99,872", "2 years"),
    ("2022", "Bimetallic Transition Metal Catalysts Modified Nickel Nanostructures for Electrochemical Green Hydrogen Synthesis", "Dr. Alex Joseph", "Chemistry",
     "Science and Engineering Research Board (SERB), Department of Science and Technology, Government of India", "15,03,120", "6 months"),
    ("2022", "Popularisation of Plant Taxonomy: A Workshop Based Itinerary to Document Flora of the Campus", "Dr. Anju T. R.", "Biotechnology",
     "Directorate of Environment and Climate Change, Government of Kerala", "75,000", "1 year"),
    ("2021", "DBT Star College Scheme", "Dr. Anju T. R.", "Biotechnology", "Department of Biotechnology, Government of India", "63,00,000", "3 years"),
    ("2021", "Digital Library Resources for Teaching, Learning and Research", "Dr. Anju T. R.", "Biotechnology",
     "National Academy of Sciences, India, Kerala Chapter", "10,000", "1 year"),
    ("2020", "Scheme for Trans-Disciplinary Research for India's Developing Economy (STRIDE)", "The Principal", "Newman College",
     "University Grants Commission", "95,00,000", "4 years"),
    ("2020", "Virya: Effective Utilisation of Solar Energy to Build Self Reliant Villages", "Dr. Alex Joseph", "Chemistry",
     "Energy Management Centre, Department of Power, Government of Kerala", "33,287", "1 year"),
    ("2020", "Investigation on Thermoelectric Effect of Thin Film Junctions", "Dr. Indu Sebastian", "Physics", "Kerala State Council for Science and Technology", "10,000", "1 year"),
    ("2019", "Development of a Nontoxic Holographic Recording Material", "Dr. Beena Mary John", "Physics", "Kerala State Council for Science and Technology", "10,000", "1 year"),
    ("2019", "Fluorescence Studies on Dye Sensitised PVA Films", "Dr. Beena Mary John", "Physics", "Kerala State Council for Science and Technology", "10,000", "1 year"),
    ("2019", "Antibacterial Property of Pepper and Green Chilly: A Comparative Study", "Dr. Anju T. R.", "Biotechnology", "Kerala State Council for Science and Technology", "10,000", "1 year"),
    ("2019", "Health Benefits of Carrot and Beetroot in the Perspective of its Antimicrobial Properties", "Parvathy S.", "Botany", "Kerala State Council for Science and Technology", "10,000", "1 year"),
    ("2017", "Chemically Modified Electroactive Polymer Nanoparticles for Electrochemical Detection of Heavy Metal Ions", "Dr. Alex Joseph, Dr. Bejoy Thomas", "Chemistry",
     "Science and Engineering Research Board (SERB), Department of Science and Technology, Government of India", "27,04,880", "3 years (2017–2020)"),
    ("2016", "Selective Augmentation of Research and Development (SARD)", "Dr. Alex Joseph", "Chemistry", "Kerala State Council for Science and Technology", "32,00,000", "3 years (2016–2019)"),
    ("", "Nano-cellulose phosphate", "Dr. Bejoy Thomas", "Chemistry", "UGC", "11,50,800", "—"),
    ("", "Imperial Forestry: Ambiguities and Contradictions", "Dr. M. V. Krishnakumar", "History", "UGC", "9,44,600", "—"),
    ("", "Development of low-temperature cured NR latex nanocomposites", "Ms. Sona John", "Chemistry", "UGC", "1,60,000", "—"),
    ("", "A Study of Hopf Algebras", "M. C. Thomas", "Mathematics", "UGC", "1,50,000", "—"),
    ("", "A Study of Bank Mergers in India", "Dr. Sony Kuriakose", "Commerce", "UGC", "1,40,000", "—"),
    ("", "Black Consciousness and the Politics of Empowerment", "Dr. Bijimol Thomas", "English", "UGC", "1,25,000", "—"),
    ("", "Reconstructive Post Theory and Eco-Concerns", "Dr. Princy Jacob", "English", "UGC", "1,00,000", "—"),
    ("", "Role of the National Rural Employment Guarantee Scheme in Rural Development", "Capt. Prageesh C. Mathew", "Commerce", "UGC", "1,00,000", "—"),
    ("", "A Study on the Limit Classifications of the Third-order Formally Symmetric Differential Expressions", "Dr. K. V. Alice", "Mathematics", "UGC", "1,00,000", "—"),
    ("", "Entry of Corporates into Retailing", "Benny K. P.", "Commerce", "UGC", "90,000", "—"),
    ("", "A Historic Perspective on Tourism Development", "Benny K. A.", "History", "UGC", "73,000", "—"),
]




# Communicative English is no longer a department (30 November 2026). Its two teachers are listed under
# Commerce (Self-Financing), in a separate English tab (not with the Department of English).
for _f in DEPARTMENTS["communicative-english"]["faculty"]:
    _f.update(group="English", head=False, desig=_f["desig"].replace(" & Head", ""))
DEPARTMENTS["commerce-self-financing"]["faculty"] += DEPARTMENTS["communicative-english"]["faculty"]
DEPARTMENTS["communicative-english"]["faculty"] = []
