"""Research supervision as structured entries (6 December 2026): converted from the paragraph each teacher's profile held
in the admin database that day (LIVE_TEXT), and the same conversion run on the database by admin/db/016_profile_sections.sql
(made by tools/make_profile_sections_sql.py), only for a profile whose paragraph is still exactly the one below.
Shown as bullet points by profile_format.guidance_items."""

LIVE_TEXT = {
    "dr-alex-joseph": "Research guide in Chemistry, Mahatma Gandhi University (Research Centre, Newman College). Scholars under supervision: Meenu Eldhose and Roshny Roy.",
    "dr-anju-t-r": "Research guide in Plant Biotechnology at the Research Centre in Biosciences, MES College, Marampally (Mahatma Gandhi University). Part-time scholars: Sindhu Rachel Joy and Livina Lazar (registered 2 March 2023), Resiya Karim and Rahimol Ramesh (registered 31 March 2023).",
    "dr-anu-mary-joseph": "Research guide in Chemistry, Mahatma Gandhi University, Kottayam.",
    "dr-cincy-george": "Research guide in Chemistry, Mahatma Gandhi University (Research Centre, Newman College). Scholars under supervision: Liz George, Sr. Emy Tomy and Joicy George.",
    "dr-cintil-jose-chirayil": "Research guide in Chemistry, Mahatma Gandhi University (Research Centre, Newman College). PhD awarded: Reeba Mary Cherian (open defence in February 2026). Theses submitted, awaiting defence: Tijo Antony and Rini Thresia Varghese.",
    "dr-george-sebastian": "PhDs awarded: 3 (Clint Peter Roy, Ashraf Shah C. M., Rasuna M. Rasheed). PhDs in progress: 2 (Hrudya Joly, Karishma Suresh). 14 MA English dissertations supervised.",
    "dr-indu-sebastian": "Approved research guide.",
    "dr-krishnakumar-m-v": "Research guide at the Research Centre, Union Christian College, Aluva — 4 registered PhD candidates.",
    "dr-sona-jose": "Research guide in Mathematics, Mahatma Gandhi University, Kottayam.",
    "dr-sr-biji-m-p": "Research guide in Malayalam at the PG and Research Department of Malayalam, Nirmala College, Muvattupuzha (Mahatma Gandhi University).",
    "dr-sr-simi-n-j": "Research guide in Physics, Research Centre of the Department of Physics, Newman College (Mahatma Gandhi University).",
    "fr-dr-eldho-k-thomas": "Research guide, Mahatma Gandhi University, Kottayam, since 2025. Research centre: Department of Mathematics, Newman College Thodupuzha. Research scholars at present: 1. Current Scholar: Mr Mohammed Sinan C. C."
}

GUIDANCE = {
    "dr-alex-joseph": {
        "guide": True,
        "subject": "Chemistry",
        "university": "Mahatma Gandhi University, Kottayam",
        "centre": "Research Centre, Newman College, Thodupuzha",
        "scholars": [
            {
                "name": "Meenu Eldhose",
                "status": "ongoing"
            },
            {
                "name": "Roshny Roy",
                "status": "ongoing"
            }
        ]
    },
    "dr-anju-t-r": {
        "guide": True,
        "subject": "Plant Biotechnology",
        "university": "Mahatma Gandhi University, Kottayam",
        "centre": "Research Centre in Biosciences, MES College, Marampally",
        "scholars": [
            {
                "name": "Sindhu Rachel Joy",
                "status": "ongoing",
                "mode": "part-time",
                "year": "2023"
            },
            {
                "name": "Livina Lazar",
                "status": "ongoing",
                "mode": "part-time",
                "year": "2023"
            },
            {
                "name": "Resiya Karim",
                "status": "ongoing",
                "mode": "part-time",
                "year": "2023"
            },
            {
                "name": "Rahimol Ramesh",
                "status": "ongoing",
                "mode": "part-time",
                "year": "2023"
            }
        ]
    },
    "dr-anu-mary-joseph": {
        "guide": True,
        "subject": "Chemistry",
        "university": "Mahatma Gandhi University, Kottayam"
    },
    "dr-cincy-george": {
        "guide": True,
        "subject": "Chemistry",
        "university": "Mahatma Gandhi University, Kottayam",
        "centre": "Research Centre, Newman College, Thodupuzha",
        "scholars": [
            {
                "name": "Liz George",
                "status": "ongoing"
            },
            {
                "name": "Sr. Emy Tomy",
                "status": "ongoing"
            },
            {
                "name": "Joicy George",
                "status": "ongoing"
            }
        ]
    },
    "dr-cintil-jose-chirayil": {
        "guide": True,
        "subject": "Chemistry",
        "university": "Mahatma Gandhi University, Kottayam",
        "centre": "Research Centre, Newman College, Thodupuzha",
        "scholars": [
            {
                "name": "Tijo Antony",
                "status": "submitted"
            },
            {
                "name": "Rini Thresia Varghese",
                "status": "submitted"
            },
            {
                "name": "Reeba Mary Cherian",
                "status": "awarded",
                "year": "2026"
            }
        ]
    },
    "dr-george-sebastian": {
        "guide": True,
        "scholars": [
            {
                "name": "Hrudya Joly",
                "status": "ongoing"
            },
            {
                "name": "Karishma Suresh",
                "status": "ongoing"
            },
            {
                "name": "Clint Peter Roy",
                "status": "awarded"
            },
            {
                "name": "Ashraf Shah C. M.",
                "status": "awarded"
            },
            {
                "name": "Rasuna M. Rasheed",
                "status": "awarded"
            }
        ],
        "other": [
            "14 MA English dissertations supervised."
        ]
    },
    "dr-indu-sebastian": {
        "guide": True
    },
    "dr-krishnakumar-m-v": {
        "guide": True,
        "centre": "Research Centre, Union Christian College, Aluva",
        "other": [
            "4 registered PhD candidates."
        ]
    },
    "dr-sona-jose": {
        "guide": True,
        "subject": "Mathematics",
        "university": "Mahatma Gandhi University, Kottayam"
    },
    "dr-sr-biji-m-p": {
        "guide": True,
        "subject": "Malayalam",
        "university": "Mahatma Gandhi University, Kottayam",
        "centre": "PG and Research Department of Malayalam, Nirmala College, Muvattupuzha"
    },
    "dr-sr-simi-n-j": {
        "guide": True,
        "subject": "Physics",
        "university": "Mahatma Gandhi University, Kottayam",
        "centre": "Research Centre, Department of Physics, Newman College, Thodupuzha"
    },
    "fr-dr-eldho-k-thomas": {
        "guide": True,
        "subject": "Mathematics",
        "university": "Mahatma Gandhi University, Kottayam",
        "since": "2025",
        "centre": "Department of Mathematics, Newman College, Thodupuzha",
        "scholars": [
            {
                "name": "Mohammed Sinan C. C.",
                "status": "ongoing",
                "year": "2026"
            }
        ]
    }
}
