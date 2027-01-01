# -*- coding: utf-8 -*-
"""Study and training centres, and the forums that had no page of their own (college, 2 January 2027).

The groups follow the 2026–27 Task Force, from which the names of those in charge are read (committees_2627.py), so a
change there shows here too. Each page also lists the items marked with its cell in the admin (cells_2701.py).
The Centre for Indian Knowledge System is a club entry (data_pages.CLUBS_FULL) shown among the centres.
Descriptions say what the centre is for; only facts already on the site or in the Task Force are stated."""

# name: (key in the admin's "Cells and committees", committee in the Task Force, description, points)
CENTRES = {
    "Gandhian Study Centre": ("gandhian-study-centre", "Gandhian Study Centre",
        "The Gandhian Study Centre introduces students to the life and thought of Mahatma Gandhi: truth, non-violence, simple living and service to others. Through talks, discussions and the observance of Gandhi Jayanti, it shows how these values can guide everyday life and public service.",
        ["Programmes on peace, non-violence and communal harmony.", "Observance of Gandhi Jayanti.", "Encouragement to take Gandhian values into community service."]),
    "Yoga Training Centre": ("yoga-training-centre", "Yoga Training Centre",
        "The Yoga Training Centre offers yoga training to students and staff, led by an instructor. It encourages regular practice as a simple way to care for the body, ease stress and improve concentration.",
        ["Yoga training for students and staff.", "International Yoga Day, observed with NCC cadets and NSS volunteers."]),
    "Fitness Centre and Health Club": ("fitness-centre", "Fitness Centre and Health Club",
        "The Fitness Centre and Health Club encourages students to make exercise part of their daily routine. It works with the Department of Physical Education and uses the college's open and indoor gymnasiums.",
        ["Open gymnasium with machines, free weights and space for functional training, open to students and the local community.", "Indoor gymnasium.", "Newman College Weightlifting Academy, with certified trainers.", "Powerlifting, weightlifting and wrestling."]),
    "Equal Opportunity Centre": ("equal-opportunity-centre", "Equal Opportunity Centre",
        "The Equal Opportunity Centre works for a campus where every student has a fair chance to learn and take part, whatever their social or economic background, gender or ability. Students can turn to its members for guidance on the support open to them.", []),
    "Centre for Skill Development Courses and Career Planning (CSDCCP)": ("csdccp", "Centre for Skill Development Courses and Career Planning (CSDCCP)",
        "The CSDCCP helps students add practical skills to their degree and plan their careers. It brings together teachers and representatives of academia, industry and ASAP Kerala to guide the skill development courses offered at the college.", []),
    "Newman Human Resources Development Centre (NHRDC)": ("nhrdc", "Newman Human Resources Development Centre (NHRDC)",
        "The Newman Human Resources Development Centre supports the personal growth of students alongside their studies, with attention to confidence, communication, teamwork and leadership.", []),
    "Human Rights Club and Legal Awareness": ("human-rights-club", "Human Rights Club & Legal Awareness",
        "The Human Rights Club makes students aware of their rights and duties as citizens, and of the basic laws that protect them. It encourages respect for the dignity of every person, on the campus and beyond.", []),
    "Unnat Bharat Abhiyan (UBA)": ("unnat-bharat-abhiyan", "Unnat Bharat Abhiyan (UBA)",
        "Unnat Bharat Abhiyan is a programme of the Ministry of Education, Government of India, that links colleges with villages. Students and teachers work with local people to understand their needs and look for practical solutions.", []),
    "Newman Radio": ("newman-radio", "Newman Radio",
        "Newman Radio is the college's radio initiative. It gives students a place to speak, present and produce programmes, and to build confidence in using their voice.", []),
    "Research Scholars Forum": ("research-scholars-forum", "Research Scholars Forum",
        "The Research Scholars Forum brings together the doctoral scholars of the college's research departments to share their work, learn from one another and discuss research across subjects.", []),
}
STUDY_CENTRES = ["Gandhian Study Centre", "Centre for Indian Knowledge System", "Yoga Training Centre", "Fitness Centre and Health Club",
                 "Equal Opportunity Centre", "Centre for Skill Development Courses and Career Planning (CSDCCP)",
                 "Newman Human Resources Development Centre (NHRDC)", "IGNOU Study Centre"]
MORE_FORUMS = ["Human Rights Club and Legal Awareness", "Unnat Bharat Abhiyan (UBA)", "Newman Radio", "Research Scholars Forum"]
# Described on another page already: (card text, page, committee in the Task Force)
ELSEWHERE = {"IGNOU Study Centre": ("The study centre of the Indira Gandhi National Open University on the campus, for undergraduate and postgraduate programmes through open and distance learning.",
                                    "academics.html#ignou", "IGNOU")}
