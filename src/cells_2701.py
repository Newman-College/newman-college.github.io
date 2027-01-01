# -*- coding: utf-8 -*-
"""Cells, committees and centres an item in the admin can be marked with (1 January 2027; db/026_more_cells.sql in the
admin repository has the same keys). Each is shown with its committee in the 2026–27 Task Force, by the name printed
there; the eight statutory and support cells are also on the Cells and committees page (pages_v4.build_cells)."""

COMMITTEE_OF = {
    "icc": "Internal Complaints Committee (ICC)", "grievance": "Students Grievance Redressal Committee (SGRC)", "anti-ragging": "Anti-Ragging Committee",
    "sc-st": "SC/ST Cell", "minority": "Minority Cell", "obc": "OBC Cell", "women": "Women’s Cell", "placement": "Placement Cell",
    "scholarship-cell": "Scholarships & Grants", "gandhian-study-centre": "Gandhian Study Centre", "sqac": "Student Quality Assurance Cell (SQAC)",
    "iic": "Institutional Innovation Council (IIC)", "iedc": "Startup & IEDC (Kerala Startup Mission)", "ipr-cell": "IPR Cell",
    "internship-cell": "Internship Cell", "research-promotion": "Research Promotion Committee", "research-scholars-forum": "Research Scholars Forum",
    "dbt-star-college": "DBT Star College Scheme Committee", "counselling-cell": "Counselling Cell", "anti-narcotic-cell": "Anti-Narcotic Cell",
    "equal-opportunity-centre": "Equal Opportunity Centre", "divyangjan": "Divyangjan", "human-rights-club": "Human Rights Club & Legal Awareness",
    "unnat-bharat-abhiyan": "Unnat Bharat Abhiyan (UBA)", "yoga-training-centre": "Yoga Training Centre", "fitness-centre": "Fitness Centre and Health Club",
    "library": "Library Advisory Committee", "ndli": "National Digital Library of India (NDLI)", "ignou": "IGNOU", "newman-radio": "Newman Radio",
    "pta": "PTA Executive Committee", "alumni-association": "Alumni Association Executive Committee", "staff-welfare": "Staff Grievance Redressal and Welfare Cell",
    "csdccp": "Centre for Skill Development Courses and Career Planning (CSDCCP)", "nhrdc": "Newman Human Resources Development Centre (NHRDC)",   # db/027_centres.sql
}   # "iqac" has a page of its own: governance/iqac.html
TAG_OF = {c: t for t, c in COMMITTEE_OF.items()}
