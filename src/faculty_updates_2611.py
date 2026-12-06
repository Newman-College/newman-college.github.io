# -*- coding: utf-8 -*-
"""Profiles supplied by the teachers themselves (faculty profile forms received on 30 November 2026).
These replace the details taken from the old website for the same teachers. Only the main points are kept:
education, experience, research interests, publications, projects, supervision, awards, university and
institutional roles, and a few selected talks. Personal phone numbers and personal e-mail addresses are left out.
Publications from OpenAlex (pubs_openalex.py) are still merged in by build.py; duplicates are dropped there."""

UPDATES = {}

ANJU_PUBS = [
        ('Anju T. R., Rosemary Jose, Dhannia P. Narayanan, Riya Rose George', 'Bio-synthesis of silver nanoparticles using Azadirachta indica leaf extract and its effects on plant and microbial growth', 'Next Research 8, 101551', '2026'),
        ('Joseph B, Annmary C, Anju T. R., Simi NJ, Bharathi Bernadsha S, Ison VV', 'Eco-friendly nitrogen-doped carbon dots from Sauropus androgynus leaf extract: a sustainable tool for mung bean germination, bioimaging and tissue culture enhancement', 'Nanoscale, 17(47): 27572–27584', '2025'),
        ('Kourani K, Anju T. R., Chirayil CJ, Krishnakumar A', 'Strategic defenses: A review of novel approaches to combat nosocomial infections on medical implants', 'International Journal of Pharmaceutics, 681: 125827', '2025'),
        ('Shedaliya, U., Adwani, G., Anju T. R. et al', 'Role of the microbiome in diabetic wound healing: implications for new therapeutic approaches', 'Arch Microbiol 207, 208', '2025'),
        ('Jose C, Anju T. R., Tharayil A, Sobolciak P, Krupa I, Al Maadeed MAA, Kargarzadeh H, Thomas, S', 'Date Palm Cellulose Nanocrystals (CNCs)/Polyamide Composites: Tailoring Morphological, Mechanical, and Thermal Properties', 'J. Compos. Sci, 7, 17', '2023'),
        ('Anju T. R., Parvathy S, Jomol J', 'Phytotoxicity of Silver Nanoparticles on Growth of Cicer Arietinum L: A Sustainable Alternative Using Green Synthesis', 'ECS Trans. 107, 799', '2022'),
        ('Bindiya E. S., Tina K. J., Anju T. R., Unnikrishnan B. S., Maya S., Raghul S., Sarita G. Bhat', '3D structure elucidation and appraisal of the mode of action of a bacteriocin BaCf3 with anticancer potential produced by marine Bacillus amyloliquefaciens BTSS3', 'Re:GEN Open, 2(1): 45–56', '2022'),
        ('Anju T. R., Parvathy S, Sruthimol S, Jomol J, Mahi M', 'Assessment of seed germination and growth of Vigna radiata L in the presence of green synthesised and chemically synthesised nanoparticles', 'Current Trends in Biotechnology and Pharmacy. 15 (3) 233-240', '2022'),
        ('Poornima Gopi, Anju T. R. (equal contribution), Vinod Soman Pillai, Mohanan Valiya Veettil', 'SARS-Coronavirus 2, a metabolic reprogrammer: a review in the context of the possible therapeutic strategies', 'Current Drug Targets, 22', '2021'),
        ('Anju T. R., Parvathy S, Mohanan VV, Rosemary J, Ansalna TH, Shahzabanu MM, Devika S', 'Green synthesis of silver nanoparticles from Aloe vera leaf extract and its antimicrobial activity', 'Materials Today: Proceedings. 43: 6, 3956-3960', '2021'),
        ('Veda Krishnan et al. (including Bejoy Thomas and Anju T. R.)', 'Cooking fat types alter the inherent glycaemic response of niche rice varieties through resistant starch (RS) formation', 'International Journal of Biological Macromolecules', '2020'),
        ('Valiya Veettil M, Krishna G, Roy A, Ghosh A, Dutta D, Kumar B, Chakraborty S, Anju T. R., Sharma-Walia N, Chandran B', 'Kaposi’s sarcoma-associated herpesvirus infection induces the expression of neuroendocrine genes in endothelial cells', 'J Virol 94: e01692-19', '2020'),
        ('Anju T. R., Gopal N, Parvathy S', 'Antibacterial Effect of Pepper and Chilli against Staphylococcus Aureus: A Comparative Study', 'IJBP. 4(3): 000162', '2019'),
        ('Lakshmi S, Ancy A, Anju T. R.', 'Role of gymnemic acid in ameliorating altered liver metabolism in streptozotocin induced diabetic rats', 'Int.J.Bio.Pharm.Res. 8 (8): 2749-2757', '2019'),
        ('Parvathy S, Nithin Joseph, Anju T. R.', 'Biocellulose from Pseudomonas – A lab scale study', 'Vistas- A Multidisciplinary Res. J. 1-5', '2019'),
        ('Anju T. R., Smijin S, Jobin M, Paulose CS', 'Altered muscarinic receptor expression in the cerebral cortex of epileptic rats: restorative role of Withania somnifera', 'Biochem Cell Biol. 96(4): 433-440', '2018'),
        ('Paulose CS, John PS, Chinthu R, Akhilraj PR, Anju T. R.', 'Spinal cord regeneration by modulating bonemarrow with neurotransmitters and Citicholine: Analysis at micromolecular level', 'Biomed J. 40 (2): 94–100', '2017'),
        ('Chinthu R, Anju T. R., Paulose CS', 'Cholinergic receptor alterations in the cerebral cortex of spinal cord injured rat', 'Biochem Biophys Rep. 10:46–51', '2017'),
        ('Anju T. R., Joy KP', 'Long term effects of neonatal hypoglycemia on muscarinic receptor function in the cerebellum', 'J. Pediatr Neonatal Biol. 1 (2): 1-5', '2017'),
        ('Manju T, Anju T. R.', 'Oxidative Stress in Liver of Streptozotocin Induced Diabetic Rats: Ameliorating Role of Aegle Marmelos Leaf Extract', 'JAMB. 1(1): 72-79', '2017'),
        ('Laxmi M., Anju T. R., Sarita G. Bhat', 'Confocal and SEM imaging to demonstrate food pathogen - biofilm biocontrol by pyocyanin from Pseudomonas aeruginosa BTRY1', 'Int. J.Bioassays. 6.01: 5218-5223', '2017'),
        ('Anju T. R., Akhilraj PR, Paulose CS', 'Oxidative stress and cell death in the cerebral cortex as a long term consequence of neonatal hypoglycemia', 'Can J Physiol Pharmacol. 94(9): 1015-1022', '2016'),
        ('Jayanarayanan S, Anju T. R., Smijin S, Paulose CS', 'Vitamin D3 supplementation increases insulin level by regulating altered IP3 and AMPA receptor expression in the pancreatic islets of streptozotocin induced diabetic rat', 'J Nutr Biochem. 26(10):1041-9', '2015'),
        ('Anju T. R., Paulose CS', 'Cortical Cholinergic dysregulation as a long term consequence of neonatal hypoglycemia', 'Biochem Cell Biol. 93(1):47-53', '2015'),
        ('Anju T. R., Paulose CS', 'Long term effects of neonatal hypoglycemia on pancreatic function', 'Arch Physiol Biochem. 121 (1): 1-12', '2015'),
        ('Krishnakumar A, Anju T. R., Abraham Pretty M, Paulose CS', 'Alteration in 5-HT2C, NMDA receptor and IP3 in cerebral cortex of epileptic rats: Restorative role of Bacopa monnieri', 'Neurochem Res. 40(1):216-25', '2015'),
        ('Naijil G, Anju T. R., Jayanarayanan S, Paulose CS', 'Curcumin pre-treatment mediates anti-diabetogenesis via functional regulation of adrenergic receptor subtypes in the pancreas of MLD-STZ induced diabetic rats', 'Nutr Res. 35(9):823-33', '2015'),
        ('Shilpa J, Anju T. R., Ajayan M S, Paulose CS', 'Increased cortical neuronal survival during liver injury: Effect of GABA and 5-HT chitosan nanoparticles', 'J Biomed Nanotechnol. 10 (4), 622-631(10)', '2014'),
        ('Jayanarayanan S, Smijin S, Peeyush KT, Anju T. R., Paulose CS', 'NMDA and AMPA receptor mediated excitotoxicity in cerebral cortex of streptozotocin induced diabetic rat: ameliorating effects of curcumin', 'Chem Biol Interact. 201(1-3): 39-48', '2013'),
        ('Anju T. R., Ajayan MS, Paulose CS', 'Disruption of cerebellar cholinergic system in hypoxic neonatal rats and its regulation with glucose, oxygen and epinephrine resuscitations', 'Neuroscience. 236:253-61', '2013'),
        ('Smijin S., Anju T. R., Jayanarayanan S., Sherin A., Paulose C. S.', 'Impaired motor learning attributed to altered AMPA receptor function in cerebellum of temporal lobe epileptic rats: ameliorating effects of Withania somnifera and withanolide A', 'Epilepsy & Behavior, 27(3): 484–491', '2013'),
        ('Anju T. R., Paulose CS', 'Striatal cholinergic functional alterations in hypoxic neonatal rats: Role of glucose, oxygen and epinephrine resuscitation', 'Biochem Cell Biol. 91(5): 350-356', '2013'),
        ('Anju T. R., Anitha M, Chinthu R, Paulose CS', 'Cerebellar GABAA receptor alterations in hypoxic neonatal rats: Role of glucose, oxygen and epinephrine supplementation', 'Neurochem Int. 61(3):302-9', '2012'),
        ('Anju T. R., Binoy J, Anitha M, Paulose CS', 'Striatal GABA Receptor Alterations in Hypoxic Neonatal Rats: Role of Glucose, Oxygen and Epinephrine Treatment', 'Neurochem Res. 37(3):629-38', '2012'),
        ('Anju T. R., Naijil G, Shilpa J, Roshni T, Paulose CS', 'Neonatal hypoxic insult mediated cholinergic disturbances in the brain stem: Effect of glucose, oxygen and epinephrine resuscitation', 'Neurol Sci. 34(3):287-96', '2012'),
        ('Anju T. R., Paulose CS', 'Learning and cognitive deficits in hypoxic neonatal rats intensified by BAX mediated apoptosis: Protective role of glucose, oxygen and epinephrine', 'Int. J. Neurosci. 123(2):80-8', '2012'),
        ('Chinthu R, Anju T. R., Nandhu MS, Paulose CS', 'Cholinergic receptor alterations in the brain stem of spinal cord injured rats', 'Neurochem Res. 38(2):389-97', '2012'),
        ('Anju T. R., Smijin S, Chinthu R, Paulose CS', 'Decreased cholinergic function in the cerebral cortex of hypoxic neonatal rats: Role of glucose, oxygen and epinephrine resuscitation', 'Respir Physiol Neurobiol. 180(1):8-13', '2012'),
        ('Anju T. R., Smijin S, Korah PK, Paulose CS', 'Cortical 5-HT2A receptor function under hypoxia in neonatal rats: Role of glucose, oxygen and epinephrine resuscitation', 'J Mol Neurosci. 43(3): 350-7', '2011'),
        ('Anju T. R., Korah PK, Jayanarayanan S, Paulose CS', 'Enhanced brain stem 5-HT2A receptor function under neonatal hypoxic insult: Role of glucose, oxygen, and epinephrine resuscitation', 'Mol Cell Biochem. 354(1-2):151-60', '2011'),
        ('Anju T. R., Jayanarayanan S, Paulose C S', 'Decreased GABAB receptor function in the cerebellum and brain stem of hypoxic neonatal rats: Role of glucose, oxygen and epinephrine resuscitation', 'J Biomed Sci. 18:31', '2011'),
        ('Anju T. R., Paulose CS', 'Amelioration of hypoxia-induced striatal 5-HT (2A) receptor, 5-HT transporter and HIF1 alterations by glucose, oxygen and epinephrine in neonatal rats', 'Neurosci Lett. 502(3):129-32', '2011'),
        ('Anitha M, Nandhu MS, Anju T. R., Jes P, Paulose CS', "Targeting Glutamate mediated excitotoxicity in Huntington's disease: Neural progenitors and partial Glutamate antagonist - Memantine", 'Med Hypotheses. 76(1):138-40', '2011'),
        ('Anju T. R., Peeysh KT, Paulose CS', 'Decreased GABAA receptors functional regulation in the cerebral cortex and brainstem of hypoxic neonatal rats: effect of glucose and oxygen supplementation', 'Cell Mol Neurobiol. 30(4):599-606', '2010'),
        ('Anju T. R., Mathew J, Jayanarayanan S, Paulose CS', 'Cerebellar 5-HT2A receptor function under hypoxia in neonatal rats: Role of glucose, oxygen, and epinephrine resuscitation', 'Respir Physiol Neurobiol. 172 (3):147-153', '2010'),
        ('Anju T. R., Abraham PM, Antony S, Paulose CS', 'Alterations in cortical GABAB receptors in neonatal rats exposed to hypoxic stress: Role of glucose, oxygen and epinephrine resuscitation', 'Mol Cell Biochem. 343: 1- 11', '2010'),
        ('Anju T. R., Nandhu MS, Jes P, Paulose CS', 'Endocrine regulation of neonatal hypoxia: Role of glucose, oxygen and epinephrine supplementation', 'Fetal Pediatr Pathol. 30(5):338-49', '2010'),
        ('Antony S, Peeyush KT, Mathew J, Anju T. R., Paulose CS', 'Hypoglycemia Induced Changes in Cholinergic receptor expression in the cerebellum of diabetic rats', 'J Biomed Sci. 17(1): 7', '2010'),
        ('Peeyush KT, Savitha B, Sherin A, Anju T. R., Jes P, Paulose CS', 'Cholinergic, Dopaminergic and Insulin Receptors Gene Expression in the Cerebellum of Streptozotocin Induced Diabetic Rats: Functional Regulation with Vitamin D3 Supplementation', 'Pharmacol Biochem Behav. 95: 216 – 222', '2010'),
        ('Abraham PM, Anju T. R., Jayanarayanan S, Paulose CS', 'Serotonergic receptor functional up regulation in cerebral cortex and down regulation in brain stem of Streptozotocin induced Diabetic Rats: Antagonism by pyridoxine and insulin', 'Neurosci Lett. 483: 23–27', '2010'),
        ('Anju T. R., Babu A, Paulose CS', 'Superoxide dismutase functional regulation in neonatal hypoxia: effect of glucose, oxygen and epinephrine', 'Indian J Biochem Biophys. 46(2):166-71', '2009'),
        ('George AK, Anju T. R., Paulose CS', 'Enhanced 5-HT (2A) receptors in brain stem and ALDH activity in brain stem and liver: 5-HT(2A) regulation on ALDH in primary hepatocytes cultures in vitro', 'Neurochem Res. 34(9):1535-41', '2009'),
        ('Paulose C. S. et al. (including Anju T. R.)', 'Spinal cord regeneration and functional recovery: neurotransmitters’ combination and bone marrow cells supplementation', 'Current Science, 97(4): 546–549', '2009'),
        ('Akash KG, Anju T. R., Peeyush KT, Paulose CS', 'Enhanced dopamine D2 receptor function in hypothalamus and corpus striatum: their role in liver, plasma and in vitro hepatocyte ALDH regulation in ethanol treated rats', 'J Biomed Sci. 15(5):623-31', '2008'),
    ]

# ---------------------------------------------------------------- Dr. Anju T. R. (Botany & Biotechnology)
UPDATES["dr-anju-t-r"] = dict(
    edu=[("PhD, Neurobiology (CSIR JRF and SRF)", "Cochin University of Science and Technology", "2011"),
         ("Postdoctoral fellowship, Neurobiology (DBT Research Associate)", "Cochin University of Science and Technology", "2012–2017"),
         ("MSc, Biotechnology (first rank and university gold medal)", "Gulbarga University, Karnataka", "2007"),
         ("BSc, Biotechnology, Zoology and Chemistry (second rank)", "University of Kerala", "2004")],
    exp=[("Assistant Professor & Head, Department of Biotechnology", "Newman College, Thodupuzha", "2018–"),
         ("IQAC Coordinator", "Newman College, Thodupuzha", "")],
    interests=["Molecular neurobiology", "Nanobiotechnology", "Green synthesis of nanomaterials"],
    pubs_total=54,
    pubs=ANJU_PUBS + [
        ("Awanish Kumar, Anju T. R. (editors)", "Diabetes and Alzheimer's Disease (edited book)", "Elsevier", "2025"),
        ("Jameel M. Al-Khayri, Anju T. R., Shri Mohan Jain (editors)", "Plant Nanotechnology: Fundamentals and Methodologies (edited book)", "Springer", "2025"),
        ("Jameel M. Al-Khayri, Anju T. R., Shri Mohan Jain (editors)", "Nanomaterial Green Synthesis (edited book)", "Springer", "2025"),
        ("Jameel M. Al-Khayri, Anju T. R., Shri Mohan Jain (editors)", "Nanotechnology Applications in Modern Agriculture (edited book)", "Springer", "2025"),
        ("Jameel M. Al-Khayri, Anju T. R., Shri Mohan Jain (editors)", "Green Nanotechnology Applications for Ecosystem Sustainability (edited book)", "Springer", "2025"),
        ("Anju T. R., Balarama Kaimal (editors)", "Advances for Sustainable Development: Role of Science and Technology (edited book)", "Scholars' Press, UK", "2025"),
        ("Anju T. R., Balarama Kaimal (editors)", "Science and Technology for Sustainable Development Goals (edited book)", "Scholars' Press, UK", "2023"),
        ("Mariat George, Anju T. R., Joby Paul (editors)", "The Flora (edited book)", "Newman College Publication", "2022"),
        ("V. Shaji, R. Jose, Anju T. R.", "Green synthesis of silver nanoparticles from Aloe vera leaf extract", "chapter in Macromolecules and Their Multiphase Polymer Systems (eds. H. J. Maria, S. Thomas, R. M. Cherian), Cambridge Scholars Publishing", "2025"),
    ],
    projects=[("DBT STAR College Scheme (Programme Coordinator)", "Department of Biotechnology, Government of India", "₹63,00,000", "2021–2025"),
              ("Popularisation of plant taxonomy: a workshop-based itinerary to document the flora of the campus (Programme Coordinator)", "Directorate of Environment and Climate Change, Government of Kerala", "₹75,000", "2024"),
              ("Antibacterial property of pepper and green chilli: a comparative analysis (Teacher Investigator)", "KSCSTE, Government of Kerala", "₹10,000", "2019"),
              ("Long-term effect of early life stress on brain function at the level of neurotransmitters and transcription factors (DBT Research Associate)", "Department of Biotechnology, Government of India", "₹25,27,000", "2012–2017")],
    awards=["Letter of Appreciation from the United Nations Environment Programme for her contribution to the Global Environment Outlook (GEO-7) report (2025)",
            "Best Innovation Ambassador, IIC Regional Meet, Innovation Cell of AICTE, Ministry of Education (2025)",
            "Kerala State Young Scientist Award in Biological Sciences, KSCSTE (2012)",
            "Prof. Edathil Vijayan Award for the best original paper in neuroscience and endocrinology (2012)",
            "Best Oral Presentation (Scientist) Award in Health Sciences, 32nd Kerala Science Congress (2020)",
            "Best Oral Presentation Award, International Conference on Emerging Trends in Biotechnology, VIT (2020)",
            "First prize for paper presentation, 3rd International Conference on Future Prospects of Biological Sciences and Biotechnology (2022)",
            "DBT Research Associateship (2012–2017) and DBT travel support for an international conference (2014)",
            "CSIR Junior (2007) and Senior (2009) Research Fellowships; NET in Life Sciences (2007)",
            "University gold medal and first rank, MSc Biotechnology, Gulbarga University (2007)"],
    roles=["Chairperson, Board of Studies in Biotechnology, Mahatma Gandhi University (2026)",
           "Member, expert committee for PG Biosciences, Mahatma Gandhi University (2025–)",
           "Question bank coordinator and question paper contributor, Mahatma Gandhi University; Chief Examiner, FYUGP courses",
           "Member, Board of Studies, St. Joseph's College, Irinjalakuda, and MES College (Autonomous), Mampad",
           "Scientific reviewer, Global Environment Outlook (GEO-7) report of the United Nations Environment Programme",
           "Evaluator, Young Innovators Programme of K-DISC (2023–2026)",
           "Coordinator, DBT STAR College Scheme, Newman College; member, Institution's Innovation Council and Research Promotion Committee",
           "Secretary, Society for Biotechnologists (India) (2015–); life member and fellow, Society for Applied Biotechnology; life member, Kerala Academy of Sciences",
           "Editorial board member, Journal of Pharmaceutics and Drug Research; reviewer for Elsevier, Springer, Wiley and Bentham journals",
           "Head of Department, Biotechnology"],
    guidance="",   # kept from the existing record (build.py): four part-time scholars at MES College, Marampally
    links=dict(scholar="https://scholar.google.com/citations?user=9RHD9iQAAAAJ&hl=en", orcid="0000-0003-3132-5281", scopus="24337241400", vidwan="240540"),
    other=["35 book chapters (Springer, Elsevier, Wiley and others) and 6 papers in conference proceedings",
           "Resource person and jury member, International Conference on Medical Biotechnology (ICoMB 2026), Amity University, Noida (January 2026)",
           "Invited speaker, national seminar on materials for a sustainable future, Al Ameen College, Aluva (February 2026)",
           "Session chair, international conference on biotechnological applications in Ayurveda and biomedical sciences, Mahayogi Gorakhnath University, Gorakhpur (2025)",
           "Invited lecture, 'Neuro-narratives of epilepsy', Institute of Science, Nirma University, Ahmedabad (May 2024)",
           "Invited talk, 'Ethical framework of synthetic biology', Mar Augusthinose College, Ramapuram (July 2024)",
           "Session chair, national conference on healthcare biotechnology, Regional Cancer Centre, Thiruvananthapuram (2023)",
           "Designed the certificate course in plant tissue culture for the DASP of Mahatma Gandhi University, and the e-content of the MGU second-semester MDC in Biotechnology (KSHEC repository)",
           "Research collaborations with Nirma University, NIT Raipur, King Faisal University (Saudi Arabia) and the Institute of Advanced Virology, Kerala"],
)

# ---------------------------------------------------------------- Dr. Sr. Mariat George (Botany & Biotechnology)
UPDATES["dr-mariat-george"] = dict(
    edu=[("PhD, Botany", "St. Joseph's College, Tiruchirappalli (Bharathidasan University)", "2017"),
         ("MPhil, Molecular Systematics", "St. Joseph's College, Tiruchirappalli (Bharathidasan University)", "2013"),
         ("MSc, Botany", "St. Thomas College (Mahatma Gandhi University)", "2010–2012")],
    exp=[("Assistant Professor, Department of Botany & Biotechnology", "Newman College, Thodupuzha", "2021–")],
    interests=["Phytochemistry"],
    pubs=[("Mariat George, Anju T. R., Joby Paul (editors)", "The Flora (edited book)", "Newman College Publication", "2022")],
    awards=["Best paper award, International Conference on Nano-Biomaterials (NANOBIO 2014), Mahatma Gandhi University",
            "Best paper award, National Symposium on Recent Advances in Medicinal and Aromatic Plants (NASYMP'15), St. Joseph's College, Tiruchirappalli"],
    links=dict(scholar="https://scholar.google.com/citations?user=qCfYL1oAAAAJ", orcid="0009-0002-6945-3596", vidwan="251095"),
    other=["Eight years of teaching and four years of research experience",
           "Four journal papers, one book, five book chapters and four conference papers listed in her profile; one patent",
           "Designed two new courses"],
)

# ---------------------------------------------------------------- Mr. Biju Peter (Chemistry)
UPDATES["sri-biju-peter"] = dict(
    edu=[("MSc, Chemistry (fourth rank)", "Mahatma Gandhi University, Kottayam", "1993"),
         ("BSc, Chemistry", "Mahatma Gandhi University, Kottayam", "1991")],
    exp=[("Vice-Principal", "Newman College, Thodupuzha", "2024–"),
         ("Associate Professor & Head, Department of Chemistry", "Newman College, Thodupuzha", "2019–"),
         ("College teacher in Chemistry (in permanent service from 8 October 1996)", "", "1996–2019")],
    interests=["Organic chemistry", "Physical chemistry"],
    pubs=[("Biju Peter", "Influence of climatic conditions on curcumin content and colour values of turmeric", "Material Science & Engineering, 4(4): 92–96", "2020"),
          ("Biju Peter, Robina Antony, Cintil Jose", "Self-healing polymers in medical devices", "chapter in Biomedical Applications of Self-Healing Polymers (eds. Jithin Joy, Runcy Wilson, Robin Augustine, Ravin Narain), Elsevier", ""),
          ("Biju Peter", "Nanocellulose adsorbents for removal of microbial agents in water", "chapter in Nanocellulose for Water Purification: Advancements, Applications and Environmental Impact (eds. Sabu Thomas, Daniel Pasquini, Cintil Jose, Ajitha A. R.), Elsevier", "2026"),
          ("Biju Peter", "Study on the effect of acidic strengths on morphology and properties of the extracted cellulose nanocrystals", "Special Issue on Emerging Trends in Science and Technology, Vol. 7 No. 2", "")],
    projects=[("Determination of curcumin content and colour values of turmeric planted in different taluks of central Kerala with different climatic conditions (minor research project)", "University Grants Commission", "", "")],
    awards=["CSIR Junior Research Fellowship (NET), 1994", "Fourth rank, MSc Chemistry, Mahatma Gandhi University (1993)"],
    roles=["Chairman, PG Board of Examiners; chairman of UG (second semester) and PG Pure Chemistry (fourth semester) practical examinations, Mahatma Gandhi University",
           "Convener, university examination vigilance squad",
           "Subject expert for the selection of assistant professors, and subject expert and screening committee member for the promotion of college teachers",
           "Staff Adviser (2019–2021); member, College Council (2019–) and IQAC (2019–20); coordinator, Anti-Narcotic Cell (2016–2019)"],
    links={},
    other=["Talk on organic reaction mechanisms at the association inauguration, St. Joseph's College, Moolamattom (December 2024)",
           "Merit Day lecture, 'Celebrating excellence: the power of perseverance and purpose', St. Sebastian's High School, Thodupuzha (January 2024)",
           "Skill development programme for non-teaching staff, Nirmala College of Pharmacy, Muvattupuzha (2017)",
           "UGC orientation course (University of Kerala, 2001) and refresher courses (University of Kerala, 2002 and 2006; University of Calicut, 2005)"],
)

# ---------------------------------------------------------------- Dr. Cintil Jose Chirayil (Chemistry)
UPDATES["dr-cintil-jose-chirayil"] = dict(
    edu=[("PhD, Chemistry", "Mahatma Gandhi University, Kottayam", "2015"),
         ("Postdoctoral fellowship, Advanced Materials", "Centre for Advanced Materials, Qatar University", "2014–2015"),
         ("BEd, Physical Science", "Mahatma Gandhi University, Kottayam", "2008"),
         ("MSc, Chemistry", "Mahatma Gandhi University, Kottayam", "2006"),
         ("BSc, Chemistry", "Mahatma Gandhi University, Kottayam", "2004")],
    exp=[("Assistant Professor, Department of Chemistry", "Newman College, Thodupuzha", "2015–")],
    interests=["Polymer nanocomposites: analysis, formulation, characterisation and technology transfer", "Nanocellulose from plant biomass",
               "Separation technologies", "Bio-based polymers"],
    pubs=[("Cintil Jose Chirayil et al.", "A sustainable one-step approach for the functionalized cellulose nanocrystal production using recyclable organic acids: exploring structure–property dynamics", "International Journal of Biological Macromolecules, 305: 141192", "2025"),
          ("K. Kourani, Anju T. R., Cintil Jose Chirayil, A. Krishnakumar", "Strategic defenses: a review of novel approaches to combat nosocomial infections on medical implants", "International Journal of Pharmaceutics", "2025"),
          ("Cintil Jose Chirayil et al.", "Harvesting nature's treasure from agricultural biomass: Spatholobus parviflorus unveiled as a source of nano-scaled crystalline cellulose", "Biomass Conversion and Biorefinery", "2024"),
          ("Cintil Jose Chirayil et al.", "Recent developments in nanocellulose-based aerogels as air filters", "International Journal of Biological Macromolecules, 246: 125721", "2023"),
          ("Cintil Jose Chirayil et al.", "Thermally stable, highly crystalline cellulose nanofibrils isolated from the lignocellulosic biomass of G. tiliifolia plant barks by a facile mild organic acid hydrolysis", "Biomass Conversion and Biorefinery", "2023"),
          ("Cintil Jose Chirayil et al.", "Non-cytotoxic, highly functionalized cellulose nanocrystals with high crystallinity and thermal stability derived from a novel agromass of Elettaria cardamomum, using a soft and benign mild oxalic acid hydrolysis", "International Journal of Biological Macromolecules, 253: 126571", "2023"),
          ("Cintil Jose Chirayil et al.", "Sustainable green packaging based on nanocellulose composites: present and future", "Cellulose", "2023"),
          ("Cintil Jose Chirayil et al.", "Nanocellulose as an avenue for drug delivery applications", "Journal of Composites Science, 7: 210", "2023"),
          ("C. Jose, Anju T. R. et al.", "Date palm cellulose nanocrystals (CNCs)/polyamide composites: tailoring morphological, mechanical and thermal properties", "Journal of Composites Science, 7: 17", "2023"),
          ("Cintil Jose Chirayil et al.", "Isolation and characterization of nanocellulose from selected hardwoods, Eucalyptus tereticornis Sm. and Casuarina equisetifolia L., by steam explosion method", "Scientific Reports, 13: 1199", "2023"),
          ("Cintil Jose Chirayil et al.", "A review on the best bioadsorbent membrane, nanocellulose, for effective removal of pollutants from aqueous solutions", "Carbohydrate Polymer Technologies and Applications, 3: 100209", "2022"),
          ("Cintil Jose Chirayil et al.", "A review on the emerging applications of nano-cellulose as advanced coatings", "Carbohydrate Polymers, 282: 119123", "2022"),
          ("Cintil Jose Chirayil et al.", "Thermomechanical analysis of isora nanofibril incorporated polyethylene nanocomposites", "Polymers, 13: 299", "2021"),
          ("Cintil Jose Chirayil et al.", "Anticoagulant activity of cellulose nanocrystals from isora plant fibers assembled on cellulose and SiO2 substrates via a layer-by-layer approach", "Polymers, 13: 939", "2021"),
          ("Cintil Jose Chirayil et al.", "A short review on nanotechnology interventions against COVID-19", "Emergent Materials", "2021"),
          ("Cintil Jose Chirayil et al.", "Preparation and characterization of poly(butylene succinate) bionanocomposites reinforced with cellulose nanofiber extracted from Helicteres isora plant", "Journal of Renewable Materials", ""),
          ("Cintil Jose Chirayil et al.", "Sisal nanofibril reinforced polypropylene/polystyrene blends", "Industrial Crops and Products", "2015"),
          ("Sabu Thomas, Daniel Pasquini, Cintil Jose, Ajitha A. R. (editors)", "Nanocellulose for Water Purification: Advancements, Applications and Environmental Impact (edited book)", "Elsevier", "2026"),
          ("Cintil Jose Chirayil et al. (editors)", "Handbook of Advanced Biomass Materials for Environmental Remediation (edited book)", "Springer", "2024"),
          ("Cintil Jose Chirayil et al. (editors)", "Applications of Unsaturated Polyester Resins: Synthesis, Modifications and Preparation Methods (edited book)", "Elsevier", "2023")],
    guidance="Research guide in Chemistry, Mahatma Gandhi University (Research Centre, Newman College). PhD awarded: Reeba Mary Cherian (open defence in February 2026). Theses submitted, awaiting defence: Tijo Antony and Rini Thresia Varghese.",
    roles=["Associate Editor, New Man & Society",
           "Reviewer, Surfaces and Interfaces (Elsevier), Fibers and Polymers (Springer) and Journal of Industrial Textiles",
           "Member, Research Promotion Council and Library Advisory Committee, Newman College",
           "Joint convener (earlier years): Erudite Scheme, Publication Division, Science Club, Equal Opportunity Cell, waste management, plastic shredding unit and first-year orientation"],
    links=dict(scholar="https://scholar.google.com/citations?user=BF4oSCoAAAAJ&hl=en", orcid="0000-0003-2731-1418", scopus="56096253100", vidwan="281218"),
    other=["Five edited books and about 20 book chapters (Elsevier, Springer, Wiley, CRC Press, RSC and Apple Academic Press)",
           "Research consultancy: one",
           "UGC orientation programme, UGC-HRDC, MANUU, Hyderabad (2018); refresher course, University of Kerala (2020); refresher course in advanced research methodology, Ramanujan College, University of Delhi (2022)"],
)

# ---------------------------------------------------------------- Dr. Anu Mary Joseph (Chemistry)
UPDATES["dr-anu-mary-joseph"] = dict(
    edu=[("PhD (thesis on the devulcanisation of used rubber products; awarded July 2017)", "", "2011–2016"),
         ("CSIR-NET (JRF), rank 218", "", "2010"),
         ("MSc, Chemistry (fifth rank)", "Mahatma Gandhi University, Kottayam", "2007–2009"),
         ("BSc, Chemistry (tenth rank)", "Mahatma Gandhi University, Kottayam", "2004–2007")],
    exp=[("Assistant Professor, Department of Chemistry", "Newman College, Thodupuzha", "2019–")],
    interests=["Polymer science", "Rubber technology", "Devulcanisation and recycling of rubber"],
    pubs=[("M. M. Joseph, J. B. Nair, A. M. Joseph", "Microscopic menace: exploring the link between microplastics and cancer pathogenesis", "Environmental Science: Processes & Impacts, 27: 1768–1795", "2025"),
          ("J. B. Nair, A. M. Joseph, S. P., M. M. Joseph", "Impact of nanoparticles on immune cells and their potential applications in cancer immunotherapy", "BIOCELL, 48(11): 1579–1602", "2024"),
          ("A. M. Joseph, S. K. B., K. N. M., B. George", "Cure characteristics and vulcanizate properties of natural rubber/ground tyre rubber blends", "Rubber Science, 36(1): 109–118", "2023"),
          ("A. M. Joseph, B. George, K. N. Madhusoodanan, R. Alex", "Stable free radical assisted mechanical devulcanization of rubber: comparison with contemporary industrial devulcanization processes", "Rubber Science, 35(1): 102–116", "2022"),
          ("A. M. Joseph, B. George, K. N. Madhusoodanan, R. Alex", "Stable free radical assisted mechanical devulcanization of carbon black filled natural rubber vulcanizates: role of carbon black filler", "Rubber Science, 33(1): 59–73", "2020"),
          ("A. M. Joseph, K. N. Madhusoodanan, R. Alex, B. George", "Stable free radical assisted mechanical devulcanisation: devulcanisation of NR/BR blends", "Rubber Science, 32(1): 68–82", "2019"),
          ("A. M. Joseph, K. N. Madhusoodanan, R. Alex, B. George", "Stable free radical–assisted mechanical devulcanization of carbon black–filled natural rubber vulcanizates", "Rubber Chemistry and Technology, 91(2): 469–491", "2018"),
          ("A. M. Joseph, N. Prasannan, K. N. Madhusoodanan, R. Alex, B. George", "Mechanical devulcanization of carbon black filled natural rubber vulcanizates: effect of crosslink density", "Rubber Science, 30(2): 169–180", "2017"),
          ("A. M. Joseph, K. N. Madhusoodanan, R. Alex, B. George", "Incorporation of devulcanised rubber in fresh rubber compounds: impact of filler correction on vulcanisate properties", "Progress in Rubber, Plastics and Recycling Technology, 33(4): 281–302", "2017"),
          ("A. M. Joseph, B. George, K. N. Madhusoodanan, R. Alex", "Cure characteristics of devulcanized rubber: the issue of low scorch", "Rubber Chemistry and Technology, 90(3): 536–549", "2017"),
          ("A. M. Joseph, B. George, K. N. Madhusoodanan, R. Alex", "Effect of devulcanization on crosslink density and crosslink distribution of carbon black filled natural rubber vulcanizates", "Rubber Chemistry and Technology, 89(4): 653–670", "2016"),
          ("A. M. Joseph, B. George, K. N. Madhusoodanan, R. Alex", "The current status of sulphur vulcanization and devulcanization chemistry: devulcanization", "Rubber Science, 29(1): 62–100", "2016"),
          ("A. M. Joseph, B. George, K. N. Madhusoodanan, R. Alex", "Current status of sulphur vulcanisation and devulcanisation chemistry: process of vulcanization", "Rubber Science, 28(1)", "2015"),
          ("A. M. Joseph, B. George, K. N. Madhusoodanan", "Stable free radical assisted shear induced devulcanization", "chapter in Waste Rubber Recycling Routes (eds. Lucia Asaro, Nourredine Ait Hocine), Central West Publishing", "2024")],
    projects=[("Devulcanisation of used rubber products (doctoral research)", "CSIR Human Resource Development Group", "", "2011–2016")],
    awards=["Indian Patent No. 370393 (granted): stable free radical assisted devulcanization of rubber",
            "Best paper award, International Rubber Conference (Rubber Con), Chennai (2016)",
            "Best technical paper award, UGC-sponsored national seminar, St. Paul's College, Kalamassery (2014)",
            "CSIR-NET (JRF), 2010; fifth rank, MSc Chemistry, and tenth rank, BSc Chemistry, Mahatma Gandhi University"],
    guidance="Research guide in Chemistry, Mahatma Gandhi University, Kottayam.",
    links=dict(scholar="https://scholar.google.com/citations?hl=en&user=ToKId94AAAAJ", orcid="0000-0003-1273-1671", scopus="57193153350", vidwan="283570"),
    other=["Seven book chapters (Springer, Elsevier, Central West Publishing) and seven conference presentations",
           "Refresher courses: Kannur University (2024), Ramanujan College, University of Delhi (2022), SGTB Khalsa College (ARPIT, 2020–21) and Radhadevi Goenka College for Women (2021); induction programme, Ramanujan College (2020)",
           "Workshop on the operation and maintenance of analytical instruments, Western Regional Instrumentation Centre, Mumbai, and Newman College (2025)"],
)

# ---------------------------------------------------------------- Dr. Robina Antony (Chemistry)
UPDATES["dr-robina-antony"] = dict(
    edu=[("PhD, Biochemistry", "University of Kerala", "2022"),
         ("MPhil, Biochemistry", "Manonmaniam Sundaranar University", "2014"),
         ("MSc, Biochemistry", "Manonmaniam Sundaranar University", "2012"),
         ("BSc, Chemistry", "", "2009")],
    exp=[("Assistant Professor on Contract", "Newman College, Thodupuzha", "2023–")],
    interests=["Inflammation", "Antioxidant activity", "Phytochemistry of medicinal plants"],
    pubs=[("Robina Antony, Jijin Raveendran, Biju P. G.", "Acute inflammation dampening activity of Mollugo cerviana methanolic extract in LPS-induced RAW 264.7 macrophages", "Combinatorial Chemistry & High Throughput Screening", "2021"),
          ("Robina Antony, P. G. Biju", "In vitro phytochemical screening and free radical scavenging activity of extracts of Mollugo cerviana", "Trends in Biosciences, 11(7): 1135–1142", "2018"),
          ("Robina Antony, P. G. Biju", "Phytochemical screening and free radical scavenging activity of Plectranthus amboinicus leaf extract", "Special Issue on Innovations for Sustainable Futures: Bridging Technology and Environmental Conservation", ""),
          ("Robina Antony, Sunitha Kumari", "Antibacterial potential of Desmodium triflorum leaf extracts against common urinary tract pathogens", "Special Issue on Innovations for Sustainable Futures, Vol. 6 No. 2", ""),
          ("Robina Antony", "Preliminary phytochemical analysis and characterisation of Talinum triangulare", "Special Issue on Emerging Trends in Science and Technology, Vol. 7 No. 2", ""),
          ("Biju Peter, Robina Antony, Cintil Jose", "Self-healing polymers in medical devices", "chapter in Biomedical Applications of Self-Healing Polymers (eds. Jithin Joy, Runcy Wilson, Robin Augustine, Ravin Narain), Elsevier", ""),
          ("Robina Antony, Sona John, Cincy George", "Reusability studies on nanocellulose adsorbents", "book chapter", "")],
    awards=["Best Oral Presentation Award, International Conference on Traditional and Alternative Medicine (ICTAM 2017), St. Thomas College, Palai"],
    links=dict(scholar="https://scholar.google.com/citations?user=DddC498AAAAJ", orcid="0000-0002-0970-2848", vidwan="418954"),
    other=["Seven years of research experience; four and a half years of teaching",
           "Papers and posters at eight conferences, including the 103rd Indian Science Congress (2016) and the Kerala Science Congress",
           "NEP 2020 orientation programme, UGC Malaviya Mission Teacher Training Centre, University of Calicut (December 2025); national workshop on the operation and maintenance of analytical instruments (2025)"],
)

# ---------------------------------------------------------------- Profiles from the college's "Newman Faculty Profile (Website)" folder
# Keys ending in "_add" are added to what is already on the profile (duplicates dropped); other keys replace it.

UPDATES["dr-mariat-george"]["pubs_add"] = UPDATES["dr-mariat-george"].pop("pubs")

UPDATES["dr-sr-biji-m-p"] = dict(
    edu=[("PhD, Malayalam (thesis: Women and spirituality in Benigna's poetics sketches)", "Mahatma Gandhi University, Kottayam", "2012"),
         ("UGC-NET", "", "2002"),
         ("BEd, Malayalam", "Mahatma Gandhi University, Kottayam", "2001–2002"),
         ("MA, Malayalam (third rank)", "Mahatma Gandhi University, Kottayam", "1999–2001"),
         ("BA, Malayalam (first rank)", "Mahatma Gandhi University, Kottayam", "1995–1998")],
    interests=["Malayalam novel", "Feminist theology and women's spirituality", "Disability studies", "Media and culture"],
    pubs_total=46,
    pubs=[("Biji M. P.", "Ableism: Disability Studies (book)", "Max Books, Kottayam", "2024"),
          ("Biji M. P.", "Seshivadam: Vicharavum Visakalanavum (book)", "Femingo Publishers, Kottayam", "2023"),
          ("Biji M. P.", "Samskaram, Rashtreeyam, Bahujanamadyamangal (book)", "Femingo Books, Kottayam", "2023"),
          ("Biji M. P.", "Bhinnaseshiyude adayalappeduthalukal: Malayala cinimaye munnirthi chila vicharangal", "Vijnanakairali (UGC-CARE)", "2023"),
          ("Biji M. P.", "Veggarayacheritham: cherithrathinte prathirodhapatam", "Sahithyalokam (UGC-CARE)", "2022"),
          ("Biji M. P.", "Daivathodu Mughamugham (book)", "Jeevan Books, Bharananganam", "2021"),
          ("Biji M. P.", "Ee Vazhiyil Ithiri Velicham (book)", "Jeevan Books, Bharananganam", "2021"),
          ("Biji M. P.", "Ammathresiayude Kathukal: Oru Atmeeyavayana (book)", "Jeevan Books, Bharananganam", "2021"),
          ("Biji M. P.", "Theeratha thedalakunnu janmam", "Sahithyalokam (UGC-CARE)", "2021"),
          ("Biji M. P.", "Malayala Novel: Soundaryavum Rashtreeyavum (book)", "Jeevan Books", "2020"),
          ("Biji M. P.", "Samudrasila: midhyathadhya bodhangalkkudayile unmayude aadharasila", "Sahithyalokam (UGC-CARE)", "2020"),
          ("Biji M. P.", "Malayala Novel: Akhyanavum Prathinidhanavum (book)", "Jeevan Books, Bharananganam", "2019"),
          ("Biji M. P.", "Akakkottarathinte Kavalkkari (book)", "Atma Books, Kozhikode", "2018"),
          ("Biji M. P.", "Kochukoottukarude Kochuthresia (book)", "Jeevan Books, Bharananganam", "2017"),
          ("Biji M. P.", "Kaattu Ennodu Paranjathu (book)", "Media House, Calicut", "2016"),
          ("Biji M. P.", "Bible: Oru Streepakshavayana (book)", "The State Institute of Languages, Kerala", "2015"),
          ("Biji M. P.", "Streeyum Aatmeeyathayum (book)", "Oruma Publishers, Thiruvananthapuram", "2014"),
          ("Dr. Sr. Noel Rose (editor)", "Nashtappetta Nanayam (book)", "Sahithya Pravarthaka Sahakarana Sangham, Kottayam", "2014")],
    projects=[("Feminine spirituality in the works of Sarah Joseph: a study based on feminist theology (minor research project)", "University Grants Commission", "", "")],
    guidance="Research guide in Malayalam at the PG and Research Department of Malayalam, Nirmala College, Muvattupuzha (Mahatma Gandhi University).",
    awards=["Best NSS Programme Officer Award, Mahatma Gandhi University (2022)",
            "Official guest representing the Kerala–Lakshadweep NSS at the Republic Day Parade Camp, New Delhi (2025)",
            "Innovative Researcher & Dedicated Academician Award (2020)",
            "Best Woman Research Fellow Award (2014)",
            "Fellowship, Society of Innovative Educationalists & Scientific Research Professionals",
            "First rank, BA Malayalam, and third rank, MA Malayalam, Mahatma Gandhi University"],
    roles=["Member, PG Board of Studies, Mahatma Gandhi University (2020–)",
           "Member, Advisory Committee, National Service Scheme, Mahatma Gandhi University (2023–)",
           "Member, Board of Question Paper Setters, Mahatma Gandhi University; took part in revising the university's BA and MA Malayalam syllabi",
           "Team manager (women), Mahatma Gandhi University contingent, South Zone Inter-University Youth Festival (2012)",
           "Formerly Joint Coordinator, IQAC, Nirmala College, Muvattupuzha"],
    other=["More than 100 talks on All India Radio; external expert for All India Radio auditions (2017)",
           "Directed documentaries and short films, among them a documentary on Mudiyettu, the short film 'U Turn' and 'Arivu' for the Department of Women and Child Development, Idukki",
           "Founded Sahridaya Kootam and Ezhuthukootam, literary groups that train students to speak and write on current issues",
           "Twenty journal articles and nine book chapters in Malayalam",
           "UGC orientation programme, Jawaharlal Nehru University (2015); refresher courses, University of Kerala (2010) and Guru Nanak Dev University (2018)"],
)

UPDATES["dr-sr-bincy-c-j"] = dict(
    edu=[("PhD, Malayalam", "University of Kerala", "2017"),
         ("UGC-NET, Malayalam", "", "2012"),
         ("SET, Malayalam", "Directorate of Higher Secondary Education, Kerala", "2011"),
         ("BEd, Malayalam", "Government College of Teacher Education, Thycaud, Thiruvananthapuram", "2010"),
         ("MA, Malayalam", "Government College for Women, Thiruvananthapuram", "2007"),
         ("BA, Malayalam", "Nirmala College, Muvattupuzha", "2005")],
    exp=[("Assistant Professor & Head, Department of Malayalam", "Newman College, Thodupuzha", "2020–")],
    interests=["Literary criticism"],
    pubs=[("Bincy C. J.", "Malayaalasaahithyatthile sthalakaala vichaarangal: Chinthaavishtayaaya Seethaye adisthaanamaakkiyulla vaayana", "Saahithya Kedaaram", "2025"),
          ("Bincy C. J.", "Ponniratthaal kathayile saamoohika darshanam", "Praacheena Kairali", "2024"),
          ("Bincy C. J.", "Svaathanthurya samara aakhyaanangal Lalithaambika Antharjjanatthinte kathakalil", "Chengazhi (UGC-CARE)", "2024"),
          ("Bincy C. J.", "The impact of the Bible in K. P. Appan's criticism", "Malayalam Literary Survey (UGC-CARE)", "2023"),
          ("Bincy C. J.", "Nadu nashtappettavarude deerghanishvaasangal", "Saahithya Kedaaram", "2022"),
          ("Bincy C. J.", "Sthreenadakavedhiyude saithanthika parisaram", "Malayalam Research Journal (UGC-CARE)", "2015"),
          ("Bincy C. J.", "Adhunikatha aathmakadha ezhuthumbol", "Vijnanakairali (UGC-CARE)", "2015"),
          ("Bincy C. J.", "Christhava darshanathile paristhithika manavikatha", "Vijnanakairali (UGC-CARE)", "2014"),
          ("Bincy C. J. (editor)", "Pashchimaghattam: Jeevanam, Athijeevanam (edited book)", "Jeevan Books", "2023"),
          ("Bincy C. J. (editor)", "Cherukadhayude Varthamanangal (edited book)", "ABPL Publications", "2020"),
          ("Bincy C. J.", "K. P. Appan: Vimarsanam, Dharsanam (book)", "Melinda Books, Thiruvananthapuram", "2019"),
          ("Bincy C. J.", "Jesus Christ (life story)", "The State Institute of Languages, Thiruvananthapuram", "2013")],
    links=dict(vidwan="283755"),
    other=["Twelve book chapters, among them in Folklore Puthuvaayanakal (Femingo Books), Gurumozhikal and Being Newman Being Human (Jeevan Books)",
           "UGC faculty induction programme, HRDC, University of Calicut (2023); refresher course in advanced research methodology, Ramanujan College, University of Delhi (2022)"],
)

UPDATES["afina-mary-saju"] = dict(
    edu=[("PhD, Malayalam (thesis: M. Achuthante Sahithyavimarsana Padhathi)", "St. Thomas College, Pala (Mahatma Gandhi University)", "2019"),
         ("UGC-NET, Malayalam", "", "2014"),
         ("MA, Malayalam Language and Literature", "Nirmala College, Muvattupuzha (Mahatma Gandhi University)", "2013"),
         ("BA, Malayalam", "Mahatma Gandhi University", "2011")],
    exp=[("Assistant Professor, Department of Malayalam", "Newman College, Thodupuzha", "2021–"),
         ("Assistant Professor (in permanent service from September 2020)", "", "2020–2021")],
    interests=["Literary criticism", "Malayalam cinema", "Folklore"],
    pubs_add=[("Afina Mary Saju", "Drushyaparatha: P. F. Mathewsinte kadhakhyanathil", "Sahithyalokam (UGC-CARE)", "2025"),
              ("Afina Mary Saju", "Malayala cinemayile oppanappattukal", "Palai Journal", "2025"),
              ("Afina Mary Saju", "Saidhanthika novel vimarsanathinte prayogathalangal", "Chengazhi (UGC-CARE)", "2024"),
              ("Afina Mary Saju", "Yathrayude leenadhwanikal Unni R.nte kadhakalil", "Thudi", "2015"),
              ("Afina Mary Saju", "Folklore Puthuvayanakal (book)", "Femingo Books", "2024"),
              ("Afina Mary Saju", "Nattuvazhikalile kadhakari", "chapter in Folklore Puthuvayanakal, Femingo Books", "2024"),
              ("Afina Mary Saju", "Vittukodukkalinte sandesham", "chapter in Gurumozhikal, Jeevan Books", "2023")],
    roles=["Department coordinator, NAAC criterion 5; in charge of the department's alumni association",
           "Joint coordinator, Debate and Oratory Club and Arts Club"],
    other=["Took part in preparing the FYUGP syllabus of Mahatma Gandhi University",
           "Faculty induction programme (2021) and refresher course in advanced research methodology, Ramanujan College, University of Delhi (2022)"],
)

UPDATES["dr-neerada-maria-kurian"] = dict(
    edu=[("PhD, Hindi", "Mahatma Gandhi University, Kottayam", "2012"),
         ("SET, Hindi", "LBS Centre", "2005"),
         ("BEd, Hindi", "Mahatma Gandhi University, Kottayam", "2004"),
         ("MA, Hindi", "Mahatma Gandhi University, Kottayam", "2003"),
         ("BA, Hindi", "Mahatma Gandhi University, Kottayam", "2001")],
    exp=[("Assistant Professor & Head, Department of Hindi", "Newman College, Thodupuzha", "2018–"),
         ("Assistant Professor (in permanent service from June 2013)", "", "2013–2018")],
    interests=["Hindi novel", "Hindi language and literature"],
    pubs_add=[("Neerada Maria Kurian", "Chhinnamasta ki sanskritik bahuswarata", "Keral Jyoti", "2025"),
              ("Neerada Maria Kurian", "Sri Rajendra Yadav ka upanyas 'Andekhe Anjaan Pul': ek adhyayan", "Meerayan", "2025"),
              ("Neerada Maria Kurian", "'Pravadparv' mein naree chetana ki abhivyakti", "Research Scholar", "2016"),
              ("Neerada Maria Kurian", "Naresh Mehta ka khandkavya 'Shabari': ek adhyayan", "Research Lines", "2016"),
              ("Neerada Maria Kurian", "Adhunik Hindi upanyas ke jharoke se ek nazar", "Research Lines", "2012"),
              ("Neerada Maria Kurian", "Charithrik visheshtaon se sampann safal upanyas 'Ukhade Huye Log'", "Research Scholar", "2011"),
              ("Neerada Maria Kurian", "Sree Rajendra Yadav ke upanyason mein chitrit madhyavargeeya parivar ki samasyayen", "Research Lines", "2011"),
              ("Neerada Maria Kurian", "Rajendra Yadav ke 'Kulta' mein abhivyakt naree ka adhunik roop", "Baselius Researcher", "2011"),
              ("Neerada Maria Kurian", "Rajendra Yadav ke 'Sara Akash' mein naree mann ka antardwandwa", "Research Lines", "2011"),
              ("Neerada Maria Kurian", "Samakaleen kavita mein stree", "chapter in Samakaleen Hindi Sahitya: Vividh Paridrishya, Aman Prakashan", "2022")],
    projects=[("Naresh Mehta ke kavya mein naree swatantrata (minor research project)", "University Grants Commission", "", "2014")],
    roles=["Member, Board of Studies (FYUGP Hindi), Nirmala College (Autonomous), Muvattupuzha",
           "Chief examiner at centralised valuation camps and question paper setter, Mahatma Gandhi University",
           "Convener, Centre for Indian Knowledge System; editor in charge, college and department magazines; member, MGU-UGP Academic Committee"],
    links=dict(vidwan="283750"),
    other=["UGC orientation programme, HRDC, Kannur University (2020); refresher courses at the University of Calicut (2020), Ramanujan College, University of Delhi (2021, 2022) and Sardar Patel University (2023)"],
)

UPDATES["dr-meera-mathews"] = dict(
    edu=[("PhD, English", "Pondicherry University", "2018"),
         ("UGC-NET, English", "", "2012"),
         ("MA, English", "Mahatma Gandhi University", "2011"),
         ("BA, English", "Mahatma Gandhi University", "2009")],
    exp=[("Assistant Professor, Department of English", "Newman College, Thodupuzha", "2021–")],
    pubs_add=[("Meera Mathews", "Eco-sickness and the crisis of belonging: a study of solastalgic symptoms in Margaret Atwood's MaddAddam trilogy", "International Journal of English and Studies (IJOES)", "2025"),
              ("Meera Mathews", "The problem of untranslatability in translating electronic poetry", "International Journal for Innovative Research in Technology, 10(11)", "2024"),
              ("Sona George, Meera Mathews", "From constitutional morality to post-truth ethics: caste, sentiment and justice in contemporary Malayalam cinema", "New Man & Society", "2023"),
              ("Meera Mathews", "Decision-making skills under pressure", "chapter in The Art of Life: Essential Skills for a Meaningful Journey, Jeevan Books", "2025"),
              ("Meera Mathews", "Courage", "chapter in Being Newman Being Human, Jeevan Books", "2024")],
    roles=["Convener, Student Charter; joint convener, English language lab, department magazine and Communicative English and Soft Skills Club",
           "Joint convener, Rev. John Vallamattom Memorial Lecture"],
    other_add=["Resource person, workshop on research methodology and recent trends in literature, Akal University, Punjab (February 2023)",
               "Resource person, workshop on research methodology, JPM Arts and Science College, Labbakkada (November 2023)",
               "Faculty induction programme (2022) and refresher course in advanced research methodology, Ramanujan College, University of Delhi; international FDP, Kristu Jayanti College, Bengaluru (2022)"],
)

UPDATES["sona-george"] = dict(
    edu=[("UGC-NET", "", ""),
         ("MPhil, English", "Loyola College, Chennai (University of Madras)", "2008–2009"),
         ("MA, English", "Stella Maris College, Chennai (University of Madras)", "2006–2008"),
         ("BA, English", "Newman College, Thodupuzha (Mahatma Gandhi University)", "")],
    exp=[("Assistant Professor, Department of English", "Newman College, Thodupuzha", "2014–")],
    interests=["Literary criticism and theory", "Cultural studies"],
    pubs_add=[("Sona George", "Eco-sickness and the crisis of belonging: a study of solastalgic symptoms in Margaret Atwood's MaddAddam trilogy", "International Journal of English and Studies (IJOES)", "2025"),
              ("Sona George, Meera Mathews", "From constitutional morality to post-truth ethics: caste, sentiment and justice in contemporary Malayalam cinema", "New Man & Society", "2023"),
              ("Sona George", "Communication: the bridge to success", "chapter in The Art of Life: Essential Skills for a Meaningful Journey, Jeevan Books", "2025"),
              ("Sona George", "Compassion", "chapter in Being Newman Being Human, Jeevan Books", "2024")],
)

UPDATES["dr-teena-tomson"] = dict(
    edu=[("PhD, English", "Mahatma Gandhi University", "2021"),
         ("UGC-NET with JRF", "", "2012"),
         ("BEd", "Mahatma Gandhi University", "2011"),
         ("MPhil, English", "Pondicherry University", "2009"),
         ("MA, English", "School of Letters, Mahatma Gandhi University", "2008"),
         ("BA, English", "Newman College, Thodupuzha (Mahatma Gandhi University)", "2006")],
    exp=[("Assistant Professor, Department of English", "Newman College, Thodupuzha", "2021–")],
    interests=["Translation studies", "Cultural studies", "Linguistics", "Indian children's literature"],
    pubs_add=[("Teena Tomson", "Sacred and mundane: a cultural materialist reading of A. K. Ramanujan's poetry", "International Journal of Research and Analytical Reviews", "2025"),
              ("Teena Tomson", "Materialist bond: culturing The Blue Umbrella", "Asian Quarterly: An International Journal of Contemporary Issues", "2024"),
              ("Teena Tomson", "Problem solving: finding creative solutions in complex situations", "chapter in The Art of Life: Essential Skills for a Meaningful Journey, Jeevan Books", "2025"),
              ("Teena Tomson", "Honesty", "chapter in Being Newman Being Human, Jeevan Books", "2024")],
    awards=["UGC Junior Research Fellowship"],
)

UPDATES["dr-sona-jose"] = dict(
    edu=[("PhD, Mathematics (graph theory)", "Anna University of Technology, Chennai", "2015"),
         ("MSc, Mathematics", "Newman College, Thodupuzha (Mahatma Gandhi University)", "2006–2008"),
         ("BSc, Mathematics", "Nirmala College, Muvattupuzha", "2003–2006")],
    exp=[("Assistant Professor & Head, Department of Mathematics", "Newman College, Thodupuzha", "2016–")],
    pubs_add=[("Sona Jose", "Distance pattern distinguishing colouring of graphs", "Mapana Journal of Sciences, 22", "2023")],
    guidance="Research guide in Mathematics, Mahatma Gandhi University, Kottayam.",
    roles=["Reviewer, Journal of Scientific Research and Reports, Asian Journal of Mathematics and Computer Research and British Journal of Mathematics and Computer Science",
           "Member, IQAC (2025–26); coordinator, DBT STAR College Scheme in the department (2021–2024)",
           "Earlier: coordinator, ASAP (2022–23), teacher evaluation (2022–2024) and Women's Forum (2023–24)"],
    other=["Talk on fuzzy sets (2024) and on career opportunities in mathematics (2022), Nirmala College, Muvattupuzha; webinar on recent advances in graph theory, Mount Carmel College, Karukadom (2021)",
           "UGC orientation programme, HRDC, Osmania University (2019); refresher course in mathematics, HRDC, University of Kerala (2020); refresher course in advanced research methodology, Ramanujan College, University of Delhi (2022)"],
)

UPDATES["mohammed-sinan-c-c"] = dict(
    edu=[("MSc, Mathematics", "Indian Institute of Technology Madras", "2024"),
         ("UGC-NET, Mathematical Sciences", "", "2024"),
         ("BSc, Mathematics", "University of Calicut", "2022")],
    exp=[("Assistant Professor, Department of Mathematics", "Newman College, Thodupuzha", "2025–")],
    interests=["Coding theory"],
    roles=["Director, Centre for Skill Development Courses and Career Planning (CSDCCP)", "Internship Nodal Officer", "Joint Coordinator, Scholarships and Grants"],
    other_add=["Invited talk, 'Mathematics: pathways to possibilities', Nirmala College, Muvattupuzha (June 2025)",
               "NEP 2020 orientation and sensitisation programme, UGC-MMTTC, University of Calicut (2025)"],
)

UPDATES["anjujb"] = dict(
    edu=[("PhD, Statistics", "Department of Statistics, Manonmaniam Sundaranar University, Tirunelveli", "2023"),
         ("MSc, Statistics (fourth rank)", "University College, Thiruvananthapuram (University of Kerala)", "2018"),
         ("BSc, Mathematics", "S. N. College for Women, Kollam (University of Kerala)", "2016")],
    exp=[("Assistant Professor & Head, Statistics", "Newman College, Thodupuzha", "2026–")],
    interests=["Panel data modelling", "Time series modelling"],
    roles=["Member, Indian Society for Probability and Statistics, Kerala Statistical Association and the International Association of Research and Development Organisation"],
    links_add=dict(scopus="57483638400", vidwan="695100"),
    other=["Seven papers presented at international conferences (2022)",
           "FDPs on statistical applications and data analytics (SRM Institute of Science and Technology, 2024) and research paper writing (Research Foundation of India, 2025)"],
)

UPDATES["alby-joseph"] = dict(
    edu=[("BEd", "Tamil Nadu Teachers Education University", "2023"),
         ("MSc, Mathematics", "Madurai Kamaraj University", "2021"),
         ("MSc, Statistics", "Nirmala College, Muvattupuzha", "2010"),
         ("BSc, Mathematics", "S. N. College for Women, Kollam (University of Kerala)", "2008")],
    exp=[("Assistant Professor on Contract, Statistics", "Newman College, Thodupuzha", "")],
    interests=["Statistics"],
    pubs_add=[("Alby Joseph", "Basic statistical tools and tests applied in research work", "International Journal of Research and Analytical Reviews, 7(1)", "2020")],
    roles=["Joint convener, open courses, academic innovations, orientation council for add-on courses and Lab E block"],
    other=["Twelve years of teaching experience",
           "Resource person, workshops on quantitative data analysis, Mount Carmel College (2025, 2026)"],
)

UPDATES["souji-s"] = dict(
    edu=[("PhD, Taxonomy", "University of Kerala (Kariavattom campus)", "2019"),
         ("MPhil, Aquatic Biology and Fisheries", "University of Kerala (Kariavattom campus)", "2013"),
         ("MSc, Zoology", "Mar Ivanios College (University of Kerala)", "2006"),
         ("BEd, Natural Science", "University of Kerala", "2004"),
         ("BSc, Zoology", "University of Kerala", "2002")],
    exp=[("Assistant Professor on Contract, Department of Zoology", "Newman College, Thodupuzha", "2023–")],
    interests=["Taxonomy of molluscs", "Marine biology and biodiversity", "Molecular biology and phylogenetics", "Bioinformatics"],
    pubs_add=[("Souji S., Alison Shaji Jacob, Jisha Jacob", "Innovative strategies for sustainable agriculture: the role of integrated farming system", "African Journal of Biomedical Research, 27(5S): 404–409", "2024"),
              ("Souji S., Tresa Radhakrishnan", "New record of Hyotissa species (Bivalvia: Ostreoida: Gryphaeidae) from India with taxonomic description", "Journal of the Marine Biological Association of India, 59(1)", "2017"),
              ("Souji S., Tresa Radhakrishnan", "Trawl bycatch diversity of bivalves (Mollusca: Bivalvia) in Neendakara fishing harbour, Kollam", "International Journal of Science and Research", "2015"),
              ("Souji S., Tresa Radhakrishnan", "New distribution record and taxonomy of two Cucullaeidae species (Bivalvia: Arcacea) from Thermal Beach, Thoothukudi, south-east coast of India", "International Journal of Science and Research", "2015"),
              ("Souji S., Tresa Radhakrishnan", "New report and taxonomic comparison of Anadara and Tegillarca species of Arcidae (Bivalvia: Arcoidea) from the southern coast of India", "International Journal of Science and Research", "2015"),
              ("Souji S., Tresa Radhakrishnan", "New distribution record of anomiid species (Bivalvia: Anomiidae) from Vizhinjam, south-west coast of India", "International Journal of Science and Research", "2015"),
              ("Souji S., Shibu Vardhanan Y., Tresa Radhakrishnan", "New record of two Pinnidae species (Bivalvia: Pinnidae): DNA barcoding (COI) and morphological analysis", "Indian Journal of Scientific Research, 8(1): 159–168", "2014"),
              ("Souji S., Shibu Vardhanan Y., Tresa Radhakrishnan", "New records of five Barbatia species from the Arcidae family (Mollusca: Bivalvia) from the south-east coast of India", "Indian Journal of Scientific Research", "2014"),
              ("Souji S., Tresa Radhakrishnan", "New record of Spondylus limbatus G. B. Sowerby II, 1847 (Bivalvia: Spondylidae) from Vizhinjam, Kerala", "Indian Journal of Life Sciences, 4(1): 129–134", "2014"),
              ("Souji S.", "Food security and integrated farming", "Journal of Aquatic Biology and Fisheries, 2: 745–751", "2014")],
    roles=["Faculty Advisor (2025–26)", "Permanent author member, Marine Biological Association of India"],
    links=dict(scholar="https://scholar.google.com/citations?user=iMGSPnsAAAAJ&hl=en"),
    other=["Papers at sixteen international and national seminars, among them the Animal Taxonomy Summit of the Zoological Survey of India (2024) and AIST 2025 at Newman College"],
)

UPDATES["alison-shaji-jacob"] = dict(
    edu=[("CSIR-NET, Life Sciences", "", "2024"),
         ("MSc, Zoology", "St. Teresa's College, Ernakulam", "2023"),
         ("BSc, Zoology", "Sacred Heart College, Thevara", "2021")],
    exp=[("Assistant Professor on Contract, Department of Zoology", "Newman College, Thodupuzha", "2024–")],
    interests=["Molecular biology", "Developmental biology", "Human physiology"],
    pubs_add=[("Alison Shaji Jacob, Souji S., Jisha Jacob", "Innovative strategies for sustainable agriculture: the role of integrated farming system", "African Journal of Biomedical Research, 27(5S): 404–409", "2024"),
              ("Alison Shaji Jacob, Souji S.", "Adaptation to technology: staying relevant in a digital age", "chapter in The Art of Life: Essential Skills for a Meaningful Journey, Jeevan Books", "2025")],
    other=["Resource person, Floresco Lecture Series, Mar Thoma College, Malappuram",
           "Resource person, national seminar on biodiversity and the importance of kavu (sacred groves), organised with the Kerala Forest Department and the National and State Medicinal Plant Boards"],
)

UPDATES["sr-therese"] = dict(
    edu=[("PhD, Clinical Psychology", "University of Santo Tomas, Manila", "2022"),
         ("MA, Psychology", "IGNOU", "2018"),
         ("BSc, Chemistry", "Mahatma Gandhi University", "2013")],
    # Head of the Department 2023–2026; Fr. Georgekutty from 2026 (the college, 6 December 2026)
    exp=[("Head, Department of Psychology", "Newman College, Thodupuzha", "2023–2026"),
         ("Assistant Professor on Contract, Department of Psychology", "Newman College, Thodupuzha", "2023–")],
    interests=["Clinical psychology", "Psychological distress among children of alcoholic fathers"],
    pubs_add=[("Cinjumol Thomas", "A qualitative study on psychological distress among children of alcoholic fathers during the Covid-19 pandemic", "International Journal of Indian Psychology", ""),
              ("Cinjumol Thomas", "Efficacy of an online positive cognitive processing intervention programme (PCPI) on psychological distress among children of alcoholic fathers", "IAHRW International Journal of Social Sciences", ""),
              ("Cinjumol Thomas", "Demographic variables predicting psychological distress among children of alcoholic fathers in Kerala, India", "IAHRW International Journal of Social Sciences", ""),
              ("Cinjumol Thomas", "Advertising and psychology: understanding the power of persuasion", "Journal of Manuscript Studies", ""),
              ("Cinjumol Thomas", "Mindfulness: being present in a busy world", "chapter in The Art of Life: Essential Skills for a Meaningful Journey", "")],
)

UPDATES["tony-george"] = dict(
    edu=[("UGC-NET, Political Science", "", "2018"),
         ("MPhil, Political Science", "University of Kerala", "2017"),
         ("MA, Political Science", "University of Hyderabad", "2013"),
         ("BA, History", "University of Madras", "2011")],
    exp=[("Assistant Professor & Head, Department of Political Science", "Newman College, Thodupuzha", "2025–")],
    interests=["Indian politics", "Political sociology", "Political theory", "International relations and security studies"],
)

UPDATES["ms-maria-mathew"] = dict(
    edu=[("BEd, Commerce", "Tamil Nadu Teachers Education University", "2022"),
         ("UGC-NET, Commerce", "", "2019"),
         ("SET, Commerce", "LBS Centre for Science & Technology", "2018"),
         ("MBA, Financial Management", "Bharathiar University, Coimbatore", "2018"),
         ("MCom, Finance", "Nirmala College, Muvattupuzha", "2015"),
         ("BCom, Computer Applications", "St. Joseph's College, Moolamattom", "2013")],
    exp=[("Assistant Professor on Contract", "Newman College, Thodupuzha", "2016–")],
    interests=["Finance"],
    pubs_add=[("Maria Mathews", "The role of artificial intelligence in transforming marketing practices", "International Journal of Multidisciplinary Educational Research", "2025")],
    roles=["Joint coordinator, Newman Self-Financing Forum (NESFF) and student feedback; member, Discipline Committee and Minority Cell"],
)

UPDATES["kiran-j-kattakkayam"] = dict(
    edu=[("BEd, Commerce", "Tamil Nadu Teachers Education University", "2024"),
         ("MCom", "Mahatma Gandhi University, Kottayam", "2016"),
         ("BCom", "Mahatma Gandhi University, Kottayam", "2014")],
    exp=[("Assistant Professor on Contract", "Newman College, Thodupuzha", "2019–")],
    interests=["Commerce"],
    roles=["Class tutor, BCom Logistics Management with Marketing (2024–2028 batch)",
           "Coordinator, Newman Women Cell; joint coordinator, Music Club and Debate and Oratory Club; member, NESFF and Discipline Committee"],
)

UPDATES["sachin-jacob"] = dict(
    edu=[("BEd, Commerce", "University College of Teacher Education, Vaikom", "2006"),
         ("MCom", "Mahatma Gandhi University, Kottayam", "2004"),
         ("BCom", "Mahatma Gandhi University, Kottayam", "2001")],
    exp=[("Assistant Professor on Contract", "Newman College, Thodupuzha", "2022–")],
    interests=["Commerce"],
    roles=["Head, BCom Logistics Management with Marketing and BCom Computer Applications",
           "Coordinator, Newman Placement Cell; member, NESFF and Discipline Committee"],
    other=["Eleven years of teaching experience"],
)

# Official college e-mail addresses given in the forms (only @newmancollege.ac.in addresses are used)
FAC_EMAIL = {
    "dr-anju-t-r": "anju.tr@newmancollege.ac.in", "sri-biju-peter": "bijupeter@newmancollege.ac.in", "dr-cintil-jose-chirayil": "cintiljose@newmancollege.ac.in",
    "ms-maria-mathew": "mariamathews@newmancollege.ac.in", "kiran-j-kattakkayam": "kiranjkattakayam@newmancollege.ac.in", "sr-therese": "srtherese@newmancollege.ac.in",
    "mohammed-sinan-c-c": "sinan@newmancollege.ac.in", "sona-george": "sonageorge@newmancollege.ac.in", "alby-joseph": "albybibin@newmancollege.ac.in",
    "dr-sona-jose": "sona.jose@newmancollege.ac.in", "anjujb": "anjujb@newmancollege.ac.in", "afina-mary-saju": "drafinamarysaju@newmancollege.ac.in",
    "dr-meera-mathews": "meeramathews@newmancollege.ac.in", "dr-neerada-maria-kurian": "drneeradamaria@newmancollege.ac.in", "souji-s": "soujis@newmancollege.ac.in",
    "dr-sr-bincy-c-j": "dr.sr.bincy@newmancollege.ac.in", "alison-shaji-jacob": "alisonshajijacob@newmancollege.ac.in",
}

# Placeholder entries (from Instagram announcements) that a teacher's own list now covers
DROP_PUBS = {"dr-anju-t-r": {"Scholarly article"}, "dr-neerada-maria-kurian": {"Article in a peer-reviewed journal (Kerala Jyothi, Hindi)"}}

# Research supervision from the Department of Chemistry's list of scholars and guides (30 November 2026)
UPDATES.setdefault("dr-cincy-george", {})["guidance"] = (
    "Research guide in Chemistry, Mahatma Gandhi University (Research Centre, Newman College). "
    "Scholars under supervision: Liz George, Sr. Emy Tomy and Joicy George.")
UPDATES.setdefault("dr-alex-joseph", {})["guidance"] = (
    "Research guide in Chemistry, Mahatma Gandhi University (Research Centre, Newman College). "
    "Scholars under supervision: Meenu Eldhose and Roshny Roy.")

# Publication details found online (30 November 2026), for entries that were missing a journal, year or other details.
# Key: the start of the title (lower case). Value: (authors or None, venue or None, year or None); None keeps what is there.
PUB_DETAILS = {
    "preparation and characterization of poly(butylene succinate) bionanocomposites": (
        "Jithin Joy, Cintil Jose, Srirama B. Varanasi, Lovely P. Mathew, Sabu Thomas, Srikanth Pilla",
        "Journal of Renewable Materials, 4(5), 351–364 (doi:10.7569/JRM.2016.634128)", "2016"),
    "ardl bound test cointegration modelling for covid-19": (
        None, "Journal of Statistics Applications & Probability, 12(2), 689–700 (doi:10.18576/jsap/120230)", "2023"),
    "modelling covid-19 time series data": (None, "Book, Book Publisher International (ISBN 978-81-19761-35-9)", "2023"),
    "self-healing polymers in medical devices": (
        None, "chapter in Biomedical Applications of Self-Healing Polymers (eds. Robin Augustine, Jithin Joy, Runcy Wilson, Ravin Narain), Elsevier (ISBN 978-0-443-40639-3)", "2026"),
    "a qualitative study on psychological distress among children of alcoholic fathers": (
        "Cinjumol Thomas, Lucila O. Bance", "International Journal of Indian Psychology, 10(4) (doi:10.25215/1004.140)", "2022"),
    "demographic variables predicting psychological distress among children of alcoholic fathers": (
        "Cinjumol Thomas, Lucila O. Bance", "IAHRW International Journal of Social Sciences Review", None),
    "efficacy of an online positive cognitive processing intervention programme": (
        None, "IAHRW International Journal of Social Sciences Review", None),
    "articles in navigating the future: integrating ecology": (
        None, "Navigating the Future: Integrating Ecology, Sustainable Development and Global Economic Growth (ISBN 978-1-105-89284-4)", None),
    "article in the fragile web: climate change": (
        None, "The Fragile Web: Climate Change, Biodiversity, Ecosystem Health and Sustainability (ISBN 978-1-105-48642-5)", None),
}
