# -*- coding: utf-8 -*-
"""Scholarships, endowment awards, endowment lectures and fee concessions, from the Handbook & Calendar 2026-27
(pages 121-127). Shown on the Scholarships page and, for each department, on its Awards tab.

Endowment awards: the awardee receives the interest on the endowment, under the guidelines of each endowment.
Deposit numbers and amounts are kept out of the website."""

# (group, [(award, who it is for, instituted by)]); group is "general" or a department's page address
ENDOWMENT_AWARDS = [
    ("general", [
        ("St. Mary's Scholarship", "The daughter of a widow", "Dr. K. J. John"),
        ("Mar George Punnakottil Award", "The best NCC cadet", "Dr. K. J. John"),
        ("Sri. Joseph Kulathinal Merit-cum-Means Award", "A student chosen from all students, on merit and means", "Sri. Joseph Kulathinal"),
        ("Sri. K. D. Francis Award", "The top scorer in SSLC among the children of the non-teaching staff of Newman College", "Sri. K. D. Francis"),
        ("Newman Talent Scholarship", "Students of talent, run by the college", "Newman College"),
    ]),
    ("english", [
        ("Msgr. Mathew Palamattam Award", "The top scorer in MA English (final)", "Msgr. Mathew Palamattam"),
        ("Prof. Sr. Berchumans Memorial Award", "The top scorer in Part I English (up to the fourth semester)", "Family of Prof. Sr. Berchumans"),
        ("Prof. Sr. Amanda Memorial Award", "The top scorer in BA English (up to the fourth semester)", "Family of Prof. Sr. Amanda"),
        ("Prof. Elizabeth Joseph Award", "The top scorer in MA English (up to the second semester)", "Prof. Elizabeth Joseph"),
        ("Prof. Manuel Thomas Memorial Award", "The top scorer in BA English (final)", "Family of Prof. Manuel Thomas"),
        ("SABS Sisters Award", "The top scorer in MA English (final)", "SABS Congregation"),
    ]),
    ("mathematics", [
        ("Prof. T. S. Chacko Award", "The top scorer in BSc Mathematics (up to the fourth semester)", "Prof. T. S. Chacko"),
        ("Prof. K. Bhaskaran Nair Award", "The top scorer in MSc Mathematics (final)", "Prof. K. Bhaskaran Nair"),
    ]),
    ("physics", [
        ("Prof. U. V. John Memorial Award", "The top scorer in BSc Physics (up to the fourth semester)", "Family of Prof. U. V. John"),
        ("Anusha Memorial Award", "The top scorer in BSc Physics (up to the second semester)", "Classmates"),
    ]),
    ("chemistry", [
        ("Prof. V. A. Mathew Memorial Award", "The top scorer in BSc Chemistry (up to the fourth semester)", "Family of Prof. V. A. Mathew"),
        ("Prof. P. C. Abraham Award", "The top scorer in BSc Chemistry (up to the second semester)", "Prof. P. C. Abraham"),
        ("Dr. K. U. Joseph Memorial Award", "The top scorer in MSc Chemistry (up to the second semester)", "Family of Prof. K. U. Joseph"),
        ("Prof. Lucy James Merit-cum-Means Award", "A BSc Chemistry student, on merit and means", "Prof. Lucy James"),
        ("Sr. Jose Mary Memorial Endowment", "A quiz in Chemistry", "Fr. Jose Mulanjananiyil"),
    ]),
    ("zoology", [
        ("Prof. Kochuthressia Joseph Award", "The top scorer in BSc Zoology (final)", "Prof. Kochuthressia Joseph"),
    ]),
    ("botany-biotechnology", [
        ("Prof. K. J. John Award", "The top scorer in BSc Botany (final)", "Prof. K. J. John"),
        ("Sr. Lissieux Award", "The top scorer in BSc Botany (final)", "Prof. Biniamma Abraham"),
    ]),
    ("economics", [
        ("A. S. Gafoor Memorial Award", "The top scorer in BA Economics (up to the fourth semester)", "Classmates"),
        ("Rony M. Joshy Memorial Award", "The top scorer in BA Economics (final)", "Family of Sri. Rony M. Joshy"),
    ]),
    ("history", [
        ("Jins Jacob Memorial Award", "The top scorer in BA History (up to the fourth semester)", "Classmates"),
        ("Golden Jubilee Memorial Endowment Award", "The top scorer in BA History (up to the fourth semester)", "BA History alumni, 1977–80 batch"),
        ("Award for the Top Scorer in History", "The top scorer in BA History (final year)", "K. J. George (alumnus)"),
    ]),
    ("commerce", [
        ("Prof. M. J. John Award", "The top scorer in MCom (up to the second semester)", "Prof. M. J. John"),
    ]),
]

# Other endowments: lectures, quizzes and college-wide awards. (name, instituted by, department or "")
OTHER_ENDOWMENTS = [
    ("Prof. V. A. Mathew Memorial Lecture", "Family of Prof. V. A. Mathew", ""),
    ("Mar Mathew Pothanamuzhy Memorial Lecture", "Rev. Dr. Thomas Pothanamuzhy", ""),
    ("Mar George Punnakottil Sacerdotal Golden Jubilee Memorial Lecture", "Mar George Punnakottil", ""),
    ("Prof. K. S. Tomy Endowment Lecture", "Prof. K. S. Tomy", ""),
    ("Prof. C. J. Thomas Memorial English Literary Quiz", "Family of Prof. C. J. Thomas", "english"),
    ("Dr. George Joseph Endowment Inter-Collegiate Mathematics Quiz", "Dr. George Joseph", "mathematics"),
    ("NSS Awards (two)", "NSS", ""),
    ("Best Outgoing Student Award", "College Office", ""),
    ("Awards for the Best Male Singer and the Best Female Singer", "Dr. Jose Augustine, former Head of English, and alumni", ""),
    ("James M. E. Memorial Best Library User Award", "Non-teaching staff, Newman College", ""),
    ("Pulimoottil Best Speaker Award", "Pulimoottil Silks, Thodupuzha", ""),
]

# Government scholarships: (level, scheme, amount, who can apply, when to apply)
GOVT_SCHEMES = [
    ("State", "Suvarna Jubilee Merit Scholarship", "₹10,000 a year", "50% marks in the qualifying examination; from a BPL family", "After first-year admission"),
    ("State", "State Merit Scholarship", "Degree ₹1,250 a year; PG ₹1,500 a year", "50% marks in the qualifying examination; family income up to ₹1 lakh", "After first-year admission"),
    ("State", "District Merit Scholarship", "₹1,250 a year", "A+ grade in the SSLC examination", "After first-year admission"),
    ("State", "C. H. Muhammed Koya Scholarship for girls", "Degree ₹4,000 a year; PG ₹5,000 a year", "Muslim girl students; family income up to ₹2.5 lakh", "After first-year admission"),
    ("State", "Hostel fee for Muslim girls", "Up to ₹10,000 a year", "Muslim girls in government-approved hostels; family income up to ₹2.5 lakh", "After first-year admission"),
    ("State", "Muslim Nadar Scholarship", "₹125 a year", "Girl students of the Muslim and Nadar communities; 50% marks; family income up to ₹18,000 a year", "After first-year admission"),
    ("State", "Fee and hostel concession for students with disabilities", "Fee concession", "Blind, deaf and physically challenged students with family income below ₹25,000 a year", "After first-year admission"),
    ("State", "Higher Education Scholarship", "UG: ₹12,000, ₹18,000 and ₹24,000 in the first, second and third years; PG: ₹40,000 and ₹60,000 in the first and second years",
     "First-year students with high marks in the qualifying examination; renewed on academic progress", "After first-year admission"),
    ("Central", "Post-matric Scholarship for Minority Students", "Tuition fees and maintenance allowance", "Muslim and Christian students with 50% marks in the qualifying examination; family income up to ₹2 lakh",
     "As announced by the Government of India (minorityaffairs.gov.in)"),
    ("Central", "Central Sector Scholarship", "UG ₹1,000 a month; PG ₹2,000 a month", "Family income up to ₹6 lakh", "As announced by the Government of India"),
]

FEE_CONCESSIONS = [
    "Students of the Scheduled Castes, Scheduled Tribes and OEC are eligible for full fee concession, with a nativity and community certificate from the Village Officer if these are not in the SSLC book. Applications go to the Harijan Welfare Department through the Principal within the time given.",
    "The lump-sum grant and monthly stipend are released on the Principal's certificate of good conduct, attendance and progress in studies.",
    "Students of other backward and forward communities from poor families who belong to Kerala are eligible for full fee concession under the Kumara Pillai Commission Report (KPCR), with nativity and income certificates (income below ₹1 lakh, UG and PG) from the Village Officer.",
    "Students in need can apply to the college Student Aided Fund (SAF) in August.",
    "The Students' Welfare Scheme, begun in the college's Ruby Jubilee year, helps students facing prolonged and expensive medical treatment or natural calamities.",
    "Fee concession is available only to students admitted under the merit quota; in the self-financing stream, only to SC, ST and OEC students admitted under the merit quota.",
]


def awards_of(dept):
    """Endowment awards and other endowments of one department: (awards, other endowments)."""
    awards = next((a for g, a in ENDOWMENT_AWARDS if g == dept), [])
    other = [(n, by) for n, by, d in OTHER_ENDOWMENTS if d == dept]
    return awards, other
