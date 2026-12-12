# -*- coding: utf-8 -*-
"""Content for pages that the current website keeps on separate URLs.
Compiled from newmancollege.ac.in on 25 November 2026 and rewritten in plain English.
Empty pages on the current site are recorded as EMPTY so the model shows "To be added"."""


ADMIN_OFFICERS = [
    ("Principal", "Prof. Dr. Jenni K. Alex"),
    ("Vice-Principal", "Prof. Biju Peter"),
    ("Vice-Principal", "Capt. Prageesh C. Mathew"),
    ("Bursar", "Rev. Fr. Benson N. Antony"),
    ("Director, Self-Financing Division", "Rev. Fr. Alen Alex Vellamkunnel"),
    ("Staff Adviser", "Dr. M. V. Krishnakumar"),
    ("Staff Secretary", "Ms. Dary John"),
    ("Staff Council Secretary", "Ms. Liz Jacob"),
    ("IQAC Coordinator", "Dr. Anju T. R."),
    ("Junior Superintendent", "Sr. Jayamol Thomas"),
    ("Chief Superintendent of Examinations", "Dr. Xavier Kurian P."),
    ("MGU-UGP Nodal Officer; Chairman, College Admission Committee", "Dr. Bany Joy"),
    ("State Public Information Officer", "Fr. Dr. Eldho K. Thomas"),
    ("Assistant State Public Information Officer", "Mr. Dayas Mathew"),
]

OFFICE_STAFF = [
    ("Officers", [("Prof. Dr. Jenni K. Alex", "Principal"), ("Mr. Biju Peter", "Vice-Principal"), ("Capt. Prageesh C. Mathew", "Vice-Principal"),
                  ("Fr. Benson N. Antony", "Bursar"), ("Sr. Jayamol Thomas", "Junior Superintendent"), ("Mr. Leo Kuriakose", "Head Accountant")]),
    ("Clerks and typists", [("Mr. Jijo Thankachan", "UDC"), ("Mr. Mathews M. J.", "UDC"), ("Mr. Jerin George", "UDC"), ("Mr. Dayas Mathew", "LDC"),
                            ("Sr. Anju Thomas", "LD Store Keeper"), ("Ms. Alby Mathew", "LDC"), ("Mr. Ajin Joy", "LDC"), ("Mr. Rijo John", "LD Computer Assistant"), ("Mr. Bins T. K.", "LDC")]),
    ("Library", [("Ms. Liz Jacob", "UGC Librarian (MLISc, NET)"), ("Mr. Sajilmon George", "Library Assistant"), ("Ms. Meenu C. Thayil", "Library Assistant")]),
    ("Laboratory assistants", [(n, "Laboratory Assistant") for n in ["Ms. Susan Jose", "Ms. Dais Mary Jose", "Mr. Ajo Martin Thomas", "Mr. Jestin James", "Mr. George Joseph",
                               "Ms. Nisha Joseph", "Mr. Shibin Paul", "Mr. Bibin Biju", "Ms. Amrutha Mani", "Mr. Albin Joshy"]]),
    ("Office assistants", [(n, "Office Assistant") for n in ["Ms. Josna Jose", "Ms. Neenu Manuel", "Mr. Tony Pious", "Mr. Jibin Jose"]]),
    ("Mechanic", [("Mr. Jinesh Joseph", "Mechanic")]),
    ("Hostel", [("Fr. Benson N. Antony", "Director"), ("Sr. Celine Kallumgal SABS", "Warden")]),
    ("Ad hoc staff", [(n, "") for n in ["Mr. Sangeeth Jose", "Ms. Jenimol Augustine", "Ms. Siny Joseph", "Mr. Tibin Joseph Baby", "Mr. Ginoj Joseph"]]),
]
OFFICE_STAFF_SOURCE = "Handbook & Calendar 2026–27, pages 29–31."

RETIRED = {
    "English": ["Rev. Msgr. Mathew Palamattam", "Prof. K. G. Gopalakrishnan Nair", "Prof. P. M. John", "Prof. K. O. Ouseph", "Prof. A. M. Rosamma",
                "Prof. K. A. Aprem", "Prof. Baby Thomas", "Prof. Jose Peter", "Prof. Elizabeth Joseph", "Fr. (Dr.) Francis Nambiaparampil",
                "Dr. George Justine V.", "Prof. K. J. Celine", "Prof. P. J. Sebastian", "Dr. K. V. Dominic", "Prof. Vincent John K.", "Prof. Baby George",
                "Sr. (Dr.) Leelamma Mathew", "Sr. (Dr.) Aniamma V. M.", "Prof. P. A. John", "Prof. Joseph Chacko", "Dr. Vincent Aerath", "Prof. Jose K. J.",
                "Sr. Amenda †", "Prof. C. J. Thomas †", "Prof. T. S. Thomas †", "Prof. Annamma Thomas †", "Prof. Manuel Thomas †", "Sr. Berchmans †",
                "Prof. Varkey Mattam †", "Prof. P. K. Kuriakose †"],
    "Malayalam": ["Prof. A. T. John", "Rev. Sr. Vigilia Thottumkal", "Prof. M. T. Joseph", "Prof. K. M. Mathew", "Prof. P. M. Ulahannan", "Prof. T. J. Joseph", "Prof. P. J. Joseph †"],
    "Hindi": ["Prof. N. V. Thomas", "Prof. K. A. Sivaraman", "Prof. T. M. Jose", "Prof. E. J. Margaret", "Dr. Elsy Augustine", "Dr. M. Sasidharan Nair", "Prof. Lally Thomas"],
    "Mathematics": ["Prof. K. Bhaskaran Nair", "Prof. T. S. Chacko", "Prof. M. M. George", "Prof. Thomas Paily", "Sr. Gracy Joseph", "Prof. Aney Joseph",
                    "Prof. Marykutty Thomas", "Prof. M. C. Thomas", "Prof. Geetha Joseph", "Prof. Baby Joseph", "Prof. P. V. Joseph †", "Sr. Grace Joseph †", "Prof. George Josen †"],
    "Statistics": ["Rev. Sr. Vincent Mary"],
    "Physics": ["Prof. Jose Joseph", "Prof. P. J. Mathew", "Rev. Sr. Sibia", "Prof. C. M. Chacko", "Prof. M. C. John", "Prof. C. A. Joseph", "Prof. E. D. Sebastian",
                "Prof. Jose Abraham", "Prof. T. Ousepachan", "Rev. Sr. Tresa Maria", "Prof. K. M. Luka", "Prof. Philomina Dominic", "Prof. V. V. Chackochan",
                "Prof. K. P. Geetha", "Prof. K. S. Tomy", "Prof. Philomenamma George", "Prof. C. B. Satheeshkumar", "Dr. K. A. Joseph", "Prof. U. V. John †",
                "Prof. P. S. Cherian †", "Prof. M. M. George †"],
    "Chemistry": ["Prof. P. C. Abraham", "Prof. K. A. Thomas", "Prof. V. J. George", "Prof. Johny Joseph", "Prof. Annie Philip", "Prof. K. J. Devasia",
                  "Prof. P. M. Mercy", "Dr. Lissy Jose", "Prof. Lucy James", "Prof. Glory Varkey", "Prof. N. J. James", "Prof. Joseph Daniel",
                  "Prof. Rosaline Francis", "Prof. Dolly Joseph", "Prof. M. T. John", "Dr. Lovely Mathew P.", "Prof. T. G. Clement", "Prof. V. A. Mathew †",
                  "Sr. Jose Mary †", "Dr. K. U. Joseph †"],
    "Botany": ["Rev. Sr. Lisieux", "Rev. Sr. Bertha", "Prof. K. J. John", "Prof. Cicily Sebastian", "Prof. Mary V. D.", "Prof. Biniamma Abraham", "Dr. Leena John"],
    "Zoology": ["Prof. N. V. John", "Prof. Mathew M. Maliekal", "Prof. Kochuthresia Joseph", "Prof. Annamma Mathew", "Prof. V. M. Ouseph †"],
    "Economics": ["Prof. K. J. Kurian", "Prof. K. J. Thomas", "Prof. T. J. Joseph", "Fr. N. C. Paul", "Prof. Gracy Mathew", "Prof. Jessy Mathew", "Prof. T. M. Mani †"],
    "History": ["Prof. Ittera Chacko", "Prof. Joseph Augustine", "Prof. M. J. Jacob", "Prof. A. K. John †", "Prof. Mathew Thomas †", "Prof. Jacob Mathew †"],
    "Political Science": ["Prof. V. C. Joseph", "Prof. Joy Joseph", "Prof. T. J. Francis †"],
    "Commerce": ["Prof. M. C. George", "Prof. P. C. Mathai", "Prof. M. J. John", "Prof. Jojo Joseph", "Prof. Joy Jose", "Prof. Jose Varghese",
                 "Prof. K. J. Thressiamma", "Prof. K. A. Thomas", "Prof. K. M. Thomas", "Prof. K. P. Benny"],
    "Physical Education": ["Prof. Jacob Jose", "Prof. K. A. Mary"],
}
RETIRED_NONTEACHING = ["Rev. Fr. John Kallarackal", "Sri. M. O. Kuriakose", "Sri. C. V. Thomas", "Sri. K. V. Joseph", "Sr. Annie Grace", "Sri. M. J. Mathai",
    "Sri. K. P. Paily", "Sr. K. K. Marykutty", "Sri. K. J. Thomas", "Sri. N. V. Joseph", "Sri. K. M. John", "Sri. Joseph Chakkittukudiyil", "Sr. Mary Madappilly",
    "Sri. K. D. Francis", "Smt. Rose T. T.", "Smt. P. J. Philomina", "Sri. K. J. Thomas (Vazhakulam)", "Sri. N. C. John", "Sri. V. C. George",
    "Smt. Rosamma Joseph", "Sri. K. V. Sebastian", "Sri. Mathew Joseph", "Sri. James T. V.", "Sri. P. J. Francis", "Sri. P. O. Thomas", "Sri. K. T. Sebastian",
    "Smt. Annakutty P. J.", "Sri. K. M. Joseph", "Sri. Ulahannan N.", "Sri. T. U. Joseph", "Smt. C. M. Mary", "Sri. V. O. Chacko", "Smt. Rosily Joseph",
    "Smt. Lucy Thomas", "Smt. M. P. Mary", "Smt. V. M. Thressia", "Smt. Aleyamma Paul", "Sri. A. C. Joseph", "Sri. Tomy Sebastian",
    "Smt. Cicilykutty Sebastian", "Smt. Philomina Thomas", "Sr. Elsy K. S.", "Sri. V. A. Mathai †"]

RTI = {
    "intro": "The Right to Information Act, 2005 gives citizens access to information held by public authorities. Newman College falls within this definition and has designated a Public Information Officer to carry out the duties under the Act.",
    "officers": [("First Appellate Authority", "Prof. Dr. Jenni K. Alex", "Principal and Professor", "principal@newmancollege.ac.in"),
                 ("Public Information Officer", "Fr. Dr. Eldho K. Thomas", "Assistant Professor, Department of Mathematics", "fr.dr.eldhokthomas@newmancollege.ac.in"),
                 ("Assistant Public Information Officer", "Mr. Dayas Mathew", "College office", "")],
    "steps": ["Write to the Public Information Officer, Newman College, Thodupuzha – 685 585, Idukki District, Kerala, with your name, address, telephone number and the information you need, and sign the request.",
              "You do not have to give a reason for asking.",
              "The application fee is ₹10. Copies of documents are charged at the rate fixed by the Kerala State Information Commission.",
              "If you get no reply within the time allowed, or the information is refused, you can appeal to the First Appellate Authority (the Principal)."],
    "doc": ("RTI declaration (PDF)", "/uploads/2023/09/RTI-Declaration.pdf"),
}

GRIEVANCE = {
    "intro": "The Grievance Redressal Committee, led by the Principal, handles concerns from students, staff and others fairly and promptly, following UGC norms.",
    "rules": ["Members serve a two-year term; a meeting is valid with at least two members present.",
              "The committee reports to the Vice-Chancellor of the affiliating university within 15 days of receiving a complaint."],
    "members": [("Dr. Jenni K. Alex", "Principal (Chairperson)"), ("Prof. Biju Peter", "Convener"),
                ("Ms. Jisha Jacob", "Member"), ("Ms. Mariatte Mathew", "Student representative")],
    "email": "grievance@newmancollege.ac.in",
}

ANTI_RAGGING = {
    "intro": "Ragging in any form, by words or actions that tease, mistreat or harm a fresher or junior student, is a non-bailable offence, and the college takes severe action against it under the UGC Regulations on Curbing the Menace of Ragging in Higher Educational Institutions, 2009.",
    "committee": [("Dr. Jenni K. Alex", "Principal (Chairman)"), ("Prof. Biju Peter", "Vice-Principal (Member)"),
                  ("Capt. Prageesh C. Mathew", "Member"), ("Ms. Jisha Jacob", "Member"), ("Sr. Jayamol Thomas", "Non-teaching staff representative"),
                  ("Mr. Sabu Neyyasseri", "Local media representative"), ("Mr. N. Raveendran", "NGO representative"), ("Ms. Jancy Joy", "Parents' representative")],
    "committee_role": "Considers the squad's findings and decides the action and punishment.",
    "squad_role": "Nominated by the Principal. Keeps watch on campus, makes surprise checks of hostels and other likely places, investigates incidents and reports to the committee.",
}

CODE_OF_CONDUCT = [
    ("Managing Board", ["The board (Patron, Manager, Principal and members nominated by the Manager) works together for the college's vision and mission and meets at least once a year.",
                        "It gives priority to academic growth, timely upkeep of buildings, fair and transparent administration, and regular feedback from students, staff and parents.",
                        "It engages the local community, prevents discrimination and implements the requirements of the Government and the higher-education council."]),
    ("Principal", ["Leads the college's vision and mission creatively and impartially, with the support of the management.",
                   "Evaluates colleagues fairly, encourages research and maintains discipline among staff and students.",
                   "Files an official complaint without delay when sexual harassment, or abuse or violence against members of Scheduled Castes or Scheduled Tribes, is reported."]),
    ("Teachers", ["Model the values they teach, keep up professional growth and take part in seminars, professional bodies and extension work.",
                  "Carry out teaching, practical and research duties conscientiously and help with admissions, counselling and examinations."]),
    ("Teachers and students", ["Treat every student fairly and with respect, whatever their background, and encourage academic and personal growth.",
                               "Assess students only on what they achieve."]),
    ("Teachers and colleagues", ["Treat colleagues with respect and support their development; caste, creed, religion, race or sex never influence professional conduct.",
                                 "Do not make unsubstantiated allegations against colleagues."]),
    ("Teachers and the authorities", ["Follow rules and procedures and seek change through proper channels; avoid outside work, such as private tuition, that conflicts with duties.",
                                      "Cooperate in policy-making, honour contract terms, give due notice before leaving, and take leave only when unavoidable."]),
]

INTERNAL_EVAL = {
    "scope": ["Covers all programmes and courses under the outcome-based education (OBE) policy.",
              "Tracks student progress through evaluations at regular intervals during the year.",
              "Encourages active learning, gives timely feedback and assesses knowledge and skills fairly."],
    "method": ["Internal assessment is conducted by the college under MG University guidelines; the end-semester examination is conducted by the University.",
               "Theory courses: attendance, assignments and two centrally conducted internal examinations.",
               "Practical courses: attendance, submission of records, and knowledge and performance."],
    "process": ["Two centralised internal examinations for theory courses, with dates announced well in advance.",
                "Teachers set the papers and hand them to the Exam Office about three days before the examination; invigilation and valuation follow the end-semester pattern.",
                "Valued scripts are returned in class so students can check and correct their marks.",
                "Departments display the A form (course-wise marks) and B form (semester totals) on notice boards and share them with students before the end-semester examinations."],
    "services": [("Registration", "Tells students the deadlines and procedure for end-semester registration."),
                 ("Scheduling", "Sets and announces internal examination timetables with the Staff Council, avoiding clashes."),
                 ("Valuation", "Collects question papers in advance, returns valued scripts and publishes the A and B forms."),
                 ("Special cases", "Arranges support for students with disabilities or health problems."),
                 ("Grievances", "Acts as the second tier of the three-tier grievance system for evaluation.")],
    "grievance": [("Tier 1", "Teacher, mentor or Head of Department"), ("Tier 2", "Principal and Exam Office"), ("Tier 3", "The University")],
    "obe": ["OBE adopted in 2022, supported by software for course and assessment management.",
            "Teachers enter course outcomes aligned with Bloom's taxonomy and map each question to them.",
            "Marks entered question by question generate course- and programme-outcome attainment, used to improve the curriculum."],
    "calendar_pdf": "/uploads/2023/11/Exam-calendar.pdf",
}

RESEARCH_COMMITTEE = ["Dr. George Sebastian", "Dr. Alex Joseph", "Dr. Beena Mary John",
                      "Dr. Cintil Jose Chirayil", "Dr. M. V. Krishnakumar", "Dr. Indu Sebastian", "Dr. Jerome K. Jose", "Dr. Anju T. R.", "Dr. Jenni K. Alex"]

IIC = {
    "intro": "The Institution's Innovation Council is a Ministry of Education initiative to build an innovation ecosystem on campus. Newman College set up its IIC in July 2021.",
    "achievements": ["BIIC Institutional Innovation Leadership Award 2026 from Mahatma Gandhi University.", "3.5-star rating in the IIC 4.0 calendar year.", "IIC certificates for 2020–21 and 2021–22."],
    "focus": ["A lively innovation ecosystem on campus", "Start-up and entrepreneurship support", "Preparing for the Atal Ranking of Institutions on Innovation Achievements (ARIIA)",
              "Pre-incubation, ideation and mentoring", "Critical thinking among students"],
    "functions": ["Run the innovation and entrepreneurship activities set by the Ministry's Innovation Cell", "Create awareness of IPR and help with patents and copyrights",
                  "Promote internships", "Identify and reward innovations and share success stories",
                  "Hold workshops and meetings with entrepreneurs, investors and professionals, and build a mentor pool", "Network with entrepreneurship development organisations"],
}
IEDC = {"intro": "Innovation and Entrepreneurship Development Centres give students room to experiment and innovate.",
        "edc": "The college's Entrepreneur Development Club was registered on 11 December 2019 with the Directorate of Industries and Commerce, Government of Kerala."}
IPR = {"intro": "The IPR Cell creates awareness of intellectual property and supports teachers and students in protecting their inventions.",
       "achievements": ["Certificate of Appreciation for active participation in the National Intellectual Property Awareness Mission (NIPAM), launched under Azadi Ka Amrit Mahotsav.",
                        "Patent secured by Dr. Sr. Mariat George, Department of Botany & Biotechnology (February 2026).",
                        "Indian Patent No. 370393 (Dr. Anu Mary Joseph, Chemistry), from her doctoral work on devulcanisation of rubber.",
                        "Patent publications announced in June and July 2026."]}

LEARNING_OUTCOMES = [("Programme outcomes", "/uploads/2023/11/Programme-Outcomes.pdf"), ("Programme-specific and course outcomes: UG", "/uploads/2023/11/Learning-Outcome-PSOCO-UG.pdf"),
                     ("Programme-specific and course outcomes: PG", "/uploads/2023/11/Combine-PG-1.pdf"), ("Course outcomes: MGU-UGP (Honours) syllabi", "https://cap.mgu.ac.in/mguugp/syllabus.jsp")]

SSR = [("Self Study Report 2023 (fourth cycle)", "/uploads/2024/03/SSR-2023.pdf"), ("Self Study Report 2015 (third cycle)", "/uploads/2017/09/SSR2015.pdf")]
NIRF = [("2025–26", "College", "/uploads/2026/03/Newman-College20260224-1-3.pdf"), ("2025–26", "College (overall)", "/uploads/2026/03/Newman-College-overall-1-3.pdf"),
        ("2025–26", "SDG institution", "/uploads/2026/03/Newman-CollegeSDG-1-4.pdf"), ("2026", "Innovation (ARIIA)", "/uploads/2026/04/NIRF-Innovation-ARIIA-2023.pdf"),
        ("2023–24", "College", "/uploads/2025/01/Newman-College-NIRF-2023-24.pdf"), ("2023–24", "SDG institution", "/uploads/2025/01/Newman-NIRF_-SDG.pdf"),
        ("2023", "College", "/uploads/2023/09/NIRF-2022-23-COLLEGE.pdf"), ("2023", "College (overall)", "/uploads/2023/09/NIRF-2022-23-COLLEGE-OVERALL.pdf"),
        ("2021–22", "College", "/uploads/2020/01/NIRF-REPORT-2021-2022.pdf"), ("2020–21", "College", "/uploads/2020/01/Newman-College20210308-.pdf"),
        ("2017–18", "College", "/uploads/2020/01/NIRF-REPORT-2017-18-1.pdf")]
NIRF_NOTE = "On the current page the 2018–19 and 2019–20 links open the 2017–18 report, and the 2022–23 college report is listed twice."
TENDERS = [("February 2026", "Sealed tenders invited for the purchase of chemicals, glassware and laboratory equipment", "/uploads/2026/02/Newman_College_PD_Head__Tender_February_2026.pdf")]
ORGANOGRAM_IMG = "/uploads/2023/11/organogram-new-scaled.jpg"
LINWAYS = {"web": "https://newmancollegev4.linways.com/", "android": "https://play.google.com/store/apps/details?id=com.linways.lms",
           "ios": "https://apps.apple.com/in/app/linways-v4/id1622767410"}
SCHOLARSHIP_PDF = "/wp-content/uploads/2022/07/scholarship-website.pdf"
SCHOLARSHIPS = {
    "intro": "Scholarships and prizes from many agencies encourage talented and hard-working students.",
    "govt": ["Merit in the qualifying examination or within the course", "Financial need (including income-based national loan scholarships)",
             "Family background: children of plantation workers (rubber, coffee, cardamom), ex-servicemen, toddy workers, Union Government employees and political sufferers",
             "Students with disabilities, sports achievers, and women with high marks in English", "Subject-specific awards, such as a scholarship for MSc science students"],
    "college": ["Newman Talent Scholarship, run by the college",
                "Endowment awards from benefactors, teachers and alumni: winners receive the interest on each endowment. Awards cover the whole college and the departments of English, Mathematics, Physics, Chemistry, Zoology, Botany, Economics, History and Commerce, many for top scorers in a course or semester.",
                "Other endowments: memorial lectures, quiz endowments in English, Chemistry and Mathematics, NSS awards and a best outgoing student award"],
}
TASK_FORCE_PDF = ("Handbook & Calendar 2026–27 (PDF)", "/uploads/calendars/handbook-calendar-2026-27.pdf")



# --------------------------------------------------------------------------
# Facilities (from the Facilities menu of the current site and the college profile)
# Each: (name, details list, source-note). Empty list = page exists but has no content.
# --------------------------------------------------------------------------
LIBRARY = {
    "collection": [("Books", "50,431"), ("Reference volumes", "1,674"), ("Journals and magazines", "97")],
    "automation": ["Automation began in 2003 with SOUL (UGC-INFLIBNET); fully automated since 2015 with LIBSOFT, an integrated library management system.",
                   "Barcoded books and ID cards for issue and return, and a barcode gate register for entry and exit."],
    "eresources": [("UGC-INFLIBNET N-LIST", "Individual logins for staff, PG students and research scholars; a common login for UG students."),
                   ("DELNET", "Access to major digital library resources in South Asia."),
                   ("UGC-INFONET e-journals", "At the MGU study centre on campus, through the University library's VPN."),
                   ("MG University e-journals", "Remote access through Shibboleth."),
                   ("Web OPAC", "Catalogue with e-books, journals, theses, open educational resources, magazines and previous question papers.")],
    "sections": ["Reference section with texts for every syllabus", "New arrivals, periodicals and newspapers display", "Research scholars' hub",
                 "Browsing centre", "Reprography corner (photocopy, print, scan)", "CD/DVD library", "Facilities for differently abled users", "Archive of old books, newspapers and bound journals"],
    "services": ["Orientation for first-year students", "Reading promotion, book fairs and exhibitions", "Best Library User Award every year",
                 "Plagiarism checking (Grammarly; Turnitin on request)", "Internships for library science students", "Community access for learning during working hours"],
    "links": [("Library catalogue (Web OPAC)", "https://newman.libsoft.org/"), ("Digital library", "https://newmandigital.libsoft.org/"),
              ("Shodhganga", "https://shodhganga.inflibnet.ac.in/"), ("MG University online theses library", "https://www.mgutheses.in/"), ("IndCat", "https://indcat.inflibnet.ac.in/")],
    "librarian": "Smt. Liz Jacob (MLISc)",
}

FAC_GROUPS = [
    ("learning", "Learning and research", [
        ("Library", ["50,431 books, 1,674 reference volumes and 97 journals and magazines.", "LIBSOFT library management system, Web OPAC, N-LIST, DELNET and remote access to MG University e-journals.", "Research scholars' hub and browsing centre.", "Open to the local community for learning during working hours. Librarian: Smt. Liz Jacob."], "library.html"),
        ("Research laboratories", ["DST-FIST materials science laboratory (Chemistry): IR, UV-Vis-DRS and fluorescence spectrometers, electrochemical workstation, ultracentrifuge.", "KSCSTE-supported cellulose nanocomposites laboratory (Chemistry).", "DST-FIST supported Botany and Biotechnology laboratories.", "Computational facility for quantum transport simulations (Physics)."], "research.html#facilities"),
        ("IUCAA Centre for Astronomy Research and Development (ICARD)", ["Hosted by the Department of Physics, linking the college with the Inter-University Centre for Astronomy and Astrophysics (IUCAA), Pune.", "Two telescopes for observational astronomy and public sky-watch programmes.", "A research team led by Dr. Joe Jacob was part of the discovery of the 'Saraswati' supercluster of galaxies."], "departments/physics.html"),
        ("Department laboratories", ["Physics, Chemistry, Botany and Biotechnology, Zoology and Psychology each have their own modern laboratories.", "They are used for the practical classes of the undergraduate and postgraduate programmes and for student projects.", "Specialised research equipment is listed under Research laboratories."], ""),
        ("Language laboratory", ["The English Language Lab has 30 web-enabled computers for English language training.", "Students practise listening, speaking and pronunciation at their own pace.", "Director: Dr. Jerome K. Jose."], ""),
        ("Computer centre", ["About 150 computers across the campus.", "Computer labs in A Block and E Block, a PG Physics computer lab and a computer lab in the library.", "Campus network and internet are looked after by a committee convened by Dr. Alex Joseph."], ""),
        ("Conference halls and ICT", ["Four air-conditioned conference halls.", "16 DLP projectors for classrooms and seminars.", "Smart classrooms, and a Media Lab directed by Dr. Jithin Joy."], ""),
    ]),
    ("sports", "Sports and fitness", [
        ("Indoor stadium", ["Courts for basketball, volleyball and badminton.", "Table tennis training facility.", "Has hosted the Kerala State Youth Volleyball Championship.", "Run by the Department of Physical Education, headed by Mr. Abin Wilson, for training, matches and indoor events."], "departments/physical-education.html"),
        ("Outdoor sports ground", ["A 4-acre ground for outdoor games and athletics.", "Football, cricket, handball and track-and-field events.", "College teams train here under the Department of Physical Education; the Sports Club is coordinated by Mr. Abin Wilson."], "departments/physical-education.html"),
        ("Health club and gym", ["Open gymnasium with machines, free weights and space for functional training, open to students and the local community.", "Indoor gymnasium.", "Newman College Weightlifting Academy with certified trainers.", "Powerlifting, weightlifting and wrestling."], ""),
        ("Yoga centre", ["Yoga training by an instructor for students and staff.", "International Yoga Day is observed with NCC cadets and NSS volunteers.", "Director: Mr. Abin Wilson."], ""),
    ]),
    ("green", "Green campus", [
        ("Herbal garden", ["Medicinal plant garden of herbs, shrubs and trees for training and research in herbal drugs.", "Funded by the Ministry of AYUSH and the State Medicinal Plant Board, Government of Kerala.", "Students learn to identify medicinal plants and their uses in traditional systems of medicine."], "departments/botany.html"),
        ("Butterfly garden", ["Set up with the Department of Social Forestry, Government of Kerala, for native and migratory butterflies at every life stage.", "Open to students and the local community."], "departments/botany.html"),
        ("26-acre campus", ["Green-campus, biodiversity and organic farming initiatives.", "Home to the botanical, herbal and butterfly gardens and the Pachathuruthu.", "Swachhta Campus committees of teachers look after cleanliness and green initiatives."], "about.html"),
    ]),
    ("student-life", "Student support and residence", [
        ("Counselling", ["The Counselling Cell offers free, confidential one-to-one counselling for personal, academic and emotional concerns. Students can walk in or be referred by a teacher, and a counsellor will see them in private.",
                         "Coordinator: Dr. Fr. Georgekutty Kochuchakkalackal; joint conveners: Dr. Sr. Leena P. Kuriakose and Dr. Sr. Cinjumol Thomas.",
                         "Group sessions on stress, examination anxiety, relationships and study skills, especially for first-year students.",
                         "Where needed, students are referred to qualified professionals outside the college, with their consent."], ""),
        ("Jeevani Centre for Student Wellbeing", ["Jeevani is the Government of Kerala's mental-health programme for college students, started in 2019–20 by the Directorate of Collegiate Education with technical support from NIMHANS, Bengaluru.",
                         "A trained Jeevani counsellor, Abhijith C. Aji, is available on campus.",
                         "Services: confidential counselling for students and staff, mental-health awareness classes, workshops on stress management and life skills, and early identification of students who need support.",
                         "Tele-MANAS, the national mental-health helpline, is free and open round the clock: 14416."], ""),
        ("Mentoring", ["Every student has a teacher mentor, with about 20 students per mentor.", "Individual mentoring sessions at least twice a semester; one or two class advisors for each class.", "Mentors follow their students' academic progress and are the first person to turn to with any difficulty, academic or personal.", "Students who need more help are referred to the Counselling Cell.", "The IQAC Mentoring Committee monitors the system."], ""),
        ("Hostel for girls", ["Hostel accommodation on campus is for girl students only.", "Director: Fr. Benson N. Antony. Warden: Sr. Celine Kallumgal SABS. Phone: 04862 223503.",
                         "Admission is for one academic year and is confirmed after the admission fee and first instalment are paid. A seat in the college does not guarantee a place in the hostel.",
                         "Fixed study hours in the evening, residents back by 5.30 pm after classes, and guests only with the warden's written permission."], ""),
        ("Accommodation for boys", ["The college has no hostel for boys. Private hostels and rooms are available near the campus.", "A committee of teachers acts as caretakers for students living in private hostels, convened by Capt. Prageesh C. Mathew.", "Students staying away from home can approach their mentor or the committee for help."], ""),
        ("Coaching centre", ["Coaching for PSC and UPSC examinations, coordinated by Dr. Xavier Kurian P.", "Coaching for UGC NET and CSIR NET, and for CA foundation and bank examinations.", "Guidance for entrance tests for higher studies.", "The Newman Civil Service Forum, convened by Mr. Sandeep Sabu.", "Remedial teaching for students who need extra help."], ""),
        ("IGNOU study centre", ["Distance-education programmes of IGNOU. Phone: 04862-229086.", "IGNOU examinations are held on campus, coordinated by Dr. Subin Jose."], ""),
    ]),
    ("culture", "Culture and reflection", [
        ("Vijnana Matha Church", ["The church inside the campus, Vijnana Matha Church, Thodupuzha, is open to students and staff for prayer and quiet reflection.", "The church and its premises are kept for prayer, in silence.",
                                  "The college day begins with a morning prayer.", "The Catholic Students Movement (CSM) brings students together for prayer and faith formation.", "Phone: 04862 225958."], "clubs/csm.html"),
        ("Theatre", ["A small theatre with modern audio-visual equipment and comfortable seating, used for film festivals and world-cinema study.", "Meant entirely for students and films: screenings, film study and the students' own short films.", "Director: Dr. George Sebastian, who also coordinates the Drama and Film Club."], ""),
        ("Video centre", ["Used for student film-making: shooting, editing and screening short films and documentaries.", "Works alongside the Media Lab, directed by Dr. Jithin Joy, and the Photography Club."], ""),
        ("Gandhian study centre", ["Promotes the study of Gandhi's life and thought: non-violence, simple living and service, through talks and the observance of Gandhi Jayanti.", "Encourages students to take Gandhian values into community service.", "Programmes on peace, non-violence and communal harmony for students.", "Director: Mr. Tony George."], ""),
        ("Arts and clubs", ["Cultural programmes led by the Student Union's Arts Club.", "Music, Dance, Debate, Quiz and Spoken English clubs."], "campus-life.html#clubs"),
    ]),
    ("amenities", "Everyday amenities", [
        ("Canteen", ["Open 8.30 am to 4.30 pm.", "Spacious and well furnished, with meals and snacks at subsidised rates.", "A Canteen Committee of teachers, convened by Fr. Benson N. Antony, looks after the canteen."], ""),
        ("Honesty Shop", ["Run by the NSS unit: notebooks, pens and other stationery for students and teachers.", "No one staffs the shop. You pick what you need and put the price in the cash box, so it runs on trust."], "clubs/nss.html"),
        ("Co-operative society and store", ["Staff co-operative society. Phone: 04862 227805.", "Campus store for stationery and everyday needs."], ""),
        ("Bank, ATM and post office", ["On-campus bank branch and ATM.", "On-campus post office."], ""),
        ("Photostat and DTP", ["Photocopying, printing and desktop publishing on campus, for notes, records and project reports."], ""),
        ("Drinking water and rest rooms", ["Drinking water and rest rooms for students and staff across the campus."], ""),
        ("Wi-Fi and internet", ["Campus network and internet in departments, laboratories and the library.", "Maintained by the Computer Networking and Internet Facility committee, convened by Dr. Alex Joseph."], ""),
        ("Parking and travel", ["Students park their vehicles in the designated parking area and register their vehicle with campus security; permits are available for students with disabilities.", "The college ID card is needed for the student bus concession."], ""),
        ("Accessibility", ["Support for students with disabilities through the Divyangjan support cell, convened by Dr. Aby Thomas.", "Parking permits are available for students with disabilities."], ""),
    ]),
]

# --------------------------------------------------------------------------
# Cells, committees and clubs
# --------------------------------------------------------------------------
CELLS_FULL = [
    ("icc", "Internal Complaints Committee", "Handles complaints of sexual harassment, gender discrimination and related misconduct, runs awareness programmes and supports complainants.",
     [], [("Ms. Jisha Jacob", "Presiding Officer"), ("Dr. Jenni K. Alex", "Principal"), ("Prof. Biju Peter", "Vice-Principal"),
          ("Sr. Jayamol Thomas", "Office Superintendent"), ("Sr. Celin SABS", "Hostel Warden"), ("Ms. Merline Paul", "Psychologist, Social Justice Department"),
          ("Ms. Jancy Joy", "PTA Joint Secretary"), ("Ms. Liz Jacob", "Librarian"), ("Mr. Arjun Babu", "UG student representative"),
          ("Ms. Mariatte Mathew", "PG student representative"), ("Ms. Reeba Mary Cherian", "Research scholar representative")], "principal@newmancollege.ac.in"),
    ("grievance", "Grievance Redressal Committee", "", [], [], "grievance@newmancollege.ac.in"),
    ("anti-ragging", "Anti-Ragging Committee and Squad", "", [], [], "principal@newmancollege.ac.in"),
    ("sc-st", "SC/ST Monitoring Cell", "Supports the welfare of SC/ST students, helps them obtain government assistance and makes sure no one is marginalised on campus.",
     ["Promote equity, equal opportunity and social inclusion", "Help students deal with discrimination and resolve their grievances", "Monitor schemes and the reservation policy through periodic meetings",
      "Raise awareness of the challenges SC/ST students face", "Give academic, financial and social guidance and counselling"],
     [("Dr. Jenni K. Alex", "Principal (Chairman)"), ("Dr. M. V. Krishnakumar", "Coordinator"), ("Dr. Jerome K. Jose", "Member"), ("Sr. Jayamol Thomas", "Office Superintendent"), ("Abhinav Santhosh", "Student representative")],
     "abythomas@newmancollege.ac.in"),
    ("minority", "Minority Cell", "Supports minority students academically and culturally and helps them obtain financial support.",
     ["Equal access to quality education", "Help with financial support from government agencies and others", "Encourage participation in skills programmes (WWS, SSP, ASAP)"],
     [("Dr. Jenni K. Alex", "Adviser"), ("Fr. Benson N. Antony", "Member"), ("Sr. Leena P. Kuriakose", "Member"), ("Dr. Anu Mary Joseph", "Member"), ("Ms. Milan Johnson", "UG representative"), ("Ms. Fathima Hammed", "PG representative")], ""),
    ("obc", "OBC Cell", "Supports OBC students in their studies and activities and helps them integrate into the mainstream.",
     ["Promote equal opportunities", "Help with government and other financial support and keep students informed of scholarships", "Counselling in emergencies",
      "Ensure the Government of Kerala's reservation policy is followed", "A dedicated channel for grievances"],
     [("Dr. Anju T. R.", "Adviser"), ("Dr. Sr. Simi N. J.", "Member"), ("Dr. M. V. Krishnakumar", "Member"), ("Mr. Nandhu Santhosh", "UG representative"), ("Ms. Sreetha S. Kumar", "PG representative")], ""),
    ("women", "Women Cell (Manaswini)", "The women's forum of the college: a space for women students to build confidence, show their talent, raise concerns and challenge gender stereotypes.",
     ["Seminars, lectures and gender sensitisation programmes", "Driving classes and fitness training", "Legal awareness programmes and competitions",
      "Food fest and exhibition-cum-sale", "Grievance handling and better amenities for women", "An annual gender audit"],
     [("Ms. Sona George", "Coordinator"), ("Dr. Sona Jose", "Coordinator")], ""),
    ("placement", "Placement Cell", "Connects students with employers and prepares them for careers through campus recruitment, career guidance, industry interaction and training.",
     ["Campus recruitment drives", "Career guidance and counselling", "Industry interaction, seminars and training"], [], ""),
]
CELLS_STATUTORY = ["icc", "grievance", "anti-ragging", "sc-st", "minority", "obc"]

CLUBS_FULL = [
    ("Quiz Club", ["Introduces new students to quizzing and guides beginners.", "Encourages participation in state and national quizzes.", "Runs inter-departmental and topic-based quizzes."], "Fr. Dr. Eldho K. Thomas (Mathematics)"),
    ("Science Club", ["Builds interest in science and a scientific outlook.", "2021–22: Heisenberg's birthday (5 December 2021), J. J. Thomson and Becquerel commemoration with a talk on carbon dating (16 December), Energy Conservation Day talk (17 December) and Newton's birthday talk (23 December)."], "Mr. Noble C. Kurian, Dr. Subin Jose"),
    ("Entrepreneur Development Club", ["Registered on 11 December 2019 with the Directorate of Industries and Commerce, Government of Kerala.", "Pachakudukka 2022 (19 August 2022): a two-day organic produce and traditional food fair with KADS Thodupuzha.", "Training in apiculture and fish farming, with honey and fish harvested within a year."], "Dr. Boney Bose"),
    ("Catholic Students Movement (CSM)", ["Faith-based group for Catholic students; Catholic staff are honorary advisers.", "2021–22: a values programme (July 2022, about 180 students), daily intercession, a '20 rupees challenge' to help peers pay for internet access, retreats and fellowship meetings."], ""),
    ("Student Union", ["Elected every year: Chairman, Vice-Chairperson, General Secretary, Arts Club Secretary, Magazine Editor, two University Union Councillors, three UG and two PG representatives.", "Union reports from 2018–19 to 2022–23 are to be added."], "Dr. M. V. Krishnakumar (History)"),
    ("Music Club", [], ""), ("Dance Club", [], ""), ("Debate Club", [], ""), ("Spoken English Club", [], ""),
    ("Bhoomithrasena Club", [], ""), ("Road Safety Club", [], ""), ("Tourism Club", [], ""),
]
NSS = {"intro": "The National Service Scheme, launched in 1969 in Gandhiji's centenary year by the Ministry of Youth Affairs and Sports, develops students' personalities through community service.",
       "facts": ["Two units, NSS Units 29 A and B.", "Programme Officers: Dr. Sr. Bincy C. J. (Malayalam) and Dr. Ratheesh E. R. (Economics).", "The Snehaveedu housing initiative has built 12 homes for families in need."], "missing": "Awards won by the units and the number of volunteers.",
       "officers": ["Dr. Sr. Bincy C. J.", "Dr. Ratheesh E. R."]}

# --------------------------------------------------------------------------
# IQAC documents
# --------------------------------------------------------------------------
IQAC_MINUTES = [(y, f"/uploads/2023/09/IQAC-Minutes-{y.replace('–', '-')}.pdf") for y in ["2018–2019", "2019–2020", "2020–2021", "2021–2022"]] + \
               [("2022–2023", "/uploads/2023/09/IQAC-minutes-2022-2023.pdf"), ("2023–2024", "/uploads/2024/12/IQAC-Minutes-23-24.pdf")]
IQAC_ATR = [(y, f"/uploads/2023/09/ATR-{y.replace('–', '-')}.pdf") for y in ["2018–2019", "2019–2020", "2020–2021", "2021–2022", "2022–2023"]]
IQAC_INITIATIVES = ["Regular IQAC meetings", "Participation in NIRF and ARIIA", "Academic and administrative audit, gender audit and green audit",
    "Quality assessment through PBAS and teacher performance reports", "Preparation and submission of the AQAR", "Accreditation by national and regional agencies",
    "AISHE and portal data submission", "Faculty development, student orientation and staff welfare programmes", "Workshops, seminars and conferences",
    "Collection and analysis of stakeholder feedback", "Student Satisfaction Survey", "Review of teaching, learning and learning outcomes",
    "Innovation, incubation and entrepreneurship", "Result analysis", "Collaborative quality initiatives", "Promotion of best practices",
    "Monitoring of academic and financial plans", "Perspective plans and quality policies", "E-governance through the Linways MIS"]
IQAC_POLICIES = [("Newman College policies", "/uploads/2023/12/Newman-College-Policies.pdf")]
BEST_PRACTICES = [("Best practice 1", "/uploads/2023/12/NCPR-Best-Practice-1.pdf"), ("Best practice 2", "/uploads/2023/12/NSL-Best-Practice-2.pdf.pdf")]
FEEDBACK_PROCESS = ["Every year the IQAC collects curriculum feedback from students, alumni, teachers and employers on a five-point scale (curriculum, academics, ambience, overall satisfaction), on paper or online.",
    "The IQAC consolidates responses into department-wise reports.", "Departments review their feedback, propose changes to curriculum, teaching or facilities, and report back through Action Taken Reports.",
    "The IQAC combines these into an institutional Action Taken Report for the University and the Governing Body.", "Analyses and action reports are shared through the website, e-mail and notice boards."]
FEEDBACK_SAMPLES = [(k, f"/uploads/2023/11/1.4.1-Sample-{v}.pdf") for k, v in [("Students", "Students"), ("Teachers", "Teachers"), ("Employers", "Employer"), ("Alumni", "Alumni"), ("Parents", "Parents")]]
FEEDBACK_ANALYSIS = [("Consolidated 2018–2023", "/uploads/2023/12/1.4.1-Feedback-Analysis-Consolidated-Final.pdf")] + \
    [(f"20{a}–20{b}", f"/uploads/2023/12/1.4.1-Feedback-Analysis-{a}-{b}.pdf") for a, b in [("22", "23"), ("21", "22"), ("20", "21"), ("19", "20"), ("18", "19")]]
FEEDBACK_ATR = [("Consolidated 2018–2023", "/uploads/2023/11/1.4.1-ATR-consolidated-for-5-years.pdf")] + \
    [(f"20{a}–20{b}", f"/uploads/2023/11/1.4.1-IQAC-ATR-{a}-{b}.pdf") for a, b in [("22", "23"), ("21", "22"), ("20", "21"), ("19", "20"), ("18", "19")]]
FEEDBACK_DEPT_ATR = [("Consolidated 2018–2023", "/uploads/2023/11/1.4-Department-ATR-Consolidated.pdf")] + \
    [(f"20{a}–20{b}", f"/uploads/2023/11/1.4-Dept-ATR-{a}-{b}.pdf") for a, b in [("22", "23"), ("21", "22"), ("20", "21"), ("19", "20"), ("18", "19")]]
# The certificates, cleaned like scans (even white paper, straightened, sharpened, twice the size): src/assets/photos/site
NAAC_CERTS = [("2016 (third cycle): A, CGPA 3.32", "{R}assets/photos/site/naac-certificate-2016.jpg"), ("2007 (second cycle): A", "{R}assets/photos/site/naac-certificate-2007.jpg"),
              ("2000 (first cycle): Three Star", "{R}assets/photos/site/naac-certificate-2000.jpg")]
PEER_TEAM = [("Institutional grade sheet, fourth cycle (2024)", "/uploads/2024/05/Institutional_Grade_Sheet.pdf"),
             ("NAAC peer team visit (video)", "https://drive.google.com/file/d/1g2GxEdXHR-VZeBlErgC6hf5iIfTuDoy5/view")]
IIQA = [("Undertaking (2023)", "/uploads/2023/09/Undertaking.pdf")]
IIQA_MISSING = ["Self declaration", "2(f) and 12(B) certificate", "AISHE certificate", "Affiliation certificate"]
# Handbook & Calendar of the last five years. Mobile numbers, home landlines and personal e-mail addresses have been
# removed from these copies with tools/redact_phones.py; the college's own numbers are kept.
ACADEMIC_CALENDARS = [(y, f"/uploads/calendars/handbook-calendar-{y.replace('–', '-')}.pdf") for y in ("2026–27", "2025–26", "2024–25", "2023–24", "2022–23")]
OBE_TEXT = ["Outcome-based education is student-centred: it focuses on what students can do at the end of a course and how well they apply what they have learned.",
    "Clear outcomes are set first; teaching and assessment are designed to meet them.", "Attainment is measured for programme outcomes (PO), programme-specific outcomes (PSO) and course outcomes (CO).",
    "PO attainment combines direct measures (marks mapped to course outcomes) with indirect ones such as an exit survey."]
# The DBT Star College Scheme, as on the old site's page (dbt-star-college-2/) and its PDF of assets (sanction date);
# amount, period and coordinator from the coordinator's profile (faculty_updates_2611.py, Dr. Anju T. R.)
DBT_STAR = {
    "about": "The Star College Scheme of the Department of Biotechnology, Government of India, strengthens undergraduate science: "
             "it encourages critical thinking and hands-on laboratory work, and funds the academic and laboratory infrastructure "
             "of colleges with the potential for excellence.",
    "facts": [("Selected", "September 2021, under the Strengthening component"), ("Sanction", "HRD-11011/27/2021-HRD-DBT|dated 3 September 2021"),
              ("Grant", "₹63 lakh"), ("Period", "2021–2025 (completed)"), ("Programme Coordinator", "Dr. Anju T. R.")],
    "departments": [("Botany", "departments/botany.html"), ("Biotechnology", "departments/biotechnology.html"), ("Chemistry", "departments/chemistry.html"),
                    ("Physics", "departments/physics.html"), ("Mathematics", "departments/mathematics.html")],
    "pdf": ("Assets acquired, 2022–23", "assets/uploads/2026/12/DETAILS-OF-EQUIPMENT-PROCURED-UNDER-DBT-STAR-COLLEGE-SCHEME-DURING-THE-PERIOD-2022.pdf"),
}

# RUSA, on the Facilities page. From the IQAC annual reports 2018–19 and 2021–22 and the Ministry of Education's table of
# RUSA funds released in Kerala (component name). The old site's RUSA page was empty. Coordinator: as told by the
# college (10 December 2026), in the college's words: "Late Dr. Bejoy Thomas, Assistant Professor" (he died in 2026).
RUSA = {
    # Worded so that the justified paragraph has no wide gaps on phones (checked at 360–430 px).
    "about": "Newman College received an infrastructure grant of ₹2 crore under the Rashtriya Uchchatar Shiksha Abhiyan "
             "(RUSA), a centrally sponsored scheme of the Government of India for state higher education. The grant was for "
             "new buildings, the renovation of existing facilities, and books and equipment.",
    "facts": [("Component", "Infrastructure Grants to Colleges"), ("Grant", "₹2 crore"), ("Sanctioned", "2018–19"), ("Status", "Completed"),
              ("Coordinator", "Late Dr. Bejoy Thomas, Assistant Professor, Department of Chemistry")],
    "works": ["An extended administration wing, with the manager's cabin, a guest room, a dining hall and a parlour. It was "
              "blessed on 23\u00a0March 2022 by Mar George Madathikandathil, Bishop of Kothamangalam and Patron of the college.",
              "Granite flooring in the Science Block and on the staircases, and new tiles in some classrooms and in the "
              "administration block."],
    "labs": [("Chemistry", "departments/chemistry.html"), ("Zoology", "departments/zoology.html"), ("Physics", "departments/physics.html"),
             ("Biotechnology", "departments/biotechnology.html")],
}

STRIDE = {
    "title": "An institutional project on the sustainability issues of the Western Ghats region in Idukki district, Kerala",
    "component": "UGC STRIDE Component 1: research capacity building and human resource development",
    "amount": "₹95 lakh, approved on 3 December 2019 (first instalment ₹47.5 lakh, January 2020); a three-year project",
    "coord": "Coordinator: Dr. Jenni K. Alex (since March 2021); earlier Dr. P. A. Jose and Dr. Joe Jacob",
    "objectives": ["Train young teachers, research scholars and students to address policy paralysis through deliberative democracy", "Build a transdisciplinary research culture",
                   "Promote sustainable development and participatory governance in the Western Ghats", "Give high-quality training in modern research techniques and software"],
    "methods": "Community sensitisation, field surveys, ecological, biological and topographical mapping, landslide-prone area and land-use surveys, with 100 selected UG research fellows.",
    "mentors": "Mentoring committee: Dr. G. Gopakumar (chair), Dr. Cyriac Thomas and Prof. Biju Paul (IIM Calcutta). Core committee: Dr. M. V. Krishnakumar, Dr. Xavier Kurian P., Dr. Beena Deepthi Louis, Dr. Bany Joy and Mr. Noble C. Kurian.",
    "timeline": [("2 Sep 2019", "Coordinators appointed"), ("30 Sep 2019", "Project submitted to UGC"), ("27 Nov 2019", "Presentation to the expert committee"),
                 ("3 Dec 2019", "Project approved (₹95 lakh)"), ("21 Jan 2020", "First instalment released"), ("3 Mar 2021", "New coordinator appointed"),
                 ("12 Mar 2021", "Core committee action plan"), ("18 Mar 2021", "Presentation to the mentoring committee chair, Thiruvananthapuram")],
}

# --------------------------------------------------------------------------
# v4.2: standard club descriptions (modelled on how Kerala colleges describe these clubs)
# --------------------------------------------------------------------------
CLUB_STANDARD = {
    "Music Club": ["Brings together students who sing or play an instrument, and gives them a stage at college events.",
                   "Practice sessions, a college choir and band, and music workshops with visiting artists.",
                   "Prepares teams for the university youth festival and inter-collegiate competitions, and celebrates World Music Day."],
    "Dance Club": ["Encourages classical, folk and contemporary dance and helps students build confidence on stage.",
                   "Regular practice sessions and workshops with trained dancers.",
                   "Prepares teams for the university youth festival and performs at college celebrations such as Onam and the arts day."],
    "Debate Club": ["Builds the skills of argument, research and public speaking.",
                    "Regular debates on current affairs, mock parliaments and elocution sessions.",
                    "Prepares students for inter-collegiate debates, elocution and Model United Nations competitions."],
    "Spoken English Club": ["Helps students speak English fluently and confidently for study, interviews and work.",
                            "Conversation circles, presentations, group discussions and mock interviews.",
                            "Works with the Department of English and the Placement Cell on communication training."],
    "Bhoomithrasena Club": ["Part of the Bhoomithrasena programme of the Directorate of Environment and Climate Change, Government of Kerala, which strengthens students' commitment to the environment.",
                            "Encourages students to understand the environmental issues of their locality and act on them: tree planting, a clean and green campus, and waste reduction.",
                            "Seminars, talks, nature camps and field visits, and observance of World Environment Day, Ozone Day and World Water Day."],
    "Road Safety Club": ["Creates awareness of traffic rules, safe driving and responsible road use among students.",
                         "Awareness classes and helmet and seat-belt campaigns with the Motor Vehicles Department, Kerala.",
                         "Observes National Road Safety Month and trains volunteers in first aid and trauma care."],
    "Tourism Club": ["Kerala's Department of Tourism sets up tourism clubs in colleges to make students ambassadors of responsible tourism.",
                     "Study tours, trekking and nature camps that follow the green protocol.",
                     "Identifies and promotes local tourist spots in Idukki district and joins the activities of the District Tourism Promotion Council."],
}

# --------------------------------------------------------------------------
# v4.2: short messages from the Heads of Departments (drafts for each head to approve)
# --------------------------------------------------------------------------
HOD_MESSAGES = {
    "english": "Welcome to the PG and Research Department of English. For six decades we have helped students read closely, write clearly and think critically about literature and culture. With BA (Honours), MA and a PhD programme, and the Indian Journal of Postcolonial Literatures published from the department, we invite you to learn, question and create with us.",
    "malayalam": "The Department of Malayalam welcomes you to the study of our language and its literature. Through the BA (Honours) programme and Malayalam as a common course, we encourage students to read widely, write creatively and value Kerala's cultural heritage, while preparing them for careers in teaching, media, translation and public service.",
    "hindi": "The Department of Hindi introduces students to a language that connects India. Through Hindi as a second language for undergraduates, we build communication skills and an appreciation of Hindi literature, and open paths to careers in translation, official-language work and teaching.",
    "communicative-english": "The Department of Communicative English prepares students to communicate with confidence in a global world. Our programme brings together language, literature, media and professional communication, with practical work in writing, speaking and digital media.",
    "economics": "The Department of Economics, a Research Centre of Mahatma Gandhi University, offers BA (Honours) and MA Economics. We train students to analyse real economic problems with sound theory and data, and we encourage research on questions that matter to Idukki and Kerala, from ecotourism to public policy.",
    "history": "The Department of History helps students understand the past in order to make sense of the present. Through the BA (Honours) programme, field visits and work on local and regional history, we develop careful reading of sources and a sense of responsibility for our heritage.",
    "political-science": "The Department of Political Science introduces students to the ideas of democracy, governance and citizenship. Through the courses we teach across programmes, we encourage informed and responsible participation in public life.",
    "mathematics": "The Department of Mathematics offers BSc (Honours), MSc Mathematics and a PhD as a Research Centre of Mahatma Gandhi University. We aim to build rigorous reasoning and problem-solving, and to show how mathematics shapes science, technology and society. Research in the department covers graph theory and algebraic coding theory.",
    "physics": "The PG and Research Department of Physics, the college's oldest research centre, offers BSc (Honours), MSc and PhD programmes. With research in nanomaterials, photonics, microwave electronics, astrophysics and quantum transport, and an IUCAA Centre for Astronomy Research and Development on campus, we encourage students to learn physics by doing it.",
    "chemistry": "The PG and Research Department of Chemistry offers BSc (Honours), MSc and PhD programmes. In laboratories supported by DST-FIST and KSCSTE, our students and scholars work on biopolymers, clean-energy electrochemistry and nanomaterials. We combine strong fundamentals with hands-on research.",
    "botany": "The Department of Botany offers BSc (Honours) Botany, built on six decades of plant science at Newman. With the herbal and butterfly gardens and DST-FIST supported laboratories, we help students study plant life closely and apply it to health, agriculture and conservation.",
    "zoology": "The Department of Zoology offers BSc (Honours) Zoology. From laboratory work to field studies in the biodiversity-rich Western Ghats, we help students understand animal life and the environment, and prepare them for careers and higher studies in the life sciences.",
    "psychology": "The Department of Psychology offers BSc (Honours) Psychology. We help students understand human behaviour and mental health scientifically and with compassion, through classroom learning, practicals and work in the community.",
    "commerce": "The PG and Research Department of Commerce offers BCom (Honours), MCom Finance and Taxation and a PhD as a Research Centre of Mahatma Gandhi University. We prepare students for careers in finance, taxation, banking and business through strong fundamentals, practical exposure and the department's journal, Trade Wind.",
    "commerce-self-financing": "The Department of Commerce (Self-Financing) offers three BCom (Honours) programmes: Finance and Taxation with Co-operation, Co-operation with Financial Markets, and Logistics Management with Marketing. We combine sound commerce education with practical, industry-oriented skills so that our graduates are ready for work and further study.",
    "physical-education": "The Department of Physical Education promotes fitness, sport and wellbeing for every student. With an indoor stadium, a 4-acre ground for outdoor games and athletics and a weightlifting academy, we train athletes for university and national competitions and encourage every student to stay active.",
}

# --------------------------------------------------------------------------
# v4.2: achievements from the college's Instagram page (instagram.com/newmancollegeofficial)
# (date, slug, title, text, category, instagram post)
# --------------------------------------------------------------------------
INSTA_NEWS = [
    ("2026-03-24", "biic-innovation-leadership-award-2026", "BIIC Institutional Innovation Leadership Award 2026",
     "Newman College, Thodupuzha won the BIIC Institutional Innovation Leadership Award 2026 from Mahatma Gandhi University, recognising its commitment to innovation, research and academic excellence.",
     "achievements", "https://www.instagram.com/newmancollegeofficial/p/DWRil_qj04W/"),
    ("2026-03-02", "kirf-2025-21st-rank", "21st rank in KIRF 2025",
     "Newman College, Thodupuzha secured the 21st rank in the Kerala Institutional Ranking Framework (KIRF) 2025, reflecting its commitment to quality education, academic excellence and holistic growth.",
     "achievements", "https://www.instagram.com/newmancollegeofficial/p/DVYP7JIj0P0/"),
    ("2025-09-15", "excellentia-award-naac-a-plus-plus", "Excellentia Award for NAAC A++",
     "Newman College received the Excellentia Award from Dr. R. Bindu, Minister for Higher Education, Kerala, for securing A++ with a CGPA of 3.71 in the fourth cycle of NAAC accreditation.",
     "achievements", "https://www.instagram.com/newmancollegeofficial/p/DOpvYQRj5m_/"),
]
IG = "https://www.instagram.com/newmancollegeofficial/p/"
# (authors, title, venue, year, dept slug, instagram code, newman authors, date)
INSTA_PUBS = [
    ("Jeena George and co-authors", "AI-enabled gas sensors for breath-based diagnostics: smart mask platforms toward personalized healthcare (review)", "RSC Advances", "2026", "physics", "Df80t8uPIRh", ["Dr. Jeena George"], "2026-11-20"),
    ("Georgekutty K. K. and co-authors", "Do mental health service users reliably report their clinical diagnoses and health histories in epidemiological surveys?", "Epidemiology and Psychiatric Sciences", "2026", "psychology", "Dfqluz0vKM5", ["Dr. Fr. Georgekutty Kochuchakkalackal"], "2026-11-13"),
    ("Anju J. B., Alby Joseph", "Penalized logistic versus additive spline models for predicting academic failure: a repeated nested cross-validation study of discrimination and calibration", "International Journal of Mathematics and Statistics", "2026", "statistics", "Dfql83_PLBH", ["Dr. Anju J. B.", "Ms. Alby Joseph"], "2026-11-13"),
    ("Cincy George, Alex Joseph", "Electrolyte dependence of supercapacitive performance in Sr-rGO/ZnO nanocomposite electrodes: a comparative electrochemical study", "ChemistrySelect (Chemistry Europe)", "2026", "chemistry", "DfglSm5PZvH", ["Dr. Cincy George", "Dr. Alex Joseph"], "2026-11-09"),
    ("Biji M. P.", "Popular article", "Sathyadeepam", "2026", "malayalam", "Deasa3rvGnR", ["Prof. Dr. Sr. Biji M. P."], "2026-10-13"),
    ("Georgekutty K. K. and co-authors", "The interplay between internet addiction and academic procrastination: a gender-based analysis among students", "Psychological Science and Education", "2026", "psychology", "DeHe61qv1bj", ["Dr. Fr. Georgekutty Kochuchakkalackal"], "2026-10-05"),
    ("Cintil Jose Chirayil and co-authors", "Natural exopolysaccharides: introduction, structural classification, and importance as a nanobiomaterial (book chapter)", "Elsevier", "2026", "chemistry", "Dd_Cpc8PvxK", ["Dr. Cintil Jose Chirayil"], "2026-10-02"),
    ("Mariat George and co-authors", "ZnS quantum dots stabilized by plant protein for biomedical applications", "Solid State Sciences (Elsevier)", "2026", "botany", "Dd-cT4avAis", ["Dr. Sr. Mariat George"], "2026-10-02"),
    ("Visakh Narayanan and co-authors", "Knots and non-orientable surfaces in 3-manifolds", "Contemporary Mathematics", "2026", "mathematics", "Dd-cSfJvA60", ["Dr. Visakh Narayanan"], "2026-10-02"),
    ("Souji S. and co-authors", "Avian diversity and distribution in selected urban and semi-urban sites of Thodupuzha, Idukki district, Kerala, India", "", "2026", "zoology", "Dd04b4NSg_3", ["Dr. Souji S."], "2026-09-28"),
    ("Xavier Kurian P.", "Digital village, new tourism (feature article, in Malayalam)", "Deepika (Samiksha)", "2026", "economics", "Dd0ofkQDxhE", ["Dr. Xavier Kurian P."], "2026-09-28"),
    ("Thomas Chacko and co-authors", "Social media use and sleep quality in adolescents and young adults: a systematic review", "International Journal of Versatile Research and Analysis", "2026", "psychology", "DdnfsSxM2_h", ["Mr. Thomas Chacko"], "2026-09-23"),
]

# Faculty whose PhD has been awarded (posts of October 2026)
PHD_AWARDED = {"Mr. Aby Thomas": "Dr. Aby Thomas", "Ms. Ajomy Maria Joseph": "Dr. Ajomy Maria Joseph", "Mr. Ratheesh E. R.": "Dr. Ratheesh E. R.",
               "Dr. Xavier Kurian P.": "Dr. Xavier Kurian P.", "Dr. Joel George": "Dr. Joel George"}  # last two: PhD added to qualifications

# Achievements and events from Instagram (date, slug, title, text, category, instagram code, department slug or "")
INSTA_MORE = [
    ("2026-11-23", "yuva-bharat-phila-quiz-regional-first", "First prize in the Yuva Bharat Phila Quiz (regional level)",
     "Dinesha Mariyam Daniel and Jeslin Teres Bijoe (second-year BA History) won first prize at the Ernakulam regional level of the Yuva Bharat Phila Quiz, a pan-India philatelic quiz of the Department of Posts, on 20 November 2026. The regional round is the first of four stages of the national quiz.", "achievements", "DgG50sgvsof", "history"),
    ("2026-11-21", "district-electoral-quiz-third-prize", "Third prize in the district-level inter-collegiate quiz",
     "Jeslin Teres Bijoe (second-year BA History) won third prize in the district-level inter-collegiate quiz on elections and democracy, held at the Collectorate, Painavu, on 20 November 2026 by the Electoral Literacy Club and SVEEP, Idukki.", "achievements", "Df_WyjrPAWn", "history"),
    ("2026-11-17", "assembly-level-electoral-quiz-prizes", "Second and third prizes in the inter-collegiate quiz, Thodupuzha",
     "Dinesha Mariyam Daniel won second prize and Jeslin Teres Bijoe third prize (both second-year BA History) in the assembly-constituency-level inter-collegiate quiz on elections and democracy, held at the Mini Civil Station, Thodupuzha, on 17 November 2026.", "achievements", "Df2AtrSv1FR", "history"),
    ("2026-11-04", "mgu-weightlifting-men-champions", "Champions of the MG University men's weightlifting championship",
     "The Newman College men's weightlifting team became champions of the MG University Inter-Collegiate Men's Weightlifting Championship, held at Newman College on 29–30 October 2026. Gold medals: Amal Raj Biju (II BCom, 60 kg), Abhiraj Biju (II BA Malayalam, 65 kg), Ashwin Thomas Kolathappillil (I BA Economics, 70 kg), Jobin J. (II BA English, 95 kg), Rafi Naushad (II BA Economics, 110 kg) and Saravanan U. (I BA Economics, above 110 kg).", "achievements", "DfTklohv3Mz", "physical-education"),
    ("2026-11-04", "mgu-weightlifting-women-silver", "Silver medal in the MG University women's weightlifting championship",
     "Aneesha Ajith, first-year MCom, won the silver medal in the 57 kg category at the MG University Inter-Collegiate Weightlifting Championship held at Newman College.", "achievements", "DfTkcVFPyS0", "commerce"),
    ("2026-11-04", "rusa-big-idea-award", "₹2 lakh in the RUSA Big Idea Competition",
     "Dr. Jaiby Cyriac and team were awarded ₹2 lakh for the innovative idea 'Eco-friendly waste biomass derived biopolymer' in Phase 2.0 of the RUSA-funded Big Idea Competition of the MGU Innovation Foundation, Mahatma Gandhi University.", "achievements", "DfTj7c1vZGa", "botany"),
    ("2026-10-28", "phd-aby-thomas", "Dr. Aby Thomas awarded PhD",
     "Dr. Aby Thomas, Assistant Professor in the Department of Commerce, has been awarded the PhD after successfully defending his doctoral thesis.", "achievements", "DfCY-GCPk5g", "commerce"),
    ("2026-10-27", "state-roller-skating-silver", "Four silver medals at the Kerala State Roller Skating Championship",
     "Anjala Parveen Nizar, first-year BA English, won four silver medals at the Kerala State Roller Skating Championship at Perumbavoor (500 m rink, 1 lap road, 10K elimination rink and 5K point-to-point rink) and has been selected for the National Roller Skating Championship.", "achievements", "De_KbidP39J", "english"),
    ("2026-10-27", "kscste-pdf-technical-reviewer", "Dr. Anju T. R. named technical reviewer for KSCSTE",
     "Dr. Anju T. R., Head of the Department of Biotechnology, has been recognised as a technical reviewer for the KSCSTE Post-Doctoral Fellowship Programme 2026.", "achievements", "De_H8XoPR6u", "biotechnology"),
    ("2026-10-26", "state-junior-softball-gold", "Gold medal in the Kerala State Junior Softball Championship",
     "Rishil Krishna V. S., first-year BA History, was a member of the Thrissur team that won the gold medal at the Kerala State Junior Softball Championship at Kodungallur, 19–21 October 2026.", "achievements", "De9hrucvp73", "history"),
    ("2026-10-22", "phd-ajomy-maria-joseph", "Dr. Ajomy Maria Joseph awarded PhD",
     "Dr. Ajomy Maria Joseph, Assistant Professor in the Department of English, has been awarded the PhD after successfully defending her doctoral thesis.", "achievements", "DeyrBPWP2Qm", "english"),
    ("2026-10-17", "new-man-and-society-release", "New issue of New Man & Society released",
     "The college journal New Man & Society released its new issue. Dr. M. V. Krishnakumar is Director of the Publication Division and Dr. Cintil Jose Chirayil was the special volume editor.", "research", "DelGlcZv1mD", "history"),
    ("2026-10-08", "biju-peter-30-years", "Prof. Biju Peter completes 30 years of service",
     "Prof. Biju Peter, Vice-Principal and Head of the Department of Chemistry, completes three decades of service as a college teacher.", "news", "DeOJM-5sACN", "chemistry"),
    ("2026-09-29", "national-taekwondo-referee", "Selected as a national referee in taekwondo",
     "Arshid S., second-year BSc Physics, has been selected as a national referee for the National Junior and Sub-Junior Taekwondo Championship at Indore, Madhya Pradesh.", "achievements", "Dd4MKgOz98v", "physics"),
    ("2026-09-28", "speech-competition-second-prize", "Second prize in the district-level speech competition",
     "Akshaya Aji, second-year BSc Chemistry (Honours), won second prize and ₹3,000 in the inter-collegiate district-level speech competition against drug abuse, held by the Excise and Higher Education Departments at Government College, Kattappana, on 24 September 2026.", "achievements", "Dd08uoOPEkh", "chemistry"),
    ("2026-09-26", "mgu-baseball-third", "Third place in the MG University baseball championship",
     "Newman College secured third place in the MG University Inter-Collegiate Baseball Championship at S.B. College, Changanassery.", "achievements", "Ddvpo6ES-zC", "physical-education"),
    ("2026-09-24", "debate-third-prize-kolenchery", "Third prize in the inter-collegiate debate, Kolenchery",
     "Gopika Gopan (II BSc Psychology) and Akshaya Aji (II BSc Chemistry) won third prize and ₹4,000 in the inter-collegiate debate competition 2026 of the St. Peter's College Alumni and Superannuated Staff Association, Kolenchery.", "achievements", "Ddq-PrwP7mI", "psychology"),
    ("2026-09-24", "alumna-lpst-appointment", "Alumna appointed as a primary school teacher",
     "Maria Joe (BSc Mathematics, 2023–2026 batch) has been appointed LPST teacher at Government L.P. School, Marangoli, Kottayam.", "achievements", "DdqLkn1vUcW", "mathematics"),
    ("2026-09-23", "biodiversity-congress-first-prize", "First prize at the District Students' Biodiversity Congress",
     "Arshid S. and Emmanuel Cherian (second-year BSc Physics) won first prize in the project presentation competition (college category) of the Kerala State Biodiversity Board at the 19th District-Level Students' Biodiversity Congress, St. Sebastian's H.S., Thodupuzha, on 19 September 2026.", "achievements", "DdogOE5Pk2g", "physics"),
    # recent events
    ("2026-11-24", "desafio-3-commerce-fest", "Desafio 3.0 commerce fest",
     "Desafio 3.0, the commerce fest, brought football, e-football, chess and carrom tournaments, a photography contest, a stock-market game and a treasure hunt to the campus.", "events", "DgJdiTkP5Ci", "commerce"),
    ("2026-11-24", "merit-day-2026", "Merit Day 2026", "Merit Day 2026, the college's celebration of excellence, honoured students for their achievements.", "events", "DgHy7VLvySq", ""),
    ("2026-11-23", "minister-alumnus-sunny-joseph", "Alumnus and Minister Adv. Sunny Joseph at Newman",
     "Hon. Minister of Electricity, Keralam, Adv. Sunny Joseph, an alumnus of Newman College, spoke to students on campus.", "events", "DgHroVLPsNY", ""),
    ("2026-11-24", "womens-cell-invited-talk", "Women's Cell invited talk: your menstrual cycle is your superpower",
     "The Women's Cell organised an invited talk on menstrual health on 24 November 2026.", "events", "DgIH7PsvRA_", ""),
    ("2026-11-09", "speak-for-india-block-level", "Speak for India Kerala Edition: block-level round",
     "Newman College hosted a block-level round of the Speak for India Kerala Edition speaking competition.", "events", "Dfha6t_n7bO", ""),
    ("2026-10-30", "koode-social-outreach", "KOODE social outreach programme",
     "The Research & PG Department of Commerce held KOODE, a social outreach programme, at Government HSS, Mullaringadu, on 29 October 2026.", "events", "DfH1UaRI9ax", "commerce"),
    ("2026-10-24", "nesff-inter-school-commerce-fest", "NESFF inter-school commerce fest",
     "The Newman Self Financing Forum (NESFF) held an inter-school commerce fest with a commerce quiz.", "events", "De3GB8MPFq8", "commerce-self-financing"),
    ("2026-10-14", "hindi-folk-dance-competition", "Hindi folk dance competition", "Students took part in a Hindi folk dance competition.", "events", "DeeSP4vvQv0", "hindi"),
    ("2026-10-09", "feast-st-john-henry-newman", "Feast of St. John Henry Newman", "Festal greetings on the feast of St. John Henry Newman, heavenly patron of the college (9 October).", "news", "DeQX1jYvkHw", ""),
]


# Teachers who appear on college posts but are not in the faculty lists of the current website
NEW_FACULTY = [
    ("physics", {"name": "Dr. Jeena George", "desig": "Assistant Professor", "qual": "MSc, PhD", "photo": "", "email": "", "head": False}, "dr-jeena-george"),
]

# Kind of each achievement: institutional, faculty, students, sports, alumni
ACH_KIND = {
    "yuva-bharat-phila-quiz-regional-first": "students", "district-electoral-quiz-third-prize": "students", "assembly-level-electoral-quiz-prizes": "students",
    "mgu-weightlifting-men-champions": "sports", "mgu-weightlifting-women-silver": "sports", "rusa-big-idea-award": "faculty", "phd-aby-thomas": "faculty",
    "state-roller-skating-silver": "sports", "kscste-pdf-technical-reviewer": "faculty", "state-junior-softball-gold": "sports", "phd-ajomy-maria-joseph": "faculty",
    "new-man-and-society-release": "faculty", "biju-peter-30-years": "faculty", "national-taekwondo-referee": "sports", "speech-competition-second-prize": "students",
    "mgu-baseball-third": "sports", "debate-third-prize-kolenchery": "students", "alumna-lpst-appointment": "alumni", "biodiversity-congress-first-prize": "students",
}
# Achievements from the News and Events of the current website (slug, kind, department, short text)
WEB_ACH = {
    "congratualtions-to-patent-publication": ("faculty", "zoology", "A patent by Dr. Souji S. of the Department of Zoology was published."),
    "congratulations-for-patent-publication": ("faculty", "zoology", "A patent by Dr. Souji S. of the Department of Zoology was published."),
    "congratulations-to-dr-sr-mariat-george-for-securing-patent": ("faculty", "botany", "A patent by Dr. Sr. Mariat George of the Department of Botany & Biotechnology was published."),
    "economics-department-elevated-as-research-centre": ("institutional", "economics", "The Department of Economics became a Research Centre of Mahatma Gandhi University."),
    "newman-college-excels-in-kirf-ranking": ("institutional", "", "Newman College secured the 21st rank in the Kerala Institutional Ranking Framework (KIRF) 2025."),
    "congratulations-to-placement-achieviers": ("students", "", "Students placed through the Placement Cell."),
    "congratulations-to-the-cm-prathibha-scholarship-winners": ("students", "", "Students won the Chief Minister's Prathibha Scholarship."),
}
# Awards and roles to add to teachers' profiles (name, field, text)
FAC_UPDATES = [
    ("Dr. Aby Thomas", "awards", "Awarded the PhD (thesis defended in October 2026)."),
    ("Dr. Ajomy Maria Joseph", "awards", "Awarded the PhD (thesis defended in October 2026)."),
    ("Dr. Jaiby Cyriac", "awards", "₹2 lakh in Phase 2.0 of the RUSA-funded Big Idea Competition of the MGU Innovation Foundation (2026), with her team, for the idea 'Eco-friendly waste biomass derived biopolymer'."),
    ("Dr. Anju T. R.", "roles", "Technical reviewer, KSCSTE Post-Doctoral Fellowship Programme (2026)."),
    ("Mr. Biju Peter", "awards", "Completed 30 years of service as a college teacher (2026)."),
    ("Dr. Krishnakumar M. V.", "roles", "Director, Publication Division, and Executive Editor of New Man & Society."),
    ("Dr. Cintil Jose Chirayil", "roles", "Special volume editor, New Man & Society (2026)."),
    ("Dr. Sr. Mariat George", "awards", "Patent published (February 2026)."),
]

# Newman teachers who are research guides at research centres of other colleges
EXTERNAL_GUIDES = [
    ("Dr. M. V. Krishnakumar", "history", "History", "Research Centre, Union Christian College, Aluva (Mahatma Gandhi University)", [], "4 registered PhD candidates"),
    ("Dr. Anju T. R.", "biotechnology", "Biotechnology", "Research Centre in Biosciences, MES College, Marampally (Mahatma Gandhi University)",
     ["Sindhu Rachel Joy", "Livina Lazar", "Resiya Karim", "Rahimol Ramesh"], "4 part-time scholars, registered March 2023"),
]

# NCC band (user-stated: women's and men's band teams performed in Delhi for Republic Day 2025 and 2026; details from The Hindu and PIB-based reports)
NCC_BAND = {
    "intro": "The NCC music band of Newman College was formed in 2016, when Rejina Joseph, former head of the Department of Physics, provided the instruments. The college now has a women's band team and a men's band team, and both have performed in New Delhi at the Republic Day celebrations of 2025 and 2026.",
    "events": [
        ("2025-01-26", "Women's band: Republic Day 2025, New Delhi", "The Senior Wing (girls') band performed in New Delhi for Republic Day 2025, the first all-girls NCC band from Kerala to be selected. It was one of only four NCC bands chosen from across the country, and the only one from Kerala. Capt. Prageesh C. Mathew led 2 Senior Division and 28 Senior Wing cadets at the Republic Day Camp."),
        ("2026-01-15", "Men's band: Republic Day 2026, New Delhi", "The Senior Division (boys') band, the first Senior Division NCC band in India at the Republic Day Camp, won the Best Band Trainer and Best Band Leader awards at RDC 2026. On 15 January 2026 it gave a band display for the Chief Minister of Delhi, Rekha Gupta, when she visited the camp."),
    ],
}

# Research scholars whose guide is known (user-stated or from guide profiles)
SCHOLAR_ADD = [
    ("mathematics", {"name": "Mohammed Sinan C. C.", "topic": "Locally repairable codes and batch codes, using ideas from groups and rings", "year": "2026", "guide": "Dr. Fr. Eldho K. Thomas", "disc": "Mathematics", "centre": "Newman College"}),
]
SCHOLAR_GUIDE = {}
DISCIPLINE = {"english": "English", "economics": "Economics", "history": "History", "mathematics": "Mathematics", "physics": "Physics",
              "chemistry": "Chemistry", "botany": "Botany", "biotechnology": "Biotechnology", "statistics": "Statistics", "zoology": "Zoology", "commerce": "Commerce"}

# Photos for clubs and units (from @newman_ncc and @newman_nss on Instagram, and the college website)
CLUB_PHOTOS = {
    "ncc": [
        ("assets/photos/clubs/ncc-band-officers", "The Newman NCC band with senior Army officers at the 78th Independence Day cultural programme, August 2024", "https://www.instagram.com/p/C--pmMiyB9v/"),
        ("assets/photos/clubs/ncc-award-trophy", "Receiving the Best Institution Award of the Kerala & Lakshadweep NCC Directorate, February 2025", "https://www.instagram.com/p/DFyAXnJTGlm/"),
        ("assets/photos/clubs/ncc-award-group", "Cadets with ADG Maj. Gen. Ramesh Shanmugam after the Best Institution Award, February 2025", "https://www.instagram.com/p/DFyAXnJTGlm/"),
        ("assets/photos/clubs/ncc-rdc2026-band-trophy", "Band cadets with their trophy at the Kerala & Lakshadweep block, Republic Day Camp 2026", "https://www.instagram.com/p/DUFyzz3iVnd/"),
    ],
    "nss": [
        ("assets/photos/clubs/nss-camp-2025-group", "Volunteers at the seven-day NSS camp “Yathrikam 2025”, Purappuzha", "https://www.instagram.com/p/DOugSyXkc50/"),
        ("assets/photos/clubs/nss-camp-2025-excise", "Camp volunteers with officers of the Kerala Excise Department, September 2025", "https://www.instagram.com/p/DOugSyXkc50/"),
    ],
    "music-club": [
        ("U:2023/11/DSC04296-2-1-1024x683.jpg", "Music Club members on stage", ""),
        ("U:2023/11/DSC04224-2-1024x683.jpg", "A Music Club performance", ""),
    ],
    "quiz-club": [
        ("U:2023/11/WhatsApp-Image-2023-10-28-at-22.52.02_397c593e-1024x768.jpg", "Prize distribution at a Quiz Club event", ""),
        ("U:2023/11/WhatsApp-Image-2023-10-28-at-22.52.01_30ebc21c-1024x768.jpg", "A Quiz Club event in the college hall", ""),
    ],
}
SOCIAL = {"ncc": "https://www.instagram.com/newman_ncc/", "nss": "https://www.instagram.com/newman_nss/"}

# News from @newman_ncc (posts checked by opening them)
NCC_NEWS = [
    ("2026-02-24", "RDC 2026: awards for the band", "The 2025–26 batch was the first Senior Division NCC band in India at the Republic Day Camp. Awards: Best Band Trainer and Best Band Leader at RDC 2026, the Education Minister's Award for the best band contingent, Best Band Contingent Stick Orderly, the Best Cadet Award of the GOC, Kerala & Karnataka Sub Area, and a gold medal in the TSC service shooting competition. From the batch, 25 cadets attended RDC, 4 attended TSC and 3 attended both."),
    ("2026-01-22", "Thirty Newman participants at RDC 2026", "Capt. Prageesh C. Mathew and the Newman cadets took part in the Republic Day Camp 2026 in New Delhi."),
    ("2025-08-15", "First place in the Independence Day Rally", "The NCC unit won first place in the Independence Day Rally 2025 organised by Thodupuzha Municipality and the Merchants' Association."),
    ("2025-02-07", "Best Institution Award, third time", "Newman NCC won the Best Institution Award of the Kerala & Lakshadweep Directorate for the third time, with 249 points. Principal Prof. Dr. Jenni K. Alex, ANO Capt. Prageesh C. Mathew, S/UO Adarsh S. and U/O Radhika M. R. received the trophy in the presence of Sports Minister V. Abdurahiman, ADG Maj. Gen. Ramesh Shanmugam and Col. Prashant Nair, SM, VSM, CO of 18 (K) Battalion."),
    ("2025-01-27", "PM's Rally and the Idea & Innovation Competition", "U/O Aidan Kurian completed the Special National Integration Camp in Delhi with RDC 2025 and took part in the PM's Rally; Cpl. Melbin Varkey took part in the RDC Idea & Innovation Competition 2025."),
    ("2025-01-26", "RDC 2025 in New Delhi", "ANO Capt. Prageesh C. Mathew, 2 Senior Division and 28 Senior Wing cadets took part in the Republic Day Camp 2025 at the DG NCC camp, Delhi Cantonment."),
]
NCC_BEST_CADETS = [("2025–26", "J/UO Aravind Rajesh", "took part in TSC (H&H) and the RDC band"), ("2024–25", "S/UO Adarsh S.", "took part in the Republic Day Camp")]

# News from @newman_nss (NSS Units 29 A and B)
NSS_NEWS = [
    ("2026-11-05", "Vayovandanam and a visit to Snehalayam", "Volunteers spent a day with the residents of Snehalayam Old Age Home through Vayovandanam, an NSS initiative for the elderly."),
    ("2026-10-15", "Campus cleaning", "Volunteers cleaned the campus."),
    ("2026-10-08", "Nature Camp 2026", "A three-day nature camp with the Kerala Forest & Wildlife Department."),
    ("2026-09-26", "NSS Day", "The unit marked NSS Day with its volunteers."),
    ("2026-08-22", "NSS Camp 2026", "The annual seven-day camp: service, teamwork and community work."),
    ("2026-07-17", "The Honesty Shop", "A self-service shop on campus that runs on trust, promoting integrity and self-discipline."),
    ("2026-06-23", "Eye care campaign", "An eye care awareness campaign."),
    ("2026-06-21", "Environment and Yoga Days", "World Environment Day and International Yoga Day 2026 programmes."),
    ("2025-10-18", "Selected for the South Zone Pre-RD Camp", "Vishnu Shaji (second-year BCom) was selected to represent Kerala at the South Zone Pre-Republic Day Camp from MG University."),
    ("2025-09-04", "Yathrikam 2025: seven-day camp at Purappuzha", "Six nights and seven days of service at Purappuzha, with sessions by the Kerala Excise Department."),
    ("2025-07-07", "Van Mahotsav at Thommankuthu", "Tree planting at Thommankuthu with the Youth Hostels Association and the Forest Department."),
    ("2025-07-05", "Anti-drug quiz", "Volunteers took part in an anti-drug quiz organised by the Thodupuzha Excise Office, and planted trees on the campus."),
]

# Order of teachers on each department's 'Members of Faculty' page of the current website (checked 25 November 2026)
OFFICIAL_FACULTY_ORDER = {
 "english": [
  "Dr. Princy Jacob",
  "Dr. Jerome K Jose",
  "Ms. Ajomy Maria Joseph",
  "Dr. George Sebastian",
  "Ms. Bindu Joseph",
  "Dr. Sr. Leena P Kuriakose",
  "Fr. Benson N Antony",
  "Dr. Teena Tomson",
  "Dr. Meera Mathews"
 ],
 "malayalam": [
  "Dr. Sr. Bincy C J",
  "Prof. Dr. Sr. Biji M P",
  "Dr. Annie Thomas",
  "Dr. Afina Mary Saju",
  "Ms. Sibi Mohanan"
 ],
 "hindi": [
  "Dr. Neerada Maria Kurian",
  "Ms. Thara Benny"
 ],
 "communicative-english": [
  "Ms. Romy Thomas",
  "Ms Liss Dominic"
 ],
 "economics": [
  "Prof. Dr. Jenni K. Alex",
  "Dr. Xavier Kurian P",
  "Ms. Deepa Abraham",
  "Ms. Rosemary Varghese",
  "Ms. Sandhya Mol V.S."
 ],
 "history": [
  "Dr. Krishnakumar M.V",
  "Mr. Joby Thomas"
 ],
 "political-science": [
  "Mr. Tony George"
 ],
 "mathematics": [
  "Dr. Sona Jose",
  "Ms. Dary John",
  "Dr. Fr. Eldho K Thomas",
  "Mr. Mohammed Sinan C C",
  "Dr. Anju J.B.",
  "Dr. Visakh Narayanan",
  "Ms. Amrutha Venugopal",
  "Ms. Alby Joseph"
 ],
 "physics": [
  "Mr. Noble C. Kurian",
  "Dr. Beena Mary John",
  "Dr. Indu Sebastian",
  "Dr. Sr. Simi N. J.",
  "Dr. Subin Jose",
  "Dr. Jeen Maria Mathews"
 ],
 "chemistry": [
  "Mr. Biju Peter",
  "Ms. Sona John",
  "Dr. Cincy George",
  "Dr. Alex Joseph",
  "Dr. Cintil Jose Chirayil",
  "Dr. Jithin Joy",
  "Dr. Anu Mary Joseph",
  "Dr. Robina Antony"
 ],
 "botany": [
  "Dr. Jaiby Cyriac",
  "Dr. Anju T. R.",
  "Dr. Sr. Mariat George",
  "Ms. Devika Vijayan",
  "Dr. Bijosh M. G."
 ],
 "zoology": [
  "Ms. Jisha Jacob",
  "Dr. Bany Joy",
  "Dr. SOUJI S"
 ],
 "psychology": [
  "Dr. Fr. Georgekutty Kochuchakkalackal",
  "Dr. Sr. Cinjumol Thomas"
 ],
 "commerce": [
  "Captain Prageesh C. Mathew",
  "Dr. Divya James",
  "Dr. Beena Deepthi Louis",
  "Mr. Aby Thomas",
  "Dr. Joel George",
  "Dr. Boney Bose",
  "Ms. Fiona Benny"
 ],
 "commerce-self-financing": [
  "Ms. Sobha Thomas",
  "Mr. Sachin Jacob",
  "Ms. Rintu Jose",
  "Ms. Lakshmi Suresh",
  "Ms. Maria Mathews",
  "Ms. Romy Thomas",
  "Ms Sona Liz Mathews",
  "Ms Liss Dominic",
  "Ms Renjitha K. R."
 ],
 "physical-education": [
  "Mr. Abin Wilson",
  "Dr. Alphonsia N. A."
 ]
}

# Succession list, from the college Handbook & Calendar 2024–25 (pp. 144–145). True = marked "expired" (deceased) in the Handbook.
SUCCESSION_SOURCE = ("Handbook & Calendar 2024–25, Succession List", "/uploads/2024/11/E_CALENDAR_Calender-2024-New-2.pdf")
SUCCESSION = {
    "principals": [
        ("Rev. Dr. Theobald CMI", "1964 – 1966", True), ("Rev. Fr. Paul Tharaniyil", "1966 – 1967", True), ("Rev. Msgr. Mathew Palamattam", "1967 – 1970", True),
        ("Prof. U. V. John", "1970 – 1988", True), ("Prof. T. S. Chacko", "1988 – 1994", True), ("Prof. M. C. John", "1994 – 1998", False),
        ("Prof. T. Ousepachan", "1998 – 2000", False), ("Prof. K. A. Aprem", "2000 – 2001", False), ("Prof. M. J. John", "2001 – 2003", False),
        ("Rev. Fr. Paul Nedumpurath", "2003 – 2008", False), ("Dr. T. M. Joseph", "2008 – 2016", True), ("Dr. Fr. Vincent Joseph Nedungattu", "2016 – 2019", False),
        ("Dr. Thomson Joseph", "2019 – 2022", False), ("Dr. Bijimol Thomas", "2022 – 2024", False), ("Prof. Dr. Jenni K. Alex", "2024 – present", False),
    ],
    "vice-principals": [
        ("Rev. Fr. Paul Tharaniyil", "1965 – 1966, 1967 – 1977", True), ("Rev. Fr. Thomas Thudianplackal", "1977 – 1979", True), ("Rev. Fr. Cyriac Thazhatheveettil", "1979 – 1983", True),
        ("Prof. T. S. Chacko", "1983 – 1985", True), ("Prof. P. V. Joseph", "1985 – 1988", True), ("Prof. P. J. Mathew", "1988 – 1991", False),
        ("Prof. M. C. John", "1991 – 1994", False), ("Dr. K. U. Joseph", "1994 – 1998", True), ("Prof. K. A. Aprem", "1998 – 2000", False),
        ("Rev. Fr. Paul Nedumpurath", "2000 – 2003", False), ("Prof. Ittera Chacko", "2003 – 2005", False), ("Prof. Jojo Joseph", "2005 – 2008", False),
        ("Prof. Jose Varghese", "2008 – 2010", False), ("Dr. K. J. John", "2010 – 2016", False), ("Dr. Fr. Raju Jacob Pichalakkattu", "2016 – 2022", False),
        ("Prof. Dr. Saju Abraham", "2022 – May 2026", False), ("Mr. Biju Peter", "2024 – present", False), ("Capt. Prageesh C. Mathew", "June 2026 – present", False),
    ],
    "bursars": [
        ("Rev. Fr. Thomas Peechatt", "1964 – 1966", True), ("Rev. Fr. Paul Kodamullil", "1966 – 1968", False), ("Rev. Fr. Paul Tharaniyil", "1968 – 1974", True),
        ("Rev. Fr. Thomas Thudianplackal", "1974 – 1977", True), ("Rev. Fr. George Chathamkott", "1977 – 1978", True), ("Rev. Fr. John Kallarackal", "1978, 1990 – 1991", False),
        ("Rev. Fr. George Monippilly", "1978 – 1984", True), ("Rev. Fr. Mathew Vadakekara", "1984 – 1988", True), ("Rev. Fr. Paul Nedumpurath", "1988 – 1990, 1994 – 2003", False),
        ("Rev. Fr. Joseph Kadukanmakal", "1991 – 1994", False), ("Rev. Fr. Jose Vengooran", "2003 – 2006", False), ("Rev. Fr. Sotter Peringarappillil", "2006 – 2008", False),
        ("Rev. Dr. Manuel Pichalakkatt", "2008 – 2013", False), ("Rev. Fr. Francis Kannadan", "2013 – 2016", False), ("Rev. Fr. Thomas Poovathumkal", "2016 – 2019", False),
        ("Rev. Fr. Paul Karakombil", "2019 – 2022", False), ("Rev. Fr. Benson N. Antony", "2022 – present", False),
    ],
    "patrons": [("Mar Mathew Pothanamuzhy", "1964 – 1977", True), ("Mar George Punnakkottil", "1977 – 2013", False), ("Mar George Madathikandathil", "2013 – present", False)],
    "managers": [
        ("Rev. Msgr. Kuriakose Nambiaparambil", "1964", True), ("Rev. Msgr. Mathew Vellankal", "1964 – 1977", False), ("Rev. Msgr. Cherian Veranany", "1977 – 1983", True),
        ("Rev. Msgr. George Edathotty", "1983 – 1994", True), ("Rev. Msgr. Thomas Malekudy", "1994 – 2012", False), ("Rev. Msgr. Francis Alappatt", "2012 – 2015", False),
        ("Rev. Msgr. George Oliapuram", "2015 – 2017", False), ("Rev. Msgr. Dr. Cherian Kanjirakompil", "2017 – 2021", False), ("V. Rev. Msgr. Dr. Pius Malekkandathil", "2021 – present", False),
    ],
    "secretaries": [
        ("Rev. Dr. John Vallamattom", "1964 – 1979, 1987 – 1997", True), ("Rev. Fr. Joseph Nambiaparambil", "1979 – 1981", False), ("Rev. Fr. George Kunnamkott", "1982 – 1987", True),
        ("Rev. Fr. Joseph Puthenkulam", "1997 – 2005", True), ("Rev. Fr. Kuriakose Kodakallil", "2005 – 2015", False), ("Rev. Dr. George Thanathuparambil", "2015 – 2020", False),
        ("Rev. Dr. Paul Nedumpuram", "2020 – 2023", False), ("Rev. Dr. Paul Parathazham", "2023 – present", False),
    ],
}
# Former faculty added on request (25 November 2026)
FORMER_ADD = {"chemistry": ["Dr. Bejoy Thomas †"], "botany": ["Prof. Dr. Saju Abraham"], "physical-education": ["Dr. Thomson Joseph"]}
FORMER_GROUPS = {}   # Statistics, once listed within Mathematics, is a department of its own (12 December 2026)
RETIRED_ADD = {"Botany": ["Prof. Dr. Saju Abraham"], "Physical Education": ["Dr. Thomson Joseph"], "Statistics": ["Prof. Dr. Jane A. Luke", "Dr. K. J. John"]}

# ---------------------------------------------------------------- University rank holders
# From the college's posters: "M.G. University Rank Holders (2023–26 batch)" (news, 10 June 2026) and
# "M.G. University 2024–2026 PG Ranks Holders" (news, 31 July 2026). Earlier years from department pages.
# (level, year of the examination, rank, name, programme, department slug, score)
# 2026: the college's rank-holder posters. 2009–2024: "Facets of History", Handbook & Calendar 2024–25, pp. 135–144.
RANK_HOLDERS = [
    ("UG", "2026", 2, "Anjaly Krishna", "BSc Botany", "botany", "CCPA 8.89"),
    ("UG", "2026", 4, "Krishnapriya Biju", "BSc Botany", "botany", "CCPA 8.25"),
    ("UG", "2026", 4, "Divya Sasi", "BSc Mathematics", "mathematics", "CCPA 9.37"),
    ("UG", "2026", 4, "Hannamol Sabu", "BSc Physics", "physics", "CCPA 9.36"),
    ("UG", "2026", 5, "Akshara Rajan", "BSc Botany", "botany", "CCPA 8.06"),
    ("UG", "2026", 5, "Anand S. Chundattu", "BCom Computer Applications", "commerce-self-financing", "CCPA 7.89"),
    ("UG", "2026", 6, "Devika Sasi", "BSc Mathematics", "mathematics", "CCPA 9.32"),
    ("UG", "2026", 6, "Mariya Abraham", "BA English Language and Literature", "english", "CCPA 8.78"),
    ("UG", "2026", 6, "Amrutha Biju", "BSc Mathematics", "mathematics", "CCPA 9.32"),
    ("UG", "2026", 7, "Devika Pavitran", "BSc Botany", "botany", "CCPA 7.88"),
    ("UG", "2026", 7, "Devika Santhosh", "BA Malayalam Language and Literature", "malayalam", "CCPA 8.62"),
    ("UG", "2026", 8, "Abhijith P. K.", "BSc Botany", "botany", "CCPA 7.82"),
    ("UG", "2026", 9, "Asha Vincent", "BSc Botany", "botany", "CCPA 7.79"),
    ("UG", "2026", 9, "Krupa Joseph", "BA History", "history", "CCPA 8.49"),
    ("UG", "2026", 10, "Bismi Naushad", "BA Economics", "economics", "CCPA 9.17"),
    ("UG", "2026", 10, "Asna Fathima Kabeer", "BSc Botany", "botany", "CCPA 7.76"),
    ("UG", "2026", 10, "Rose Mary N. Antony", "BSc Mathematics", "mathematics", "CCPA 9.25"),
    ("UG", "2026", 10, "T. M. Sofia", "BA Malayalam Language and Literature", "malayalam", "CCPA 8.29"),
    ("UG", "2026", 10, "Nandhakishore J.", "BCom Computer Applications", "commerce-self-financing", "CCPA 7.49"),
    ("PG", "2026", 1, "Pranav S. Narayan", "MSc Physics", "physics", "CGPA 4.71"),
    ("PG", "2026", 1, "Asna Navas", "MSc Chemistry", "chemistry", "CGPA 4.55"),
    ("PG", "2026", 2, "Maria Joju", "MSc Mathematics", "mathematics", "CGPA 4.81"),
    ("PG", "2026", 3, "Emil Elizabeth Sunny", "MA English", "english", "CGPA 4.17"),
    ("PG", "2026", 4, "Athira Baiju", "MA Economics", "economics", "CGPA 4.29"),
    ("PG", "2026", 5, "Karthik K. Murali", "MSc Chemistry", "chemistry", "CGPA 4.26"),
    ("PG", "2026", 9, "Bismi Basheer", "MSc Chemistry", "chemistry", "CGPA 4.21"),
    ("PG", "2026", 10, "Rose Baby", "MSc Mathematics", "mathematics", "CGPA 4.32"),
    # Handbook & Calendar 2024–25, "Facets of History"
    ("PG", "2024", 1, "Angel Mary Soy", "MA Economics", "economics", ""),
    ("PG", "2024", 1, "Krishnedu A.", "MSc Physics", "physics", ""),
    ("UG", "2024", 1, "Arya P. K.", "BCom Co-operation", "commerce-self-financing", ""),
    ("UG", "2024", 2, "Ameena K. S.", "BSc Zoology", "zoology", ""),
    ("UG", "2024", 2, "Nandana Rajesh", "BSc Botany", "botany", ""),
    ("UG", "2024", 3, "Krishna T. K.", "BSc Botany", "botany", ""),
    ("UG", "2024", 3, "Sajna Salim", "BSc Psychology", "psychology", ""),
    ("UG", "2024", 4, "Asna Navas", "BSc Chemistry", "chemistry", ""),
    ("UG", "2024", 5, "Pranav S. Narayan", "BSc Physics", "physics", ""),
    ("UG", "2023", 1, "Anjana John", "BCom Co-operation", "commerce-self-financing", ""),
    ("UG", "2023", 2, "Vyshnavi Shaji", "BSc Botany", "botany", ""),
    ("UG", "2023", 3, "Sheethal Sugathan", "BSc Botany", "botany", ""),
    ("UG", "2023", 5, "Anjana P. S.", "BSc Botany", "botany", ""),
    ("PG", "2022", 1, "Aleena Raju", "MSc Physics", "physics", ""),
    ("PG", "2022", 3, "Ammu V. Shaji", "MA Economics", "economics", ""),
    ("PG", "2022", 5, "Arya S.", "MSc Mathematics", "mathematics", ""),
    ("PG", "2022", 5, "Aneena Binoy", "MSc Physics", "physics", ""),
    ("PG", "2022", 5, "Don P. Thankachan *", "MA Economics", "economics", ""),
    ("PG", "2022", 8, "Anjaly P. Ashokan *", "MA Economics", "economics", ""),
    ("UG", "2022", 1, "Aparna Anil", "BSc Botany", "botany", ""),
    ("UG", "2022", 2, "Varsha Benny", "BSc Botany", "botany", ""),
    ("UG", "2022", 3, "Hari Vijay", "BSc Botany", "botany", ""),
    ("UG", "2022", 4, "Ashmi Shyjan", "BSc Botany", "botany", ""),
    ("UG", "2022", 4, "Karthika Vijayan", "BSc Botany", "botany", ""),
    ("UG", "2022", 5, "Saranya Ravindran", "BSc Botany", "botany", ""),
    ("UG", "2022", 6, "Angel Mary Soy *", "BA Economics", "economics", ""),
    ("PG", "2021", 1, "Minziya K. S.", "MA Economics", "economics", ""),
    ("PG", "2020", 2, "Neenu Jose", "MSc Mathematics", "mathematics", ""),   # 2020, confirmed 28 November 2026
    ("PG", "2021", 2, "Bismi Nizar", "MA English", "english", ""),
    ("PG", "2021", 4, "Nimmy Ojus", "MCom", "commerce", ""),
    ("PG", "2021", 4, "Gopika R.", "MSc Physics", "physics", ""),
    ("PG", "2021", 5, "Dinta Baby", "MCom", "commerce", ""),
    ("UG", "2021", 1, "Adheena Shiji", "BSc Botany", "botany", ""),
    ("UG", "2021", 2, "K. R. Poornima", "BSc Botany", "botany", ""),
    ("UG", "2021", 2, "Aleena John", "BCom Computer Applications", "commerce-self-financing", ""),
    ("UG", "2021", 2, "Aiswaria Babu", "BCom Finance and Taxation", "commerce", ""),
    ("UG", "2021", 3, "Elseena Thomas", "BSc Botany", "botany", ""),
    ("UG", "2021", 3, "Kavya Saji", "BCom Finance and Taxation", "commerce", ""),
    ("UG", "2021", 4, "Aswathy Francis", "BSc Botany", "botany", ""),
    ("UG", "2021", 4, "Abin Jolly", "BA History", "history", ""),
    ("UG", "2021", 4, "Anu Benny", "BCom Computer Applications", "commerce-self-financing", ""),
    ("UG", "2021", 5, "Vishnu K. B.", "BSc Botany", "botany", ""),
    ("UG", "2021", 5, "Amala Rose Abraham", "BCom Finance and Taxation", "commerce", ""),
    ("UG", "2020", 1, "Moncy Mol Issac", "BSc Botany", "botany", ""),
    ("UG", "2020", 2, "Sandra Suguthan", "BSc Botany", "botany", ""),
    ("UG", "2020", 3, "Aneena Joseph", "BSc Botany", "botany", ""),
    ("UG", "2020", 3, "Neol Graceson", "BA English Literature and Communication Studies", "", ""),
    ("UG", "2020", 4, "Shamila K. S.", "BSc Botany", "botany", ""),
    ("UG", "2020", 5, "Rose Mary Jose", "BSc Botany", "botany", ""),
    ("PG", "2019", 1, "Ann Maria Roy", "MSc Physics", "physics", ""),
    ("PG", "2019", 4, "Sr. Jennifer Jose", "MSc Physics", "physics", ""),
    ("PG", "2019", 10, "Laya Maria Jaison *", "MA Economics", "economics", ""),
    ("UG", "2019", 1, "Vishnu Satheesh", "BCom", "commerce", ""),
    ("UG", "2019", 1, "Unnimaya R.", "BSc Physics", "physics", ""),
    ("UG", "2019", 1, "Bismi Nizar", "BA English Literature and Communication Studies", "", ""),
    ("UG", "2019", 1, "Veena Vinod", "BSc Botany", "botany", ""),
    ("UG", "2019", 2, "Ashna Shaji", "BSc Botany", "botany", ""),
    ("UG", "2019", 2, "Neethu Gopal", "BSc Botany", "botany", ""),
    ("UG", "2019", 4, "Ansiya Jabbar", "BSc Botany", "botany", ""),
    ("PG", "2018", 1, "Akhila G.", "MA Economics", "economics", ""),
    ("PG", "2018", 1, "Leena James", "MA English", "english", ""),
    ("PG", "2018", 3, "Ashina Nazeer", "MA Economics", "economics", ""),
    ("PG", "2018", 3, "Mekha Francis", "MSc Physics", "physics", ""),
    ("PG", "2018", 5, "Rajalakshmi C. H.", "MA Economics", "economics", ""),
    ("PG", "2018", 5, "Sreemol Rajan", "MSc Mathematics", "mathematics", ""),
    ("PG", "2018", 6, "Jimy Joy *", "MA Economics", "economics", ""),
    ("PG", "2018", 7, "Teenumol Tomy *", "MA Economics", "economics", ""),
    ("UG", "2018", 1, "Krishna Haridas", "BSc Botany", "botany", ""),
    ("UG", "2018", 2, "Nithin Joseph", "BSc Botany", "botany", ""),
    ("UG", "2018", 2, "Riya Rose George", "BSc Botany", "botany", ""),
    ("UG", "2018", 2, "Bismi Ibrahim", "BA Malayalam", "malayalam", ""),
    ("PG", "2017", 3, "Jipsa Joseph", "MSc Chemistry", "chemistry", ""),
    ("PG", "2017", 5, "Sudeesh T. P.", "MSc Physics", "physics", ""),
    ("UG", "2017", 1, "Gopika M.", "BSc Botany", "botany", ""),
    ("UG", "2017", 3, "Bibina Vimala Babu", "BSc Zoology", "zoology", ""),
    ("UG", "2017", 4, "Anju Treesa Jose", "BSc Chemistry", "chemistry", ""),
    ("UG", "2017", 4, "Navya Biju", "BSc Physics", "physics", ""),
    ("PG", "2015", 3, "Navya Chandran", "MA English", "english", ""),
    ("PG", "2013", 1, "Deepalakshmi D.", "MSc Mathematics", "mathematics", ""),
    ("PG", "2013", 3, "Minu Mary Joe", "MSc Mathematics", "mathematics", ""),
    ("PG", "2012", 3, "Rubiya K. A.", "MA English", "english", ""),
    ("PG", "2012", 4, "Fathima Begam", "MA English", "english", ""),
    ("UG", "2011", 1, "Minu Mary Joe", "BSc Mathematics", "mathematics", ""),
    ("UG", "2011", 3, "Aswathy Udayan", "BSc Botany", "botany", ""),
    ("UG", "2010", 2, "Asha Chandran T. C.", "BSc Mathematics", "mathematics", ""),
    ("PG", "2009", 2, "Jeena Joy", "MSc Mathematics", "mathematics", ""),
]
# Only ranks from 2020 onwards are shown (as requested, 25 November 2026)
RANK_HOLDERS = [r for r in RANK_HOLDERS if int(r[1]) >= 2020]

# ---------------------------------------------------------------- Handbook & Calendar 2026–27 updates (26 November 2026)
def _nf(slug, name, desig, qual, sl):
    return (slug, {"name": name, "desig": desig, "qual": qual, "photo": "", "email": "", "head": False}, sl)
NEW_FACULTY += [
    _nf("chemistry", "Dr. Sr. Nitha T. V.", "Assistant Professor on Contract", "MSc, PhD (Chemistry)", "dr-sr-nitha-t-v"),
    _nf("zoology", "Ms. Alison Shaji Jacob", "Assistant Professor on Contract", "MSc, NET", "alison-shaji-jacob"),
    _nf("botany", "Ms. Veena Vinod", "Assistant Professor on Contract", "MSc, NET", "veena-vinod"),
    _nf("history", "Mr. Sandeep Sabu", "Assistant Professor on Contract", "MA, BEd, SET", "sandeep-sabu"),
    _nf("commerce-self-financing", "Ms. Rose Mary Paul", "Assistant Professor on Contract", "MCom, BEd, SET", "rose-mary-paul"),
    _nf("commerce-self-financing", "Ms. Geethumol Suren", "Assistant Professor on Contract", "MA", "geethumol-suren"),
    _nf("commerce-self-financing", "Ms. Kiran J. Kattakkayam", "Assistant Professor on Contract", "MCom, SET", "kiran-j-kattakkayam"),
    _nf("commerce-self-financing", "Mr. Benny Paulose", "Assistant Professor on Contract", "MCom", "benny-paulose"),
    _nf("commerce-self-financing", "Ms. Neenumol Mathew", "Assistant Professor on Contract", "MCom, MBA, SET", "neenumol-mathew"),
    _nf("commerce-self-financing", "Ms. Anju S. Kumar", "Assistant Professor on Contract", "MCom, NET", "anju-s-kumar"),
]
# teachers not in the 2026–27 faculty lists
FAC_REMOVE = {"commerce-self-financing": ["Ms. Lakshmi Suresh", "Ms. Renjitha K. R."]}
# no longer at the college (30 November 2026): Ms. Lakshmi R. (History) and Ms. Anjana Lalu (Commerce, self-financing) have been
# taken out of the faculty lists, the 2026–27 committees and the photographs
# name, designation and qualification changes from the 2026–27 faculty lists
FAC_EDIT = {
    "Mr. Abin Wilson": {"desig": "Assistant Professor & Head", "qual": "MPEd, MPhil", "head": True},
    "Dr. Alphonsia N. A.": {"name": "Ms. Alphonsia N. A.", "qual": "MPEd, MPhil, NET"},
    "Mr. Tony George": {"desig": "Assistant Professor & Head", "head": True},
}
# extra roles shown on profiles
FAC_ROLES_2627 = {}   # replaced by college_roles_2627.py (all college roles for 2026–27)
# research guides: Handbook 2026–27, "Research Centres & Guides"
GUIDES_ADD = {
    "physics": [("Dr. Beena Mary John", "Assistant Professor, Newman College"), ("Dr. Subin Jose", "Assistant Professor, Newman College"),
                ("Dr. Joe Jacob", "Retired, Newman College"), ("Dr. Thomas Varghese", "Retired, Nirmala College, Muvattupuzha"),
                ("Dr. Rajesh Kumar P.", "Nirmala College, Muvattupuzha"), ("Dr. Radhu S.", "Nirmala College, Muvattupuzha"),
                ("Dr. Saji Joseph", "Pavanatma College, Murickassery"), ("Dr. Sudhakshina B.", "T. M. Jacob Memorial Government College, Manimalakkunnu"),
                ("Dr. Praveen Joseph", "St. Joseph's College, Moolamattom")],
    "english": [],
    "commerce": [("Dr. Divya James", "Assistant Professor, Newman College"), ("Dr. Boney Bose", "Assistant Professor, Newman College")],
}
EXTERNAL_GUIDES += [
    ("Prof. Dr. Sr. Biji M. P.", "malayalam", "Malayalam", "Research Centre, Nirmala College, Muvattupuzha (Mahatma Gandhi University)", [], ""),
    ("Dr. Annie Thomas", "malayalam", "Malayalam", "Research Centre, Nirmala College, Muvattupuzha (Mahatma Gandhi University)", [], ""),
    ("Dr. Sr. Bincy C. J.", "malayalam", "Malayalam", "Research Centre, Nirmala College, Muvattupuzha (Mahatma Gandhi University)", [], ""),
    ("Dr. Bany Joy", "zoology", "Zoology", "Research Centre, Nirmala College, Muvattupuzha (Mahatma Gandhi University)", [], ""),
]
COMMERCE_RESEARCH = {"centre": "Research Centre in Commerce, Mahatma Gandhi University.",
                     "areas": [], "guides": [], "guides_note": "", "scholars": [], "phds": [], "projects": []}

# Retirement order, earliest first. The handbook gives no years: it lists retired teachers in order of retirement but moves
# those who have died to the end of their department. The older list above (made before several of them died) still has
# them in their places, so the two are merged: each name keeps its place among the living of whichever list shows it alive.
# Those already marked † in the older list (or found only as † in the new one) come first, since their place is not recorded
# and they are mostly from the college's early years.
_RETIRED_OLD, _RETIRED_NT_OLD = RETIRED, RETIRED_NONTEACHING

def retirement_order(old, new):
    import re as _r
    from difflib import SequenceMatcher as _SM
    T = {"prof", "dr", "fr", "sr", "rev", "msgr", "sri", "smt", "mr", "ms", "mrs"}
    def k(n): return " ".join(t for t in _r.findall(r"[a-z]+", n.lower()) if t not in T)
    newk = [k(n) for n in new]
    def match(o):
        ko = k(o)
        if ko in newk: return ko
        so = set(ko.split())
        for x in newk:
            if so and so <= set(x.split()): return x
        best = max(newk, key=lambda x: _SM(None, ko, x).ratio(), default=None)
        return best if best and _SM(None, ko, best).ratio() >= 0.9 else None
    dead_new = {k(n) for n in new if "†" in n}
    old_m = [(match(o), "†" in o) for o in old]
    final = [x for x in newk if x not in dead_new]
    prev = None
    for x, was_dead in old_m:
        if not x or was_dead: continue
        if x not in final:
            final.insert(final.index(prev) + 1 if prev else 0, x)
        prev = x
    first = [x for x, was_dead in old_m if x and was_dead and x not in final]
    first += [x for x in newk if x not in final and x not in first]
    by = dict(zip(newk, new))
    return [by[x] for x in dict.fromkeys(first + final)]

# Retired teachers and non-teaching staff: Handbook & Calendar 2026–27, pp. 195–204 (names only; † = marked expired or RIP)
import json as _json, os as _os
_rj = _os.path.join(_os.path.dirname(__file__), "retired_2627.json")
if _os.path.exists(_rj):
    _R = _json.load(open(_rj, encoding="utf-8"))
    _OVR = {"Prof. Jane A. Luke": "Prof. Dr. Jane A. Luke", "Dr. Jane A. Luke": "Prof. Dr. Jane A. Luke", "Dr. Saju Abraham": "Prof. Dr. Saju Abraham"}
    import re as _re
    _OVR.update({"Prof. K. C. Josph": "Prof. K. C. Joseph"})
    RETIRED = {d: [_OVR.get(_re.sub(r"\b([A-Z]) (?=[A-Z])", r"\1. ", n), _re.sub(r"\b([A-Z]) (?=[A-Z])", r"\1. ", n)) for n in v] for d, v in _R["teachers"].items()}
    RETIRED_NONTEACHING = _R["nonteaching"]
    RETIRED_ADD = {}
    RETIRED = {d: retirement_order(_RETIRED_OLD.get(d, []), v) for d, v in RETIRED.items()}
    RETIRED_NONTEACHING = retirement_order(_RETIRED_NT_OLD, RETIRED_NONTEACHING)
# Retired teachers from "Emeritus Newman — Directory 2026" (Retired Teachers Forum), in the directory's order. This replaces the
# Handbook's names-only list above. Three teachers in the Handbook's list are not in the directory; they are kept at the end of
# their department so that no one is dropped.
from emeritus_2026 import EMERITUS as _EM
RETIRED_HANDBOOK = RETIRED
RETIRED_NOT_IN_DIRECTORY = {}  # teachers not in the Emeritus directory were removed (30 November 2026)
RETIRED = {}
for _x in _EM:
    _d = {"Logic and History": "History"}.get(_x[6], _x[6])
    RETIRED.setdefault(_d, []).append(_x[2] + (" †" if _x[9] else ""))
for _d, _ns in RETIRED_NOT_IN_DIRECTORY.items():
    RETIRED.setdefault(_d, []).extend(_ns)
RETIRED_ADD = {}
SUCCESSION_SOURCE = ("Handbook & Calendar 2026–27, Succession List", "/uploads/calendars/handbook-calendar-2026-27.pdf")
for _k, _n in (("managers", "Rev. Msgr. Mathew Vellankal"), ("bursars", "Rev. Fr. Paul Kodamullil"), ("bursars", "Rev. Fr. John Kallarackal")):
    SUCCESSION[_k] = [(n, t, True if n == _n else x) for n, t, x in SUCCESSION[_k]]

# Photos supplied on 26 November 2026 (thumbnails from the current website)
FAC_PHOTOS = {"Botanical garden": ("site/botanical-garden.jpg", "Entrance to the botanical garden")}   # lab and computer-lab photos removed (4 December 2026)
for _g in FAC_GROUPS:
    if _g[0] == "green":
        _g[2][:0] = [("Botanical garden", ["A botanical garden with labelled plants, used for teaching and field study by the Department of Botany.", "Coordinator: Dr. Jaiby Cyriac. Joint Convener: Dr. Sr. Mariat George."], "departments/botany.html"),
                     ("Pachathuruthu (green islet)", ["A Pachathuruthu, a small patch of native vegetation planted under the Haritha Kerala Mission.", "Native trees and plants that give shelter to birds, insects and other small wildlife.", "Received the Best Pachathuruthu Award of the Haritha Kerala Mission, Government of Kerala, on 16 September 2025.", "Coordinator: Dr. Jaiby Cyriac, with Dr. Sr. Bincy C. J., Dr. Sr. Mariat George and Dr. Ratheesh E. R."], "")]
        _g[2].extend([("Solar power and rainwater recharging", ["Solar power system on campus.", "Rainwater recharging to replenish groundwater.", "Both are coordinated by Fr. Benson N. Antony."], ""),
                      ("Waste management", ["Waste is sorted and managed on campus, coordinated by Dr. Cintil Jose Chirayil.", "A plastic shredding unit, coordinated by Dr. Alex Joseph.", "Vermicomposting, coordinated by Dr. Bany Joy."], ""),
                      ("Organic farming and fish farming", ["Organic farming with NCC cadets and NSS volunteers, coordinated by Capt. Prageesh C. Mathew.", "Fish farming on campus, coordinated by Ms. Jisha Jacob."], "")])
NAAC_CERT_2024 = ("2024 (fourth cycle)", "{R}assets/photos/site/naac-certificate-2024.jpg")
PLACEMENTS = [
    ("2025", "Federal Bank", "Campus recruitment 2025", [("Vaishnavi Binesh", "BCom"), ("Merin Antony", "BSc Mathematics"), ("HariKrishnan J.", "BCom")], "", "https://www.instagram.com/newmancollegeofficial/p/DLrHXyNvvKU/"),
    ("2023", "South Indian Bank", "Placements 2023", [("Arya S.", "MSc Mathematics"), ("Abhijith V. A.", "BSc Mathematics"), ("Gayathri Purushothaman", "MSc Physics"), ("Anjaly M.", "BSc Mathematics"),
                 ("Alan Thomas", "MSc Mathematics"), ("Ancia Biju", "BCom"), ("Jomin Mathew", "BCom")], "{R}assets/photos/site/placement-sib-2022-23.jpg", ""),
    ("2022", "Cognizant", "Campus placement 2022", [("Shafana Shamsudheen", "BSc Chemistry"), ("Haina Abdul Karim", "BSc Chemistry"), ("Navya Babu", "BSc Chemistry"), ("Abraham C. John", "BSc Physics"),
                 ("Sruthi S. Nair", "BSc Physics"), ("Gowtham Kumar", "BSc Physics"), ("Manjima Shaji", "BSc Physics"), ("Alex Ben", "BSc Mathematics"), ("Malavika Raj", "BSc Mathematics"), ("Soorya George", "BSc Mathematics")],
     "{R}assets/photos/site/placement-cognizant-2022.jpg", ""),
]

# 2025 ranks: Handbook & Calendar 2026–27, "Facets of History" (ranks I–V), and the college's Instagram posts
RANK_HOLDERS += [
    ("UG", "2025", 1, "Anamika Shine", "BSc Botany", "botany", ""),
    ("UG", "2025", 1, "Sana Fathima", "BSc Chemistry", "chemistry", ""),
    ("UG", "2025", 2, "Induja R.", "BSc Botany", "botany", ""),
    ("UG", "2025", 2, "Bhagyasree Lakshmanan", "BSc Botany", "botany", ""),
    ("UG", "2025", 3, "Anjaly Anil", "BSc Chemistry", "chemistry", ""),
    ("UG", "2025", 4, "Lakshmiprabha P. S.", "BSc Botany", "botany", ""),
    ("UG", "2025", 4, "Dhanyasree S.", "BCom Co-operation", "commerce-self-financing", ""),
    ("UG", "2025", 5, "Austin Jose", "BSc Physics", "physics", ""),
    ("PG", "2025", 7, "Aiswarya V. Suresh", "MA Economics", "economics", ""),
    ("PG", "2025", 9, "Neenu Biju", "MA English", "english", ""),
]
RANK_INSTA_PERSON = {"Aiswarya V. Suresh": "DMk5XQFPtwT", "Neenu Biju": "DMrl9QwvFxV"}
for _g in FAC_GROUPS:
    if _g[0] == "sports":
        for _i, (_n, _d, _l) in enumerate(_g[2]):
            if _n == "Health club and gym": _g[2][_i] = (_n, _d + ["Fitness Centre and Health Club: Director, Mr. Abin Wilson (Head, Physical Education); members, Fr. Benson N. Antony and Ms. Alphonsia N. A."], _l)
            if _n == "Yoga centre": _g[2][_i] = (_n, _d + ["Yoga Training Centre: Director, Mr. Abin Wilson; members, Dr. Annie Thomas and Mr. Paul Madathikandam."], _l)

# Publications announced on Instagram, May 2025 – September 2026 (not listed before; reviewed 26 November 2026)
INSTA_PUBS += [
    ("Subin Jose and co-authors", "Landscape fragmentation and climate impacts in the Western Ghats: insights from entropy and LULC dynamics in Idukki district", "Theoretical and Applied Climatology", "2026", "physics", "DcvhnP3vHKC", ["Dr. Subin Jose"], "2026-09-01"),
    ("Georgekutty K. K. and co-authors", "Adolescents' exposure to parental intimate partner violence during COVID-19: a scoping review", "International Journal of Versatile Research and Analysis", "2026", "psychology", "DcvhkShvgWf", ["Dr. Fr. Georgekutty Kochuchakkalackal"], "2026-09-01"),
    ("Dary John and co-authors", "On d-base of a graph: a new framework for centrality analysis", "IAENG International Journal of Applied Mathematics", "2026", "mathematics", "DcBde63vdl1", ["Ms. Dary John"], "2026-08-14"),
    ("Krishnakumar M. V., Xavier Kurian P., Ratheesh E. R., Sandhyamol V. S., Sandeep Sabu", "Article in an edited volume", "", "2026", "history", "DbNEsA9PW8D", ["Dr. Krishnakumar M. V.", "Dr. Xavier Kurian P.", "Dr. Ratheesh E. R.", "Ms. Sandhya Mol V. S.", "Mr. Sandeep Sabu"], "2026-07-25"),
    ("Georgekutty K. K. and co-authors", "Self-esteem in adolescents exposed to parental intimate partner violence in Kerala, India: a qualitative study", "Indian Journal of Multidisciplinary Research", "2026", "psychology", "Da1lYspPAmL", ["Dr. Fr. Georgekutty Kochuchakkalackal"], "2026-07-16"),
    ("Xavier Kurian P., Divya James, Beena Deepthi Louis, Deepa Abraham, Sandhyamol V. S.", "Chapter in the edited book Climate Change and Public Health", "", "2026", "economics", "Dak3GU1viQI", ["Dr. Xavier Kurian P.", "Dr. Divya James", "Dr. Beena Deepthi Louis", "Ms. Deepa Abraham", "Ms. Sandhya Mol V. S."], "2026-07-09"),
    ("Georgekutty K. K. and co-authors", "Article in a Springer journal (Q1, Scopus-indexed)", "Springer", "2026", "psychology", "DZ4MZPOPVz5", ["Dr. Fr. Georgekutty Kochuchakkalackal"], "2026-06-22"),
    ("Robina Antony and co-authors", "Research article in a peer-reviewed journal", "", "2026", "chemistry", "DZ2jN_lPFoR", ["Dr. Robina Antony"], "2026-06-21"),
    ("Mariat George and co-authors", "Article in a Springer publication", "Springer", "2026", "botany", "DZ2jPqwv66u", ["Dr. Sr. Mariat George"], "2026-06-21"),
    ("Biji M. P.", "Popular article", "Sathyadeepam", "2026", "malayalam", "DZrFnlevKqo", ["Prof. Dr. Sr. Biji M. P."], "2026-06-17"),
    ("Biju Peter, Cintil Jose Chirayil and co-authors", "Surface modification techniques for nanocellulose from synthesis to high-performance composites (Chapter 10, Processing of Nanocellulose and Nanocellulose-Based Composites)", "Elsevier", "2026", "chemistry", "DZKKX0GP0io", ["Mr. Biju Peter", "Dr. Cintil Jose Chirayil"], "2026-06-04"),
    ("Anju T. R. and co-authors", "Anti-microbial activities through nanostructures", "Springer", "2026", "biotechnology", "DZKPBjvPIYu", ["Dr. Anju T. R."], "2026-06-04"),
    ("Neerada Maria Kurian", "Article in a peer-reviewed journal (Hindi)", "", "2026", "hindi", "DZKKL6VPV0e", ["Dr. Neerada Maria Kurian"], "2026-06-04"),
    ("Roshny Roy, Alex Joseph and co-authors", "Chemically modified MoS2–Ag nanocomposite for electrochemical sensing of acetaminophen", "Journal of Cluster Science", "2026", "chemistry", "DWDfrwiD3AA", ["Dr. Alex Joseph"], "2026-03-19"),
    ("Sandeep Sabu", "Digital history and AI: revolutionising historiography for the modern age", "Journal of South Indian History (UGC-CARE)", "2026", "history", "DVyWTJsj5p3", ["Mr. Sandeep Sabu"], "2026-03-12"),
    ("Alex Joseph and co-authors", "Two research papers in peer-reviewed journals", "", "2026", "chemistry", "DVyb2jLj8rp", ["Dr. Alex Joseph"], "2026-03-12"),
    ("Tony George", "Politics, policy, and environmental justice: post-independence India's trajectory of environmental governance", "Peer-reviewed journal", "2026", "political-science", "DVs0RmZDyat", ["Mr. Tony George"], "2026-03-10"),
    ("Anju T. R., Rosemary Jose", "Bio-synthesis of silver nanoparticles using Azadirachta indica leaf extract and its effects on plant and microbial growth", "Elsevier", "2026", "biotechnology", "DViAfmYD_Dy", ["Dr. Anju T. R."], "2026-03-06"),
    ("Simi N. J., Jeen Maria Mathews and co-authors", "Research article in an Elsevier journal", "Elsevier", "2026", "physics", "DVdR065DzVN", ["Dr. Sr. Simi N. J.", "Dr. Jeen Maria Mathews"], "2026-03-04"),
    ("Alex Joseph and co-authors", "Research article in a peer-reviewed international journal", "", "2026", "chemistry", "DVGp2cRj4T6", ["Dr. Alex Joseph"], "2026-02-23"),
    ("Subin Jose and co-authors", "Article in an international journal", "", "2026", "physics", "DU93unYD2ho", ["Dr. Subin Jose"], "2026-02-20"),
    ("Sona George, Meera Mathews", "Article in a peer-reviewed journal", "International Journal of English and Studies (IJOES)", "2026", "english", "DU9l0pYD3np", ["Ms. Sona George", "Dr. Meera Mathews"], "2026-02-20"),
    ("Neerada Maria Kurian", "Article in a peer-reviewed journal (Kerala Jyothi, Hindi)", "Kerala Jyothi", "2026", "hindi", "DU5GTj6ElHm", ["Dr. Neerada Maria Kurian"], "2026-02-18"),
    ("Georgekutty K. K. and co-authors", "Article in Social Psychiatry and Psychiatric Epidemiology", "Social Psychiatry and Psychiatric Epidemiology (Springer)", "2026", "psychology", "DU2J3hADzI0", ["Dr. Fr. Georgekutty Kochuchakkalackal"], "2026-02-17"),
    ("Karishma Suresh (research scholar; guide: Dr. George Sebastian)", "Article in a peer-reviewed journal", "", "2026", "english", "DUsyGlwD1GJ", [], "2026-02-13"),
    ("Eldho Thankachan (research scholar; guide: Dr. George Sebastian)", "Article in a peer-reviewed journal", "", "2026", "english", "DUn6qTOD0SO", [], "2026-02-11"),
    ("Georgekutty K. K. and co-authors", "Research article in a high-impact journal", "", "2026", "psychology", "DUhlyPMj-2O", ["Dr. Fr. Georgekutty Kochuchakkalackal"], "2026-02-09"),
    ("Divya James", "The triple challenge: climate change, biodiversity loss and development goals", "Navigating the Future: Integrating Ecology, Sustainable Development and Global Economic Growth (edited book)", "2026", "commerce", "DUdcT4VD7CW", ["Dr. Divya James"], "2026-02-07"),
    ("Jisha Jacob and co-authors", "Chapter in the BSc Zoology Honours textbook", "", "2026", "zoology", "DTfCPcVD0TS", ["Ms. Jisha Jacob"], "2026-01-14"),
    ("Georgekutty K. K. and co-authors", "Article in a Q1 international journal", "", "2026", "psychology", "DTe2Aobj1Pm", ["Dr. Fr. Georgekutty Kochuchakkalackal"], "2026-01-14"),
    ("Jerome K. Jose", "Article in the International Journal of Multicultural Literature", "International Journal of Multicultural Literature", "2026", "english", "DTHE7-zj8KC", ["Dr. Jerome K. Jose"], "2026-01-05"),
    ("Ratheesh E. R.", "Research article on rural economic studies in an international peer-reviewed journal (Web of Science)", "", "2025", "economics", "DRgkvgeD4tj", ["Dr. Ratheesh E. R."], "2025-11-26"),
    ("Anju T. R., Simi N. J. and co-authors", "Research article in a Q1 journal (impact factor 5.1)", "", "2025", "biotechnology", "DRd8eROj0gx", ["Dr. Anju T. R.", "Dr. Sr. Simi N. J."], "2025-11-25"),
    ("Georgekutty K. K. and co-authors", "Article in the Journal of Psychiatric Research", "Journal of Psychiatric Research (Elsevier, Q1)", "2025", "psychology", "DRUIuR0D2ib", ["Dr. Fr. Georgekutty Kochuchakkalackal"], "2025-11-21"),
    ("Jaiby Cyriac, Merin Jose, Sudheesh T. P., Indu Sebastian, Simi N. J., Anju T. R.", "Articles in journals including Springer", "Springer and other publishers", "2025", "botany", "DQzDmB2Dz38", ["Dr. Jaiby Cyriac", "Dr. Indu Sebastian", "Dr. Sr. Simi N. J.", "Dr. Anju T. R."], "2025-11-08"),
    ("Georgekutty K. K. and co-authors", "Eco-anxiety without borders", "Scopus-indexed journal", "2025", "psychology", "DP0lKcDD-pR", ["Dr. Fr. Georgekutty Kochuchakkalackal"], "2025-10-15"),
    ("Saju Abraham and co-authors", "Traditional herbal remedies for jaundice among tribal communities in Idukki district of Kerala state in India", "", "2025", "botany", "DP0XYI2D2Zt", [], "2025-10-15"),
    ("Anju T. R. and co-authors", "Chapter in Harnessing Quorum Quenching for Disease Management", "", "2025", "biotechnology", "DP0Jsp5DxYw", ["Dr. Anju T. R."], "2025-10-15"),
    ("Jaiby Cyriac and co-authors", "Waste-derived biopolymer-based nanoparticle application in agriculture", "", "2025", "botany", "DPz_TUdjwIX", ["Dr. Jaiby Cyriac"], "2025-10-15"),
    ("Anju T. R. (editor), Jaiby Cyriac, Mariat George", "Chapters in a Springer book edited by Dr. Anju T. R.", "Springer", "2025", "botany", "DOx3CdwkoYN", ["Dr. Anju T. R.", "Dr. Jaiby Cyriac", "Dr. Sr. Mariat George"], "2025-09-19"),
    ("Anju T. R., Rosemary Jose", "Scholarly article", "Cambridge Scholars Publishing", "2025", "biotechnology", "DOvd-5BD_k3", ["Dr. Anju T. R."], "2025-09-18"),
    ("Subin Jose and co-authors", "Research article in Atmospheric Research", "Atmospheric Research (Elsevier)", "2025", "physics", "DOVF79KDP18", ["Dr. Subin Jose"], "2025-09-08"),
    ("Anju T. R. (editor); chapters by Cintil Jose Chirayil, Alex Joseph, Cincy George, Anu Mary Joseph and others", "Green Nanotechnology Applications for Ecosystem Sustainability (edited book)", "Springer", "2025", "biotechnology", "DOU9OEUj6gl", ["Dr. Anju T. R.", "Dr. Cintil Jose Chirayil", "Dr. Alex Joseph", "Dr. Cincy George", "Dr. Anu Mary Joseph"], "2025-09-08"),
    ("Georgekutty K. K. and co-authors", "Exploring the triad of cyberloafing, creativity, and stress", "Scopus-indexed journal", "2025", "psychology", "DM2zRu8PfLN", ["Dr. Fr. Georgekutty Kochuchakkalackal"], "2025-08-02"),
    ("Anju T. R. and co-authors", "Research article in Archives of Microbiology", "Archives of Microbiology (Springer)", "2025", "biotechnology", "DM2y6Lyv2WW", ["Dr. Anju T. R."], "2025-08-02"),
    ("Anju T. R., Cintil Jose Chirayil and co-authors", "Research article in an Elsevier journal", "Elsevier", "2025", "biotechnology", "DK1DeC8PLGe", ["Dr. Anju T. R.", "Dr. Cintil Jose Chirayil"], "2025-06-13"),
]
# Patents by Dr. Souji S. (Department of Zoology), from the college's Instagram posts
SOUJI_PATENTS = [
    ("2026-07-21", "Eco Surveillance Device with AI-Driven Data Analytics for Cities", "published and registered in the Patent Office Journal", "", "DbCukGDPwxh"),
    ("2026-09-08", "AI-Assisted Self-Healing Electronic Architecture for Autonomous Fault Detection and Recovery in Next-Generation 6G Networks", "published in the Patent Office Journal", "Application No. 202641099049 A", "DdA8OuTTjMm"),
]
_MON = {"07": "July", "09": "September"}
FAC_UPDATES += [("Dr. Souji S.", "awards", f"Patent “{t}”, {st}" + (f" ({no})" if no else "") + f", {_MON[d[5:7]]} {d[:4]}") for d, t, st, no, c in SOUJI_PATENTS]
FAC_UPDATES += [("Mr. Abin Wilson", "other", "Submitted his PhD thesis at YMCA College of Physical Education, Tamil Nadu Physical Education and Sports University, Chennai (June 2026)")]
IPR["achievements"] = [x for x in IPR["achievements"] if not x.startswith("Patent publications announced")] + [
    f"Patent by Dr. Souji S. (Zoology), “{t}”, {st}" + (f" ({no})" if no else "") + f", {_MON[d[5:7]]} {d[:4]}." for d, t, st, no, c in SOUJI_PATENTS]
INSTA_MORE += [
    ("2026-09-08", "souji-patent-6g-self-healing", "Patent publication by Dr. Souji S.",
     "Dr. Souji S., Assistant Professor in the Department of Zoology, has had her patent “AI-Assisted Self-Healing Electronic Architecture for Autonomous Fault Detection and Recovery in Next-Generation 6G Networks” (Application No. 202641099049 A) published in the Patent Office Journal, along with an article based on the patent.", "achievements", "DdA8OuTTjMm", "zoology"),
    ("2026-07-21", "souji-patent-eco-surveillance", "Patent by Dr. Souji S. published and registered",
     "Dr. Souji S., Department of Zoology, has had her patent “Eco Surveillance Device with AI-Driven Data Analytics for Cities” published and registered in the Patent Office Journal.", "achievements", "DbCukGDPwxh", "zoology"),
    ("2026-09-02", "cm-research-fellowship-commerce", "Chief Minister's Research Fellowship for two Commerce scholars",
     "Shanthal Denny and Anupama Sukumaran, PhD scholars in Commerce, were awarded the Chief Minister's Research Fellowship (January 2026), with a fellowship of ₹15,000 a month for three years.", "achievements", "DcxuSJTvU5k", "commerce"),
    ("2026-07-23", "national-tug-of-war-gold", "Gold at the 39th Senior Women's National Tug of War Championship",
     "Sara Nazrin K. A. (BA History), Ashmi Theresa Shaji (BSc Psychology) and Renuka Rajesh (BSc Zoology) won the gold medal at the 39th Senior Women's National Tug of War Championship (Outdoor), held at Kulgam, Kashmir.", "achievements", "DbIYiCJvC7p", "physical-education"),
    ("2026-03-26", "mgu-board-of-studies-members", "Ten teachers on Boards of Studies of Mahatma Gandhi University",
     "Ten Newman teachers were selected to Boards of Studies of Mahatma Gandhi University: Dr. Anju T. R. (Chairman, Biotechnology); Prof. Biju Peter, Dr. Cintil Jose Chirayil and Dr. Jithin Joy (Chemistry); Dr. M. V. Krishnakumar (History); Dr. George Sebastian (English); Dr. Bany Joy (Zoology); Dr. Subin Jose (Physics); Dr. Boney Bose (Commerce); and Ms. Liz Jacob (Library Science).", "achievements", "DWV4MW0j240", ""),
    ("2026-03-24", "reliance-foundation-scholarship", "Reliance Foundation Scholarship for Neeraja Sreejith",
     "Neeraja Sreejith, BA Economics (Honours), was selected for the Reliance Foundation Scholarship worth ₹1.5 lakh.", "achievements", "DWQREZLjyiq", "economics"),
]
MGU_BOS_MEMBERS = [("Dr. Anju T. R.", "Chairman, Board of Studies in Biotechnology"), ("Prof. Biju Peter", "Member, Chemistry"), ("Dr. Cintil Jose Chirayil", "Member, Chemistry"),
                   ("Dr. Jithin Joy", "Member, Chemistry"), ("Dr. M. V. Krishnakumar", "Member, History"), ("Dr. George Sebastian", "Member, English"), ("Dr. Bany Joy", "Member, Zoology"),
                   ("Dr. Subin Jose", "Member, Physics"), ("Dr. Boney Bose", "Member, Commerce"), ("Ms. Liz Jacob", "Member, Library Science")]
# Instagram posts for the rank lists
RANK_INSTA_PERSON.update({"Pranav S. Narayan": "DbTK9YmvmJN", "Maria Joju": "DbZ-lc1Py3V", "Rose Baby": "DbZ-lc1Py3V"})
RANK_HOLDERS += [
    ("UG", "2025", 6, "Manikandan V. M.", "BSc Physics", "physics", ""),
    ("UG", "2025", 6, "Aayisha Fathima M. N.", "BCom Finance and Taxation", "commerce", ""),
    ("UG", "2025", 7, "Gifty Francis", "BSc Physics", "physics", ""),
    ("UG", "2025", 7, "Hasna Sulphikar", "BSc Botany", "botany", ""),
    ("UG", "2025", 7, "Jisna Jose", "BSc Chemistry", "chemistry", ""),
    ("UG", "2025", 8, "Sr. Anju Sunny", "BA Malayalam", "malayalam", ""),
    ("UG", "2025", 8, "Liya Maria Seby", "BCom Finance and Taxation", "commerce", ""),
    ("UG", "2025", 8, "Nayana E. S.", "BSc Botany", "botany", ""),
    ("UG", "2025", 8, "Anupama Sajeevan", "BSc Botany", "botany", ""),
    ("UG", "2025", 9, "Gopika J. K.", "BSc Botany", "botany", ""),
    ("UG", "2025", 9, "Fidha Fathima E. S.", "BSc Mathematics", "mathematics", ""),
]

# Placement posters in full resolution (supplied 26 November 2026)
NAAC_CERT_2024 = ("2024 (fourth cycle): A++, CGPA 3.71, valid up to 24 April 2031", "{R}assets/photos/site/naac-certificate-2024.jpg")
_B, _BCA = "BCom", "BCom Computer Applications"
PLACEMENTS = [
    # 2026, from the college's Instagram posters (supplied 30 November 2026); the role is kept in the title
    ("2026", "Avant Tax", "Placements 2026, as Tax Analyst", [("Josna Johnson", "MCom"), ("Sreevishnu Sudharshan", "MCom")], "", ""),
    ("2026", "ICICI Bank", "Placements 2026", [("Midhun Vinod", "BA Economics"), ("Abinas P. N.", _BCA), ("Achuth B.", _BCA)], "", ""),
    ("2026", "Federal Bank", "Placements 2026, as Personal Banker", [("Hasna Anas", "MCom")], "", ""),
    ("2026", "ZEST", "Placements 2026, as Business Development Executive", [("Ashna Shajudheen", "Economics"), ("Athila Basheer", "Economics")], "", ""),
    ("2026", "Intelligen Immigration and Language Academy", "Placements 2026, as Document Specialist, Documentalist or Sales Executive",
        [("Beemamol K. S.", _B), ("Sumina Sunil", "BA Economics"), ("Nandana Satheesan", "BA History"), ("Sreekutty Krishnan", "BA History")], "", ""),
    ("2025", "Federal Bank", "Campus recruitment 2025", [("Vaishnavi Binesh", _B), ("Merin Antony", "BSc Mathematics"), ("HariKrishnan J.", _B)], "", "https://www.instagram.com/newmancollegeofficial/p/DLrHXyNvvKU/"),
    ("2023", "South Indian Bank", "Major placements 2023", [("Arya S.", "MSc Mathematics"), ("Abhijith V. A.", "BSc Mathematics"), ("Gayatri Purushothaman", "BSc Physics"),
        ("Anjaly M.", "MSc Mathematics"), ("Alan Thomas", "BSc Mathematics"), ("Anuja Biju", _B), ("Jomin Mathew", _B), ("Jose Philip", "BA Economics"), ("V. Sandeep", _B)], "", ""),
    ("2023", "ICICI Bank", "Major placements 2023", [("Jins Joy", _BCA), ("Finny Sam", _BCA), ("Sreelakshmi P. S.", _B), ("Malavika J. Sankar", "MSc Physics"),
        ("Aparna Babu", "BSc Chemistry"), ("Josin Jaiju", "BSc Chemistry"), ("Aksamol Ravi", "BSc Botany"), ("Sandeep Krishna P. S.", "MSc Physics")], "", ""),
    ("2023", "Federal Bank", "Major placements 2023", [("Donal Roy", _B), ("Ans Jestin", _B), ("Aiswarya Babu", _B)], "", ""),
    ("2023", "TCS", "Major placements 2023", [("Aryananda Shine", _BCA), ("Ashik Ansar", _BCA), ("Nandana S. Nair", _BCA)], "", ""),
    ("2023", "Wipro", "Major placements 2023", [("Alisha Beevi", "BSc Mathematics"), ("Catherine George", "BSc Mathematics")], "", ""),
    ("2023", "Goan Institute", "Major placements 2023", [("Vidhya Rabi", "BSc Mathematics"), ("Bilgin Benchamin", "BSc Psychology")], "", ""),
    ("2022", "Cognizant", "Campus placement 2022", [("Shafana Shamsudheen", "BSc Chemistry"), ("Haima Abdul Karim", "BSc Chemistry"), ("Navya Babu", "BSc Chemistry"),
        ("Abraham C. John", "BSc Physics"), ("Sruthi S. Nair", "BSc Physics"), ("Gowtham Kumar", "BSc Physics"), ("Manjima Shaji", "BSc Physics"),
        ("Alex Ben", "BSc Mathematics"), ("Malavika Raj", "BSc Mathematics"), ("Soorya George", "BSc Mathematics")], "{R}assets/photos/site/placement-cognizant-2022.jpg", ""),
    ("2022", "Federal Bank", "Campus placement 2022, as Probationary Clerk", [("Amalu Shaijan", "BSc Mathematics")], "{R}assets/photos/site/placement-federal-2022.jpg", ""),
    ("2022", "Syngene", "Campus placement 2022", [("Linus Jojo", "MSc Chemistry"), ("Agnus George", "MSc Chemistry")], "{R}assets/photos/site/placement-syngene-2022.jpg", ""),
]

# Former-faculty names on department pages that are spelling variants of names in the Handbook's retired list
FORMER_DUPLICATES = {"Rev. Dr. Mathew Palamattom", "Dr. N. Sasidharan Nair", "Smt. Sheela Isac", "George Joson", "Prof. K. C. Joseph", "Kochutresia Joseph", "Benny K. A.", "Benny K. P.", "Prof. Mary V. D.", "Smt. Lally Thomas", "Fr. Dr. Raju Jacob", "Dr. Kochurani K. C.", "Fr. Dr. Vincent Joseph", "Sr. Gracy Joseph", "Prof. Philomina Mathew", "Philomina Mathew", "Prof. Majo V. Kuriakose", "Majo V. Kuriakose", "Prof. Ceenamma Jacob", "Ceenamma Jacob"}  # last six: other spellings of names in the Emeritus Newman directory

# ---------------------------------------------------------------- home page (second review, 28 Nov 2026)
# Five main buttons under the home-page photo
HOME_BUTTONS = [
    ("Admissions", "Programmes and how to apply", "admissions.html"),
    ("Programmes", "UG, PG and research", "academics.html"),
    ("Schools and departments", "Find a department", "departments.html"),
    ("Examinations", "Notifications, time tables, results", "examinations.html"),
    ("Facilities", "Labs, library, sports, hostel", "facilities.html"),
]

# Replaces the row of scheme tags. Facts from the Handbook & Calendar 2026-27 (institutional profile) and the funding list.
SUPPORT_PARA = ("Newman College is recognised by the UGC under Sections 2(f) and 12(B). A grant of ₹95 lakh under the UGC–MHRD "
                "STRIDE scheme supports transdisciplinary research on regional and sustainable development in the Western Ghats, "
                "and the DBT Star College Scheme and DST-FIST have modernised the science laboratories and added advanced "
                "instruments. The college is a mentor institution under UGC Paramarsh and has also received support from RUSA, "
                "KSCSTE-SARD and SERB.")

# Alumni speaking about the college. Add a new dictionary to show another voice on the home page.
#   video: an Instagram or YouTube embed address (optional); link: where "Watch" goes
ALUMNI_VOICES = [
    {"name": "Adv. Sunny Joseph", "role": "Hon. Minister of Electricity, Keralam",
     "intro": "Hon. Minister of Electricity, Keralam, Adv. Sunny Joseph, an alumnus of Newman College, spoke to students when he visited the campus in November 2026.",
     "quote": "Credit goes to Newman College, Thodupuzha.",
     "video": "https://www.instagram.com/reel/DgHroVLPsNY/embed/", "provider": "Instagram",
     "link": "https://www.instagram.com/reel/DgHroVLPsNY/"},
]

# Notable alumni shown in the moving strip on the home page: (name, what they do, portrait supplied by the college).
# Only names the college has published. Portraits: assets/photos/alumni/ (4 December 2026).
ALUMNI_NAMES = [
    ("Adv. Sunny Joseph", "Hon. Minister of Electricity, Keralam", "sunny-joseph"),
    ("Adv. Dean Kuriakose", "Member of Parliament, Idukki", "dean-kuriakose"),
    ("Adv. Joice George", "Former Member of Parliament, Idukki", "joice-george"),
    ("Late Adv. P. T. Thomas", "Former MLA and Member of Parliament", "pt-thomas"),
    ("Shri. Jeevan Babu IAS", "Director, Sports Department, Ministry of Youth Affairs and Sports", "jeevan-babu"),
    ("Ameya Mathew", "Film actress", "ameya-mathew"),
]

# Staff career news kept off the Notices list and the home page (first review): years of service, appointments
NOT_NOTICES = {"biju-peter-30-years", "kscste-pdf-technical-reviewer", "mgu-board-of-studies-members", "alumna-lpst-appointment"}
NOT_PUBLISHED = {"biju-peter-30-years"}   # no page at all

# ---------------------------------------------------------------- Photographs supplied on 28 November 2026 (used as supplied)
FAC_PHOTOS.update({
    "Botanical garden": ("site/botanical-garden-path.jpg", "A path through the botanical garden"),
    "Arts and clubs": ("site/stage-dance.jpg", "Students performing a dance on stage"),
})   # the laboratory and sports-ground photos were removed at the college's request (4 December 2026)
CLUB_PHOTOS["nss"].append(("assets/photos/site/nss-house-keys", "NSS volunteers at the handing over of the keys of a house", ""))
# Photographs on a department page (Activities & facilities > Gallery): (path without .jpg, caption)
DEPT_PHOTOS = {
    "botany": [("assets/photos/site/botanical-garden-path", "A path through the college botanical garden"),
                             ("assets/photos/site/flora-book", "Copies of the book The Flora: Newman Campus Flora")],
}
# Captioned photographs at the top of the photo gallery
GALLERY_ALBUM = [
    ("assets/photos/site/monsoon-reflections", "Monsoon reflections: Bishop Mar George Madathikandathil walks in to inaugurate the 2026–27 academic year, with Principal Dr. Jenni K. Alex and Bursar Fr. Benson N. Antony. Photo: Shiyami, The New Indian Express"),
    ("assets/photos/site/pookalam", "Students making a pookalam, a floral carpet"),
    ("assets/photos/site/stage-dance", "A group dance on stage"),
    ("assets/photos/site/stage-group-performance", "A group performance on stage"),
    ("assets/photos/site/traditional-performance", "A traditional art form, with chenda drummers, in front of the college"),
    ("assets/photos/site/tug-of-war", "A tug-of-war contest"),
    ("assets/photos/site/nss-house-keys", "NSS volunteers at the handing over of the keys of a house"),
    ("assets/photos/site/plant-exhibition", "An exhibition of dried plants and botanical art"),
    ("assets/photos/site/specimen-museum", "Students looking at preserved specimens"),
    ("assets/photos/site/lab-microscope", "A student at a microscope in a laboratory"),
]
# Mathematics rank holders from the department's slide "Mahatma Gandhi University Rank Holders" (supplied 28 November 2026);
# only 2020 onwards are shown. Neenu Jose's MSc rank II is 2020 (the slide; confirmed on 28 November 2026).
RANK_HOLDERS += [
    ("UG", "2022", 8, "Ardra K. Saji", "BSc Mathematics", "mathematics", ""),
    ("UG", "2023", 10, "Alisha Beevi", "BSc Mathematics", "mathematics", ""),
    ("PG", "2020", 8, "Mariya Raju", "MSc Mathematics", "mathematics", ""),
    ("PG", "2020", 9, "Aparna Babu", "MSc Mathematics", "mathematics", ""),
    ("PG", "2021", 8, "Aswathy Sasidharan", "MSc Mathematics", "mathematics", ""),
    ("PG", "2021", 9, "Sona Titus", "MSc Mathematics", "mathematics", ""),
]
DEPT_HIGHLIGHTS_ADD = {"mathematics": ["Chief Minister's Student Excellence Award 2023: Ardra K. Saji (BSc Mathematics, 2020–23)."]}

# Alumni achievement added on 28 November 2026 (source: UPSC press note, CAPF (ACs) Examination 2024 reserve list, 12 June 2026;
# the force he is posted to is not given there: the Ministry of Home Affairs allocates it)
INSTA_MORE.append(("2026-06-12", "alumnus-abin-joshy-assistant-commandant", "Alumnus Abin Joshy selected as Assistant Commandant in the Central Armed Police Forces",
    "Abin Joshy (BSc Mathematics, 2018–21) has been selected as an Assistant Commandant in the Central Armed Police Forces. The Union Public Service Commission recommended him for appointment on the basis of the Central Armed Police Forces (Assistant Commandants) Examination, 2024, in the reserve list released on 12 June 2026.",
    "achievements", "https://www.upsc.gov.in/sites/default/files/ReserveList-CAPF-2024-Engl-12062026.pdf", "mathematics"))
ACH_KIND["alumnus-abin-joshy-assistant-commandant"] = "alumni"
SOURCE_LABEL = {"alumnus-abin-joshy-assistant-commandant": "UPSC press note, 12 June 2026 (PDF) ↗"}
INSTA_MORE.append(("2026-09-18", "ugc-net-jins-joy", "Jins Joy (MCom) qualifies UGC NET",
    "Jins Joy (MCom), of the Research and PG Department of Commerce, qualified the UGC National Eligibility Test (NET).", "achievements",
    "https://www.instagram.com/newmancollegeofficial/", "commerce"))
ACH_KIND["ugc-net-jins-joy"] = "students"
SOURCE_LABEL["ugc-net-jins-joy"] = "Newman College on Instagram ↗"
DEPT_HIGHLIGHTS_ADD.setdefault("commerce", []).append("UGC NET qualified (2026): Jins Joy (MCom).")


# Vision, mission and core values of the college (Handbook & Calendar 2026–27, page 9)
VISION = "Transforming youth through holistic education for attaining global competency, moral integrity and social welfare"
MISSION = ["Inculcate skill-based education to attain academic excellence and competency",
           "Promote values, ethics and integrity in character to become morally upright social beings",
           "Encourage inclusiveness and spiritual vitality to serve the community and nation"]
CORE_VALUES = ["Trust in God", "Integrity of Character", "Pursuit of Excellence", "Social Commitment"]   # TIPS
VISION_CLOSING = ("The integral development of an individual is attained through academic excellence and professional competence, personal, "
                  "interpersonal and societal skills. The college is committed to its vision and mission in all its endeavours.")


# Newman News, the college e-newsletter (a Heyzine flipbook, linked from the college's post of 3 December 2025). Newest issue first.
NEWSLETTER = [("December 2025", "https://heyzine.com/flip-book/56c54edc2b.html")]


# Examination calendars and timetables for the current year (Examinations → Exam calendar). Put the file's address in the
# second field when it is uploaded, for example "/uploads/exams/internal-calendar-2026-27.pdf"; empty = "to be uploaded".
EXAM_DOCS_YEAR = "2026–27"
EXAM_DOCS = [
    ("Internal", "Internal examination calendar", ""),
    ("Internal", "Internal examination timetable", ""),
    ("External", "External (university) examination calendar", ""),
    ("External", "External (university) examination timetable", ""),
]


# ---------------------------------------------------------------- Clubs and forums of 2026–27 (Task Force, section VIII)
# Club descriptions from the Handbook & Calendar 2026–27 ("Extension Services", pp. 150–157), lightly edited; members come
# from committees_2627.py. Clubs with no description in the handbook show "To be added".
CLUBS_FULL += [
    ("Arts Club", [], ""), ("Film and Drama Club", [], ""), ("Folklore Club", [], ""), ("Photography Club", [], ""), ("Sports Club", [], ""),
    ("Newman Economic Forum", ["The forum of the Department of Economics for its curricular and co-curricular activities."], ""),
    ("Social Science Club", [], ""), ("Commerce Club", [], ""), ("Electoral Literacy Club", [], ""), ("Social Media Club", [], ""),
    ("Organic Farming Club", [], ""), ("Animal Lovers Club", [], ""), ("Centre for Indian Knowledge System", [], ""), ("Biodiversity Club", [], ""),
    ("Nature Club", [], ""), ("Forestry Club", [], ""), ("ASAP Kerala", [], ""),
    ("Newman Civil Service Forum", [], ""), ("Blood Donors Forum", [], ""),
]

CLUB_ABOUT = {
    "Quiz Club": "The Newman Quiz Club encourages students to widen their knowledge through competitive quizzing. It holds regular quiz competitions, workshops and interactive sessions on current affairs, history, science and general knowledge, and builds teamwork, quick thinking and intellectual curiosity.",
    "Science Club": "The Science Club develops scientific aptitude among young minds. High school students from in and around Thodupuzha are given basic training in scientific skills.",
    "Entrepreneur Development Club": "The ED Club, constituted as directed by the Department of Industries, Government of Kerala, aims to build an entrepreneurial culture among young people and to give them the skills, techniques and confidence they need.",
    "Catholic Students Movement (CSM)": "All Catholic students of the college are members of the CSM, and the Catholic members of the faculty are honorary members. The CSM organises programmes that build spiritual and moral values among its members.",
    "Arts Club": "The Newman Arts Club gives members opportunities to show their work at college events and art fairs, and promotes artistic expression on the campus. The Music Club and the Dance Club are its two main sub-clubs.",
    "Music Club": "The Newman Music Club celebrates music through collaboration and creativity. Students explore vocal, instrumental and contemporary styles, and work with local artists and music professionals. It is a sub-club of the Arts Club.",
    "Dance Club": "The Newman Dance Club is a lively hub for classical, contemporary and hip-hop dance. It holds regular classes, workshops and rehearsals, and its members perform at college events and competitions. It is a sub-club of the Arts Club.",
    "Debate Club": "The Newman Oratory and Debate Club builds public speaking and critical thinking. Members take part in structured debates, impromptu speaking and oratory competitions on contemporary issues, learning to research, argue and express their views clearly.",
    "Folklore Club": "The Newman Folklore Club holds workshops in traditional crafts, music and dance, so that students experience these art forms first-hand. Its folk festivals and community gatherings bring generations together.",
    "Tourism Club": "Through trips and excursions, members of the Newman Tourism Club experience new places first-hand. The club also holds sessions on travel tips, cultural etiquette and sustainable tourism.",
    "Film and Drama Club": "The Newman Film and Drama Club is a creative space for aspiring actors, directors and film-makers, who express themselves through film and theatre. The club organises film screenings and drama festivals that showcase the talents of its members.",
    "Bhoomithrasena Club": "Bhoomithrasena is an environmental initiative that promotes eco-friendly practices and sustainable living. Students take part in tree planting, waste management and the conservation of natural resources, and the programme runs workshops, awareness campaigns and clean-up drives.",
    "Forestry Club": "The Newman Forestry Club promotes forest conservation and sustainable environmental practice through tree planting, biodiversity preservation and awareness campaigns. It organises field trips, seminars and workshops on forest management and wildlife protection.",
    "Social Science Club": "The Newman Social Science Club is a platform for students interested in social, cultural and historical topics. It promotes critical thinking through discussions, seminars, debates, quizzes and field trips on contemporary social issues.",
    "Commerce Club": "The Newman Commerce Club lets students explore the world of business. Its workshops, competitions, seminars, guest lectures and industry visits build entrepreneurial skills and commercial awareness, and link classroom learning with business practice.",
    "Biodiversity Club": "The Newman Biodiversity Club raises awareness of the importance of biological diversity and natural ecosystems, through nature walks, species identification workshops and conservation campaigns on the local flora and fauna.",
    "Centre for Indian Knowledge System": "The Newman Centre for Indian Knowledge System explores and promotes India's traditional knowledge in fields such as language and culture. It organises seminars, workshops and research programmes on Ayurveda, yoga, art and classical literature, linking traditional knowledge with modern scholarship.",
    "Animal Lovers Club": "The Newman Animal Lovers Club promotes the welfare and protection of animals. Members volunteer at animal shelters, organise adoption events and raise awareness of animal welfare.",
    "Organic Farming Club": "The Newman Organic Farming Club promotes sustainable agriculture and the benefits of organic farming. Members grow produce in community gardens, and the club holds a monthly open sale of organic produce, Pachakudukka, for the college community.",
    "Nature Club": "The Nature Club helps students understand the need to keep the environment free from pollution, and takes them to places of scenic beauty to enjoy nature.",
    "Electoral Literacy Club": "Electoral Literacy Clubs are set up under the Election Commission of India's voter-education programme to make young people aware of their electoral rights and of how to register and vote.",
    "ASAP Kerala": "ASAP Kerala (Additional Skill Acquisition Programme) is a Government of Kerala programme that offers skill courses to students alongside their studies.",
}

# Groups on the Campus life page (as in the Task Force: cultural clubs, domain clubs; then forums and student bodies)
CLUB_GROUPS = [
    ("Cultural clubs", ["Arts Club", "Music Club", "Dance Club", "Film and Drama Club", "Folklore Club", "Photography Club", "Sports Club", "Quiz Club",
                        "Debate Club", "Spoken English Club", "Science Club", "Newman Economic Forum", "Tourism Club", "Road Safety Club", "Bhoomithrasena Club"]),
    ("Domain clubs", ["Social Science Club", "Commerce Club", "Electoral Literacy Club", "Social Media Club", "Organic Farming Club", "Animal Lovers Club",
                      "Centre for Indian Knowledge System", "Biodiversity Club", "Nature Club", "Forestry Club", "ASAP Kerala"]),
    ("Forums and student bodies", ["Student Union", "Catholic Students Movement (CSM)", "Entrepreneur Development Club", "Newman Civil Service Forum", "Blood Donors Forum"]),
]

# --------------------------------------------------------------------------
# Instagram review of 29 November 2026: posters read for the year to date (names and details as printed on the posters)
# --------------------------------------------------------------------------
# Scholarship and fellowship winners, newest first: (scholarship, awarded by, amount, month, [(name, programme)], instagram code)
SCHOLARSHIP_WINNERS = [
    ("INSPIRE Scholarship for Higher Education (SHE)", "Department of Science and Technology, Government of India", "₹3 lakh", "March 2026",
     [("Nasrin Fathima", "II BSc Physics (Honours)")], "DWDx69ujywa"),
    ("Chief Minister's Vidyarthi Prathibha Puraskaram 2025–26", "Government of Kerala", "₹1 lakh each", "March 2026",
     [("Lakshmi T. S.", "BSc Botany, 2020–23"), ("Amrutha Money", "BSc Physics, 2020–23"), ("Mariatte Mathew", "BA English, 2020–23"),
      ("Riya Raigin", "BA English, 2020–23"), ("Krishnendhu P. Raj", "BCom Finance and Taxation (Regular), 2020–23"),
      ("Aiswarya Babu", "BCom Finance and Taxation (Regular), 2020–23"), ("Renju Rajan", "BCom Finance and Taxation (Regular), 2020–23"),
      ("Deena Benny", "BCom Finance and Taxation (Regular), 2020–23"), ("Srinath Suresh", "BA English, 2021–24"),
      ("Abin Sunil", "BSc Mathematics, 2021–24"), ("Siyana Saidu", "BSc Zoology, 2021–24"), ("Arya P. K.", "BCom Co-operation, 2021–24"),
      ("Anakha Unni", "BCom Computer Applications, 2021–24")], "DV-XHxgD-9D"),
    ("Reliance Foundation Scholarship", "Reliance Foundation", "₹1.5 lakh", "March 2026", [("Neeraja Sreejith", "BA Economics (Honours)")], "DWQREZLjyiq"),
    ("Ravi Pillai Academic Excellence Scholarship", "", "₹1,00,000", "February 2026", [("Vandhana Vijayan", "First-year BCom (Regular)")], "DUn55KUj4kt"),
    ("Chief Minister's Research Fellowship for Minorities", "Government of Kerala", "₹7,20,000 each", "February 2026",
     [("Fathima Begum", "PhD scholar in English (guide: Dr. Bijimol Thomas)"), ("Jerin Jose", "PhD scholar in English (guide: Dr. Bijimol Thomas)"),
      ("Mathews Saji", "PhD scholar in Commerce (guide: Dr. Boney Bose)")], "DUn6HhLD5PL"),
    ("Chief Minister's Research Fellowship", "Government of Kerala", "₹15,000 a month for three years", "January 2026",
     [("Shanthal Denny", "PhD scholar in Commerce"), ("Anupama Sukumaran", "PhD scholar in Commerce")], "DcxuSJTvU5k"),
]
# National Scholarship for Postgraduate Studies (UGC, through the National Scholarship Portal): Newman College students in the
# official merit lists (searched 30 November 2026). The scheme began in 2023–24; no 2025–26 list had been published.
_UGC = "https://www.ugc.gov.in/pdfnews/"
SCHOLARSHIP_WINNERS += [
    ("National Scholarship for Postgraduate Studies 2024–25", "University Grants Commission, Government of India (provisional merit list)",
     "₹15,000 a month for two years", "October 2025",
     [("Amanda James", "MSc Mathematics"), ("Maria Joju", "MSc Mathematics"), ("Asna Navas", "MSc Chemistry"), ("Athira Baiju", "MA Economics"),
      ("Jismy Jose", "MA English"), ("Snehamol Mathew", "MA English"), ("Sona Sojan", "MA English"), ("Sara Raju Abraham", "MCom")],
     [("Science merit list", _UGC + "6733143_Provisional-Merit-List-AY-2024-25-Science.pdf"),
      ("Humanities merit list", _UGC + "8746690_Provisional-Merit-List-AY-2024-25-Humanities-and-Social-Science.pdf")]),
    ("National Scholarship for Postgraduate Studies 2023–24", "University Grants Commission, Government of India",
     "₹15,000 a month for two years", "March 2025",
     [("Fathima Hameed", "MSc Chemistry"), ("Sreelakshmi V. S.", "MSc Mathematics"), ("Neenu Biju", "MA English"), ("Ayona George", "MA English")],
     [("Science merit list", _UGC + "5304925_List-of-Selected-Candidates-in-Science-NSPGS-for-AY-2023-24.pdf"),
      ("Humanities merit list", _UGC + "8148676_List-of-Selected-Candidates-in-Humanities-NSPGS-for-AY-2023-24.pdf")]),
]
for _s, _h in [
    ("mathematics", "UGC National Scholarship for Postgraduate Studies: Sreelakshmi V. S. (2023–24), and Amanda James and Maria Joju (2024–25), MSc Mathematics."),
    ("chemistry", "UGC National Scholarship for Postgraduate Studies: Fathima Hameed (2023–24) and Asna Navas (2024–25), MSc Chemistry."),
    ("english", "UGC National Scholarship for Postgraduate Studies: Neenu Biju and Ayona George (2023–24), and Jismy Jose, Snehamol Mathew and Sona Sojan (2024–25), MA English."),
    ("economics", "UGC National Scholarship for Postgraduate Studies 2024–25: Athira Baiju (MA Economics)."),
    ("commerce", "UGC National Scholarship for Postgraduate Studies 2024–25: Sara Raju Abraham (MCom)."),
]:
    DEPT_HIGHLIGHTS_ADD.setdefault(_s, []).append(_h)
DEPT_HIGHLIGHTS_ADD.setdefault("mathematics", []).append("Chief Minister's Vidyarthi Prathibha Puraskaram 2025–26 (₹1 lakh): Abin Sunil (BSc Mathematics, 2021–24).")
for _s, _h in [
    ("physics", "INSPIRE Scholarship for Higher Education (SHE), ₹3 lakh (2026): Nasrin Fathima (II BSc Physics Honours)."),
    ("physics", "Chief Minister's Vidyarthi Prathibha Puraskaram 2025–26 (₹1 lakh): Amrutha Money (BSc Physics, 2020–23)."),
    ("botany", "Chief Minister's Vidyarthi Prathibha Puraskaram 2025–26 (₹1 lakh): Lakshmi T. S. (BSc Botany, 2020–23)."),
    ("english", "Chief Minister's Vidyarthi Prathibha Puraskaram 2025–26 (₹1 lakh): Mariatte Mathew and Riya Raigin (BA English, 2020–23) and Srinath Suresh (BA English, 2021–24)."),
    ("english", "Chief Minister's Research Fellowship for Minorities, ₹7,20,000 each (2026): Fathima Begum and Jerin Jose, PhD scholars guided by Dr. Bijimol Thomas."),
    ("commerce", "Chief Minister's Vidyarthi Prathibha Puraskaram 2025–26 (₹1 lakh): Krishnendhu P. Raj, Aiswarya Babu, Renju Rajan and Deena Benny (BCom Finance and Taxation, 2020–23)."),
    ("commerce", "Ravi Pillai Academic Excellence Scholarship, ₹1,00,000 (2026): Vandhana Vijayan (first-year BCom)."),
    ("commerce", "Chief Minister's Research Fellowship for Minorities, ₹7,20,000 (2026): Mathews Saji, PhD scholar guided by Dr. Boney Bose."),
    ("zoology", "Chief Minister's Vidyarthi Prathibha Puraskaram 2025–26 (₹1 lakh): Siyana Saidu (BSc Zoology, 2021–24)."),
    ("commerce-self-financing", "Chief Minister's Vidyarthi Prathibha Puraskaram 2025–26 (₹1 lakh): Arya P. K. (BCom Co-operation) and Anakha Unni (BCom Computer Applications), 2021–24."),
    ("economics", "Reliance Foundation Scholarship, ₹1.5 lakh (2026): Neeraja Sreejith (BA Economics Honours)."),
]:
    DEPT_HIGHLIGHTS_ADD.setdefault(_s, []).append(_h)

# Publications: better details read from the posters, and posts not listed before
_PUB_FIX = {
    "DRd8eROj0gx": ("Bitty Joseph, C. Annmary, T. R. Anju, N. J. Simi, S. Bharathi Bernadsha, V. V. Ison",
                    "Eco-friendly nitrogen-doped carbon dots from Sauropus androgynus leaf extract: a sustainable tool for mung bean germination, bioimaging and tissue culture enhancement",
                    "Nanoscale (Royal Society of Chemistry; impact factor 5.1)"),
    "DbNEsA9PW8D": ("Krishnakumar M. V., Xavier Kurian P., Ratheesh E. R., Sandhyamol V. S., Sandeep Sabu",
                    "Article in The Fragile Web: Climate Change, Biodiversity, Ecosystem Health and Sustainability (edited by Brilliant R. and Vincy M. V.)", ""),
}
INSTA_PUBS[:] = [(_PUB_FIX[x[5]][0], _PUB_FIX[x[5]][1], _PUB_FIX[x[5]][2]) + x[3:] if x[5] in _PUB_FIX else x for x in INSTA_PUBS]
INSTA_PUBS += [
    ("Saju Abraham, Princy Jacob, Krishnakumar M. V., Xavier Kurian P., Bany Joy, Deepa Abraham, Ratheesh E. R., Sandhyamol V. S., Sandeep Sabu",
     "Articles in Navigating the Future: Integrating Ecology, Sustainable Development and Global Economic Growth (edited by Dr. Krishnakumar M. V., Mr. Xavier Kurian P. and Dr. Bany Joy)",
     "", "2026", "economics", "DUalYHoD_Oo", ["Dr. Princy Jacob", "Dr. Krishnakumar M. V.", "Dr. Xavier Kurian P.", "Dr. Bany Joy", "Ms. Deepa Abraham", "Dr. Ratheesh E. R.", "Ms. Sandhya Mol V. S.", "Mr. Sandeep Sabu"], "2026-02-06"),
    ("Jaiby Cyriac (editor)", "Edited textbook for the fourth-semester elective course of the FYUGP BSc Botany (Honours)", "", "2025", "botany", "DRylwznj1_V", ["Dr. Jaiby Cyriac"], "2025-12-03"),
]

# Patents
IPR["achievements"] = [("Patent awarded to Dr. Sr. Mariat George, Department of Botany & Biotechnology, for “An AI-Driven System for Real-Time Vehicular Horn Detection and Urban Noise Control” (February 2026)."
                        if x.startswith("Patent secured by Dr. Sr. Mariat George") else x) for x in IPR["achievements"]] + [
    "Indian patent by Dr. Sr. Simi N. J., Department of Physics, “Multifunctional UV-protective fluorescent nanocomposite coating for automotive interior surfaces”, published and registered (July 2026)."]
FAC_UPDATES[:] = [((n, f, "Patent “An AI-Driven System for Real-Time Vehicular Horn Detection and Urban Noise Control” published (February 2026).")
                   if (n, f, t) == ("Dr. Sr. Mariat George", "awards", "Patent published (February 2026).") else (n, f, t)) for n, f, t in FAC_UPDATES]
FAC_UPDATES += [
    ("Dr. Sr. Simi N. J.", "awards", "Indian patent “Multifunctional UV-protective fluorescent nanocomposite coating for automotive interior surfaces”, published and registered (July 2026)."),
    ("Dr. Beena Deepthi Louis", "awards", "Awarded the PhD (viva voce, July 2026)."),
    ("Dr. Ratheesh E. R.", "awards", "Awarded the PhD (thesis defended, July 2026)."),
    ("Dr. Xavier Kurian P.", "awards", "Awarded the PhD by Mahatma Gandhi University (thesis defended, September 2026) for the thesis “Rural tourism and its impact on rural development: an analysis of Idukki district, Kerala”."),
    ("Dr. Sr. Leena P. Kuriakose", "awards", "Awarded the PhD by Christ University (2026)."),
    ("Capt. Prageesh C. Mathew", "roles", "Vice-Principal, Newman College (from June 2026)."),
    ("Mr. Biju Peter", "roles", "Member, Academic Council of Mahatma Gandhi University (2026)."),
    ("Dr. Sr. Bincy C. J.", "roles", "Research Guide in Malayalam, PG & Research Department of Malayalam, Nirmala College, Muvattupuzha (Mahatma Gandhi University, June 2026)."),
    ("Dr. Jerome K. Jose", "roles", "Research Guide in English, Mahatma Gandhi University (March 2026)."),
    ("Dr. George Sebastian", "other", "Panellist at the national conference of St. Teresa's College, Ernakulam (December 2025)."),
]

# Posts not listed before: achievements, research milestones and events
INSTA_MORE += [
    ("2026-11-29", "mgu-taekwondo-silver-bronze", "Silver and bronze at the MG University Inter-Zone Taekwondo Championship",
     "Aby Roy Kokkattu won the silver medal and Rihan Nivas the bronze medal at the Mahatma Gandhi University Inter-Zone Taekwondo Championship 2026–27, held at Kuriakose Gregorios College, Pampady, on 24 and 25 November 2026.", "achievements", "DgVL4-AvHbU", ""),
    ("2026-11-27", "senior-national-tug-of-war-gold-palghar", "Gold at the Senior National Tug of War Championships, Palghar",
     "Eight Newman students were in the team that won the gold medal at the 39th Senior Tug of War National Championships (Outdoor and Beach, for men and women), the Pt. Gautam Kaul Cup 2026–27, held at Palghar, Maharashtra, from 25 to 28 November 2026: Devika Biju, Ajina K. K., Angel Paul, Reshma T. B. and Anishma Manoj (first-year BA History), Ashmi Theresa Shaji (third-year BSc Psychology), Sara Nazrin K. A. (third-year BA History) and Alfiya C. S. (third-year BA Economics).", "achievements", "DgPwor_v-yk", "history"),
    ("2026-11-26", "capacity-building-biology-teachers", "Two-day capacity building programme for higher secondary biology teachers",
     "The Department of Botany and Biotechnology held a two-day capacity building programme for higher secondary school biology teachers on 26 and 27 November 2026, with the support of the National Academy of Sciences, India (Kerala Chapter). V. Rev. Msgr. Dr. Pius Malekandathil, Manager, inaugurated it, and Rev. Fr. Mathew M. Mundackal, Secretary of the Corporate Educational Agency, Diocese of Kothamangalam, gave the keynote address. Sessions were held in Pannakkottil Hall and the Biotechnology and Cell and Molecular Biology laboratories.", "events", "DgMN8JOvHUa", "botany"),
    ("2026-11-24", "idukki-oral-history-repository", "Idukki Oral History Repository inaugurated",
     "Hon. Minister Adv. Sunny Joseph inaugurated the Idukki Oral History Repository at Newman College. The repository will document, preserve and share the stories, lived experiences and historical memories of Idukki for future generations.", "events", "DgHMXwMvGsh", "history"),
    ("2026-11-24", "psychology-interaction-with-professionals", "The Psychology Beyond Theories: an interaction with professionals",
     "The Department of Psychology, in association with Men's Mental Health Month, held an interaction with professionals on 24 November 2026 in Mar Pothanamuzhy Hall, with Atheena Roy (co-founder, Chitham; behavioural therapist, Noha Clinic, Ernakulam) and Merina Mercy Raju (founder, Chitham; behavioural therapist, Thrive Developmental Centre, Muvattupuzha).", "events", "DgG59FivScZ", "psychology"),
    ("2026-09-07", "phd-xavier-kurian", "Dr. Xavier Kurian P. defends his PhD thesis",
     "Xavier Kurian P., Head of the Department of Economics, successfully defended his PhD thesis, “Rural tourism and its impact on rural development: an analysis of Idukki district, Kerala”, which he had submitted to Mahatma Gandhi University in June 2026.", "achievements", "Dc-7kb3y6G9", "economics"),
    ("2026-08-13", "speed-ranking-national-skating-medals", "Two golds and two silvers at the 13th Speed Ranking National Championship",
     "Anjala Parveen Nizar (first-year BA English) won gold in the 500 m rink and 5 km rink point-to-point races, and silver in the 1-lap road and 1000 m rink races, at the 13th Speed Ranking National Championship 2026, held in Pondicherry from 30 July to 2 August 2026.", "achievements", "Db99MogPp2z", "english"),
    ("2026-07-28", "cma-acca-commerce-results", "Commerce students clear the CMA Foundation and ACCA papers",
     "Students of the PG and Research Department of Commerce cleared professional examinations with 100% results. CMA India Foundation: Nelvin P., Tom Biju, Sai Gaayatry Nair, Premitha Suresh, Beema Haseena and Lakshmi Priya K. A. ACCA papers: Mebil Benni, Sumith S., Jerin Jenish, Najiya Nazrine, Liya Sebastian, Krishnendhu P. J., Parvathi Sanal, Mariya Thomas, Adhil Abi and Delpheena Biju.", "achievements", "DbVbY4Tvh5O", "commerce"),
    ("2026-07-28", "phd-beena-deepthi-louis", "Dr. Beena Deepthi Louis awarded PhD",
     "Beena Deepthi Louis, Assistant Professor in the Department of Commerce, successfully defended her PhD thesis at the viva voce.", "achievements", "DbVWAa1PJw8", "commerce"),
    ("2026-07-28", "simi-patent-uv-protective-coating", "Indian patent for Dr. Sr. Simi N. J.",
     "Dr. Sr. Simi N. J., Assistant Professor in the Department of Physics, has had her Indian patent “Multifunctional UV-protective fluorescent nanocomposite coating for automotive interior surfaces” published and registered.", "achievements", "DbVNqQSvwYe", "physics"),
    ("2026-07-02", "phd-ratheesh-e-r", "Dr. Ratheesh E. R. defends his PhD thesis",
     "Ratheesh E. R. of the Department of Economics successfully defended his PhD thesis.", "achievements", "DaScEnpPgFM", "economics"),
    ("2026-06-11", "bincy-research-guide-malayalam", "Dr. Sr. Bincy C. J. recognised as a research guide",
     "Dr. Sr. Bincy C. J., Head of the Department of Malayalam, was recognised by the Syndicate of Mahatma Gandhi University as a Research Guide in Malayalam at the PG and Research Department of Malayalam, Nirmala College, Muvattupuzha (order of 6 June 2026).", "achievements", "DZcEIeXPtkW", "malayalam"),
    ("2026-06-01", "phd-leena-p-kuriakose", "Dr. Sr. Leena P. Kuriakose awarded PhD by Christ University",
     "Dr. Sr. Leena P. Kuriakose of the Department of English was conferred the doctoral degree by Christ University.", "achievements", "DZCssh0vybu", "english"),
    ("2026-06-01", "prageesh-vice-principal", "Capt. Prageesh C. Mathew appointed Vice-Principal",
     "Prageesh C. Mathew, Head of the Department of Commerce and the college's NCC officer, was appointed Vice-Principal.", "news", "DZCcAsVvXg4", "commerce"),
    ("2026-04-28", "subin-jose-wayanad-landslide-study", "Research by Dr. Subin Jose in the news",
     "A study with Dr. Subin Jose, Assistant Professor in the Department of Physics, was reported in the press under the headline “Warm pool in Arabian Sea triggered 2024 Wayanad landslide, says study”.", "research", "DXqW7AzD1zL", "physics"),
    ("2026-04-19", "inter-university-tug-of-war-mgu", "In the MG University teams at the All Kerala Inter-University Tug of War Championship",
     "Sara Nazrin K. A. (second-year BA History) was in the MG University women's team that were runners-up, and Crispos Johney (first-year BA History) and Aloshin Simon (first-year MCom) were in the men's team (640 kg) that won second runners-up, at the All Kerala Inter-University Tug of War Championship.", "achievements", "DXUC_esDxTH", "history"),
    ("2026-03-22", "jerome-research-guide-english", "Dr. Jerome K. Jose recognised as a research guide in English",
     "Dr. Jerome K. Jose, Head and Associate Professor in the Department of English, was recognised as a Research Guide in English by Mahatma Gandhi University.", "achievements", "DWK6Pi9D61V", "english"),
    ("2026-03-19", "inspire-she-nasrin-fathima", "INSPIRE Scholarship for Higher Education for Nasrin Fathima",
     "Nasrin Fathima (second-year BSc Physics Honours) was selected for the INSPIRE Scholarship for Higher Education (SHE), worth ₹3 lakh.", "achievements", "DWDx69ujywa", "physics"),
    ("2026-03-19", "karishma-best-paper-award", "Best Paper Presentation Award for Karishma Suresh",
     "Karishma Suresh, research scholar in English (guide: Dr. George Sebastian), won the Best Paper Presentation Award at the National Research Conference and Kerala Higher Education Expo 2026.", "achievements", "DWDyHlnj7ln", "english"),
    ("2026-03-17", "cm-vidyarthi-prathibha-puraskaram-2025-26", "Thirteen students win the Chief Minister's Vidyarthi Prathibha Puraskaram",
     "Thirteen graduates of the college won the Chief Minister's Vidyarthi Prathibha Puraskaram 2025–26, a scholarship of ₹1 lakh each. 2020–23 batch: Lakshmi T. S. (BSc Botany), Amrutha Money (BSc Physics), Mariatte Mathew and Riya Raigin (BA English), and Krishnendhu P. Raj, Aiswarya Babu, Renju Rajan and Deena Benny (BCom Finance and Taxation). 2021–24 batch: Srinath Suresh (BA English), Abin Sunil (BSc Mathematics), Siyana Saidu (BSc Zoology), Arya P. K. (BCom Co-operation) and Anakha Unni (BCom Computer Applications).", "achievements", "DV-XHxgD-9D", ""),
    ("2026-02-26", "biju-peter-mgu-academic-council", "Prof. Biju Peter elected to the MG University Academic Council",
     "Prof. Biju Peter, Vice-Principal and Head of the Department of Chemistry, was elected to the Academic Council of Mahatma Gandhi University.", "achievements", "DVOmpwUj7Xj", "chemistry"),
    ("2026-02-23", "rose-mary-jose-oral-presentation-prize", "Second prize for best oral presentation at AOSMC",
     "Rose Mary Jose of the Department of Biotechnology won second prize for the best oral presentation at the International e-Conference on Advances in Organic Synthesis and Medicinal Chemistry (AOSMC), mentored by Dr. Anju T. R.", "achievements", "DVFyub6j5k9", "biotechnology"),
    ("2026-02-16", "phd-defence-rubiah-m-h", "PhD open defence: Rubiah M. H. (Chemistry)",
     "Rubiah M. H., research scholar in Chemistry, completed her PhD open defence. She is the first scholar of her guide, Dr. Bejoy Thomas, and the second doctoral candidate of the Research Department of Chemistry.", "research", "DU0w9x7jwLN", "chemistry"),
    ("2026-02-11", "cm-research-fellowship-minorities", "Chief Minister's Research Fellowship for Minorities for three PhD scholars",
     "Fathima Begum and Jerin Jose (research scholars in English, guided by Dr. Bijimol Thomas) and Mathews Saji (research scholar in Commerce, guided by Dr. Boney Bose) were awarded the Chief Minister's Research Fellowship for Minorities, worth ₹7,20,000 each.", "achievements", "DUn6HhLD5PL", ""),
    ("2026-02-11", "ravi-pillai-scholarship", "Ravi Pillai Academic Excellence Scholarship for Vandhana Vijayan",
     "Vandhana Vijayan (first-year BCom, Regular) was selected for the Ravi Pillai Academic Excellence Scholarship, worth ₹1,00,000.", "achievements", "DUn55KUj4kt", "commerce"),
    ("2026-02-10", "phd-defence-reeba-mary-cherian", "PhD open defence: Reeba Mary Cherian (Chemistry)",
     "Reeba Mary Cherian, research scholar in the PG and Research Department of Chemistry, completed her PhD open defence, guided by Dr. Cintil Jose Chirayil.", "research", "DUlYCR3j01D", "chemistry"),
    ("2026-02-07", "phd-anitha-thomas-commerce", "Dr. Anitha Thomas completes her PhD in Commerce",
     "Anitha Thomas successfully completed her PhD in Commerce.", "achievements", "DUdcPM_Dxhi", "commerce"),
    ("2025-12-18", "all-kerala-tug-of-war-mixed-third", "Third place in the All Kerala Tug of War (Mixed) Competition",
     "The Newman College tug of war team won third place in the All Kerala Tug of War (Mixed) Competition at Morning Star College, Angamaly, on 16 December 2025.", "achievements", "DSaSRMFj6WZ", "physical-education"),
    ("2025-12-18", "mgu-baseball-third-2025", "Third place in the MG University Inter-Collegiate Baseball Championship",
     "Newman College won third place in the Mahatma Gandhi University Inter-Collegiate Baseball Championship.", "achievements", "DSaR79wj9TB", "physical-education"),
    ("2025-12-17", "csm-handwritten-bible", "CSM handwritten Bible published",
     "Bishop Mar George Madathikandathil published the complete handwritten Bible, the work of 449 members of Newman College (121 teachers and administrative staff, and 328 students), undertaken by the Catholic Students Movement (CSM), on 17 December 2025.", "events", "DSZM9Pbj0Rd", ""),
    ("2025-12-01", "anju-best-innovation-ambassador", "Dr. Anju T. R. named Best Innovation Ambassador",
     "Dr. Anju T. R. was named Best Innovation Ambassador at the IIC Meet of AICTE, Ministry of Education, Government of India.", "achievements", "DRtPj2xj4nm", "biotechnology"),
]
ACH_KIND.update({
    "mgu-taekwondo-silver-bronze": "sports", "senior-national-tug-of-war-gold-palghar": "sports", "phd-xavier-kurian": "faculty",
    "speed-ranking-national-skating-medals": "sports", "cma-acca-commerce-results": "students", "phd-beena-deepthi-louis": "faculty",
    "simi-patent-uv-protective-coating": "faculty", "phd-ratheesh-e-r": "faculty", "bincy-research-guide-malayalam": "faculty",
    "phd-leena-p-kuriakose": "faculty", "inter-university-tug-of-war-mgu": "sports",
    "jerome-research-guide-english": "faculty", "inspire-she-nasrin-fathima": "students", "karishma-best-paper-award": "students",
    "cm-vidyarthi-prathibha-puraskaram-2025-26": "students", "biju-peter-mgu-academic-council": "faculty", "rose-mary-jose-oral-presentation-prize": "students",
    "cm-research-fellowship-minorities": "students", "ravi-pillai-scholarship": "students", "phd-anitha-thomas-commerce": "faculty",
    "all-kerala-tug-of-war-mixed-third": "sports", "mgu-baseball-third-2025": "sports", "anju-best-innovation-ambassador": "faculty",
    "reliance-foundation-scholarship": "students", "cm-research-fellowship-commerce": "students",
})

# Clubs and forums that had no description, or only one sentence (written for the site; no dates or figures claimed)
CLUB_ABOUT.update({
    "Photography Club": "The Newman Photography Club brings together students who enjoy taking pictures, from beginners with a phone camera to those with their own equipment. Members learn composition, light and editing through workshops and photo walks on the campus and beyond, and they help to record college events.",
    "Sports Club": "The Sports Club works with the Department of Physical Education to involve as many students as possible in games and fitness, not only those in the college teams. It encourages regular play in the indoor stadium and on the ground, and helps to organise inter-departmental competitions.",
    "Spoken English Club": "The Spoken English Club helps students speak English with ease and confidence. Through conversation practice, role plays, short talks and group discussions in a friendly setting, members build the fluency they need for interviews, presentations and everyday use.",
    "Newman Economic Forum": "The Newman Economic Forum is the forum of the Department of Economics for its curricular and co-curricular activities. Through talks, discussions, quizzes and visits, it helps students connect what they learn in class with economic questions facing Kerala and India.",
    "Road Safety Club": "The Road Safety Club makes students aware of safe and responsible road use. Through awareness talks, campaigns and observances, it promotes helmet and seat-belt use, care for pedestrians and respect for traffic rules among students and the wider community.",
    "Electoral Literacy Club": "Electoral Literacy Clubs are set up under the Election Commission of India's voter-education programme to make young people aware of their electoral rights and of how to register and vote. The club encourages first-time voters to enrol, and Newman students took part in the 2026 quizzes on elections and democracy held with SVEEP, Idukki.",
    "Social Media Club": "The Social Media Club gives students hands-on experience of creating content for the college's social media pages. Members photograph, film, write and design posts about events and achievements, and learn to use social media responsibly.",
    "Biodiversity Club": "The Newman Biodiversity Club raises awareness of the importance of biological diversity and natural ecosystems, through nature walks, species identification workshops and conservation campaigns on the local flora and fauna. The herbal and butterfly gardens on the campus give members a place to observe and learn throughout the year.",
    "Nature Club": "The Nature Club helps students understand the need to keep the environment free from pollution, and takes them to places of scenic beauty to enjoy nature. Its activities encourage simple everyday habits that protect the environment, on the campus and at home.",
    "ASAP Kerala": "ASAP Kerala (Additional Skill Acquisition Programme) is a Government of Kerala programme that offers skill courses to students alongside their studies. The courses aim to improve employability through training in communication, information technology and job-specific skills.",
    "Student Union": "The College Union is the elected body of the students of Newman College, chosen every year in elections conducted by the college. It represents students' views to the college, and organises the arts festival, the college magazine and other student activities.",
    "Entrepreneur Development Club": "The ED Club, constituted as directed by the Department of Industries, Government of Kerala, aims to build an entrepreneurial culture among young people and to give them the skills, techniques and confidence they need. Its fairs, training programmes and small ventures let students try out business ideas while still at college.",
    "Newman Civil Service Forum": "The Newman Civil Service Forum guides students who hope to join the civil services. It introduces students to the examinations of the Union Public Service Commission and the Kerala Public Service Commission, and supports aspirants with orientation, guidance on preparation and discussion of current affairs.",
    "Blood Donors Forum": "The Blood Donors Forum brings together students and staff who are willing to donate blood, so that help can be found quickly when a patient needs it. It promotes voluntary, unpaid blood donation through awareness programmes and donation camps.",
})

# ---------------------------------------------------------------- MG University syllabi (checked 30 November 2026)
# The MGU-UGP (Honours) syllabus for each programme, 2024 admission onwards, from https://cap.mgu.ac.in/mguugp/syllabus.jsp.
# Each link was opened to confirm the programme and year. Amendments for later semesters are listed on the same MGU page.
MGU_UGP_PAGE = "https://cap.mgu.ac.in/mguugp/syllabus.jsp"
_MS = "https://cap.mgu.ac.in/SYLLABUS/FILEuofile"
MGU_SYLLABUS = {
    "english": [("BA (Hons) English", _MS + "20_06_24_08_17_49.pdf")],
    "malayalam": [("BA (Hons) Malayalam", _MS + "24_06_24_06_03_57.pdf")],
    "hindi": [("BA (Hons) Hindi", _MS + "24_06_24_06_00_09.pdf")],
    "economics": [("BA (Hons) Economics", _MS + "24_06_24_06_01_24.pdf")],
    "history": [("BA (Hons) History", _MS + "18_06_24_04_34_17.pdf")],
    "political-science": [("BA (Hons) Political Science", _MS + "16_06_24_03_12_16.pdf")],
    "mathematics": [("BSc (Hons) Mathematics", _MS + "21_06_24_11_03_16.pdf"), ("BSc (Hons) Statistics", _MS + "21_06_24_11_06_05.pdf")],
    "physics": [("BSc (Hons) Physics", _MS + "22_06_24_11_11_47.pdf")],
    "chemistry": [("BSc (Hons) Chemistry", _MS + "21_06_24_11_04_55.pdf")],
    "botany": [("BSc (Hons) Botany", _MS + "22_06_24_11_10_49.pdf")],
    "zoology": [("BSc (Hons) Zoology", _MS + "21_06_24_11_02_31.pdf")],
    "psychology": [("BSc (Hons) Psychology", _MS + "03_06_24_11_21_28.pdf")],
    "commerce": [("BCom (Hons)", _MS + "22_06_24_11_10_28.pdf")],
    "commerce-self-financing": [("BCom (Hons)", _MS + "22_06_24_11_10_28.pdf")],
}


# BSc Statistics syllabus removed (30 November 2026)
MGU_SYLLABUS["mathematics"] = [x for x in MGU_SYLLABUS["mathematics"] if "Statistics" not in x[0]]


# ------------------------------------------------------------------ Patents
# One list for the Research page, the Innovation page (IPR Cell) and each department's Research tab, in two groups
# (college, 12 December 2026): patents granted, and patents published (applications published in the Patent Office
# Journal). Only Dr. Anu Mary Joseph's patent has been granted so far; the others are published.
# To add a patent, add one line: status "granted" or "published", the teacher, the department, the title, the patent or
# application number (or ""), and the month and year.
PATENTS = [
    ("granted", "Dr. Anu Mary Joseph", "chemistry", "Stable free-radical-assisted devulcanisation of rubber", "Indian Patent No. 370393", ""),
    ("published", "Dr. Sr. Mariat George", "botany", "An AI-Driven System for Real-Time Vehicular Horn Detection and Urban Noise Control", "", "February 2026"),
    ("published", "Dr. Sr. Simi N. J.", "physics", "Multifunctional UV-protective fluorescent nanocomposite coating for automotive interior surfaces", "", "July 2026"),
] + [("published", "Dr. Souji S.", "zoology", t, no, f"{_MON[d[5:7]]} {d[:4]}") for d, t, st, no, c in sorted(SOUJI_PATENTS)]
# Granted patents still to be added, when the college sends their details:
#   ("granted", "Dr. Bany Joy", "zoology", "<title>", "<patent number>", "<month year>"),
#   ("granted", "Dr. Jaiby Cyriac", "botany", "<title>", "<patent number>", "<month year>"),
IPR["achievements"] = [x for x in IPR["achievements"] if "atent" not in x]   # the patents are listed from PATENTS


# ------------------------------------------------------------------ The college's policies
# Newman College Policies (June 2022, revised): one PDF of 39 policies, sent by the college on 12 December 2026 (the
# same document as the copy already on the site). Its own page numbers, from its index; the PDF has six front pages, so
# a policy on page n of the document is on page n + 6 of the PDF.
POLICIES_PDF = "assets/uploads/2023/12/Newman-College-Policies.pdf"
POLICIES_FRONT_PAGES = 6
POLICIES = [
    ("Governance Policy", 1), ("Welfare Policy", 11), ("Finance Policy", 14), ("Human Resource (HR) Policy", 17),
    ("E-Governance Policy", 21), ("Professional Development Grant for Faculty", 24), ("Policy on Quality Assurance", 27),
    ("Code of Conduct Policy", 31), ("Anti-Ragging Policy", 42), ("Policy on Prevention of Sexual Harassment", 48),
    ("Policy on Grievance Redressal Mechanism", 54), ("Divyangjan Policy", 59), ("Gender Equality Policy", 62),
    ("Safety and Security Policy", 64), ("Student Support Policy", 68), ("Scholarships and Freeships Policy", 72),
    ("Library Policy", 85), ("Mentoring Policy", 90), ("Remedial Coaching Policy", 95),
    ("Certificate/Value Added/Skill Based Courses Policy", 96), ("Outcome Based Education (OBE) Policy", 99),
    ("Assessment and Evaluation Policy", 102), ("Career Guidance and Placement Policy", 105), ("Research Policy", 107),
    ("Extension and Outreach Policy", 110), ("Consultancy Policy", 113), ("Corporate and Industry Collaboration Policy", 117),
    ("Green Campus and Environment Policy", 119), ("Policy on Ban on Single-Use Plastics", 122),
    ("Policy on Restricted Entry of Automobiles", 123), ("Policy on Use of Bicycles/Electric/Shared Vehicles", 124),
    ("Environmental and Energy Policy", 125), ("Water Management Policy", 127), ("Waste Management Policy", 129),
    ("Food Management Policy", 131), ("Health and Fitness Policy", 133), ("Alumni Relations Policy", 135),
    ("Infrastructure Policy", 137), ("Information Technology (IT) Policy", 141),
]
# The Research Policy (document pages 107–109), shown on the Research page as written, with the spelling of the
# college's name and a few typing slips put right.
RESEARCH_POLICY = {
    "preface": "One among the best colleges in Kerala, Newman College Thodupuzha serves students from the rural district of "
               "Idukki, many of whom come from agrarian societies. The college's mission is to create a space where faculty "
               "and students are free to pursue their own research interests, and is one of the first to do so in the field "
               "of higher education. The College is dedicated to advancing Research Culture by providing a learning "
               "environment that fully safeguards students' rights to freedom of inquiry, thought, expression, and "
               "publication. The college uses a research-based pedagogical teaching approach at the undergraduate and "
               "graduate levels in an effort to foster a culture of inquiry based learning across the institution.",
    "policy": "The most important goal of Newman College's Research Policy is to foster an environment that is conducive to "
              "productive academic research among the teaching staff, researchers, and even graduate and undergraduate "
              "students. The college has made it a priority to encourage a culture of research among its teaching staff and "
              "student body because fundamental, long-term research lays the groundwork for the Institution's and the "
              "country's overall continued growth. The college's research policy seeks to pinpoint inquiry fields that "
              "matter conceptually, practically, and socially. With this in mind, the research policy has been crafted to "
              "dissect and make sense of any and all obstacles encountered on the path to high-quality investigation. "
              "Academic excellence and meaningful contributions to society's growth are fostered by research activities "
              "that uphold the integrity of scholarly inquiry and benefit both faculty and students.",
    "aims": "The research policy aims to create and support a research culture among its staff and students and leverage it "
            "for enriching and enhancing the professional competence. The overall purpose of the policy is to provide a "
            "framework for the governance and conduct of both basic and applied research, as well as, promote the "
            "positioning of research as a priority pursuit in the College. The specific objectives are:",
    "objectives": [
        "Streamline research activities in the college campus",
        "Developing and promoting scientific temper and research aptitudes of all learners",
        "Create an enabling environment for the smooth and free conduct of research",
        "Adopting a research code to educate all researchers on the ethical and legal norms and principles to be followed in "
        "the conduct of research is an effective way to improve research management and coordination.",
        "Improve research culture and practice in the campus, even including the undergraduate students",
        "Mobilize and manage funds for quality research and innovations across every discipline",
        "Improve the profitability of the college's research efforts in order to raise the institution's identity on the "
        "international research scene and bring in more personnel and financial backing.",
        "Encourage and help enable the timely publication of the research works in reputable academic international or "
        "national journals, and also help facilitate the presentation of the research work through academic events such as "
        "workshops, seminars, symposia, and conferences, among other things.",
        "Identify and establish linkages with national and international research organizations in a variety of fields, "
        "including memorandums of understanding (MOUs) with National/International/Govt/Non-Govt/Industry/Research "
        "organizations and Local agencies to benefit from the activities and programmes conducted by those organisations "
        "for widening the scope of the research opportunities, obtaining sponsorships and funding options available, and "
        "to foster long-term relationships that will broaden the scope of research opportunities that are available to "
        "college instructors and students.",
        "Realising the vision and mission of the college and facilitating their participation in research and related "
        "activities, and create awareness about patents and intellectual property rights and assists them in applying for them",
        "Developing Standard Operating Procedures (SOPs), practices, and guidelines for granting research support to "
        "students, instituting awards, and supporting all other research-related activities in the campus.",
        "The college's research policy provides the teaching staff with the greatest possible support and direction in order "
        "to facilitate the efficient incorporation of research endeavours into the ongoing implementation of the curriculum "
        "as well as various enrichment activities.",
    ],
}

# ------------------------------------------------------------------ Courses offered to students of other programmes
# Each department's "Courses offered" tab (college, 12 December 2026): the courses it teaches under MGU-UGP to students
# of other programmes, as cards, with who may choose them, so that students coming for admission can see their options.
# To be filled from the college's list. One entry per course or minor:
#   {"type": "Minor" | "MDC" | "AEC" | "SEC" | "VAC" | "DSE", "title": "...", "semesters": "1, 2, 3", "credits": 4,
#    "open_to": ["BSc (Hons) Physics", ...] (or ["All UG programmes"]), "courses": [("Sem 1", "code", "title", credits), ...]
#    (the courses of a minor, optional), "syllabus": "https://... or assets/uploads/...pdf" (optional)}
COURSES_OFFERED = {}
COURSE_TYPES = [("Minor", "Minor courses", "A minor is a set of courses in a second subject, taken alongside the major."),
                ("MDC", "Multidisciplinary courses (MDC)", "Courses from another discipline, in the first three semesters."),
                ("AEC", "Ability enhancement courses (AEC)", "Language courses: English and an additional language."),
                ("SEC", "Skill enhancement courses (SEC)", ""),
                ("VAC", "Value-added courses (VAC)", ""),
                ("DSE", "Discipline-specific electives (DSE)", "")]
