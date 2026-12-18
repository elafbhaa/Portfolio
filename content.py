"""Everything the portfolio says. Edit this file to update the site."""

NAME = "Elaf Bahaa Aldein"
TITLE = "Oracle ERP consultant, data scientist and certified trainer (TOT)"
LOCATION = "Perak, Malaysia"
EMAIL = "elafbhaa0@gmail.com"
GMAIL = f"https://mail.google.com/mail/?view=cm&fs=1&to={EMAIL}"
PHONE = "+60 11 2166 4432"
WHATSAPP = "https://wa.me/601121664432"
LINKEDIN = "https://www.linkedin.com/in/elaf-bahaa-aldein-50b7552aa/"
GITHUB = "https://github.com/elafbhaa"

# ---- Top banner: the second line is shown large and in italics
HEADLINE = ("Data at", "work")
INTRO = (
    "I\u2019m Elaf Bahaa Aldein, an Oracle ERP consultant with 14+ years in oil and gas. "
    "I also build deep learning models and train teams."
)

# ---- Project cards, in the order they appear on the page.
# You can change any text. Do not change "id": it connects a card to its demo in elaf_port.py.
PROJECTS = [
    {
        "id": "emotion", "kind": "AI and data", "title": "Emotion recognition", "art": "emotion.svg",
        "text": "A deep learning model that reads a customer review and detects the feeling behind it.",
        "challenge": "Three out of four SHEIN reviews were happy, so a model could look accurate while missing the unhappy customers.",
        "contribution": "I compared LSTM, GRU and Bi-LSTM models on 40,000+ reviews, then used data augmentation and focal loss "
                        "to balance the classes. Macro-F1 rose from 58.34% to 67.45%.",
        "tags": ["Python", "TensorFlow / Keras", "LSTM", "NLP", "Streamlit"],
    },
    {
        "id": "images", "kind": "AI and data", "title": "AI image recognition", "art": "images.svg",
        "text": "Deep learning models that recognise handwritten numbers and clothing items from a photo.",
        "challenge": "Models trained on small, clean images often fail on real phone photos, and a confident wrong "
                     "answer looks worse than no answer at all.",
        "contribution": "I trained CNNs on MNIST (98.6% test accuracy) and Fashion-MNIST (88.3%), added photo cleaning that "
                        "removes the background and centres the item, and a check that politely refuses busy photos "
                        "instead of guessing. Both models run in one live Streamlit app.",
        "tags": ["Python", "TensorFlow / Keras", "CNN", "Computer vision", "Streamlit"],
    },
    {
        "id": "games", "kind": "AI and data", "title": "Video game sales dashboard", "art": "games.svg",
        "text": "An interactive dashboard covering 16,719 game releases.",
        "challenge": "Sales figures spread over thousands of releases, platforms and regions are hard to compare in a table.",
        "contribution": "I cleaned the data, built a dashboard with filters that update every chart, and added a random forest "
                        "model that estimates global sales.",
        "tags": ["Python", "Scikit-learn", "Pandas", "NumPy", "Streamlit"],
    },
    {
        "id": "petco", "kind": "Web", "title": "PETCO website and intranet", "art": "website.svg",
        "text": "The company\u2019s public site in English and Arabic, plus its internal portal.",
        "challenge": "PETCO needed an official website for readers of both English and Arabic, and one internal place for staff.",
        "contribution": "I developed and launched the bilingual public website and designed the Corporate Intranet Portal.",
        "tags": ["PHP", "MySQL", "JavaScript", "HTML / Bootstrap"],
    },
    {
        "id": "upgrade", "kind": "Oracle ERP", "title": "ERP system upgrade", "art": "upgrade.svg",
        "text": "Leading PETCO\u2019s Oracle upgrade, from requirements to user training.",
        "challenge": "An ERP upgrade touches every module, so contractors, departments and end users all have to move together.",
        "contribution": "I led the upgrade with full Oracle support across modules: coordinated outsourced contractors, defined "
                        "user requirements, facilitated UAT and delivered post-implementation training.",
        "tags": ["Oracle EBS", "Requirements", "UAT", "Training"],
    },
    {
        "id": "training", "kind": "Training", "title": "Training and teaching", "art": "training.svg",
        "text": "Training ERP users in oil and gas, and teaching computer science at university.",
        "challenge": "A new system only helps when the people using it understand it.",
        "contribution": "As a Certified Trainer (TOT), I deliver training across different domains, not just ERP. I trained Oracle "
                        "ERP users at PETCO and GNPOC, and taught computer science at two universities in Sudan.",
        "tags": ["ERP user training", "Post-implementation training", "Tutorials and labs", "Student assessment",
                 "Systems analysis and design", "Advanced databases", "Software engineering"],
    },
    {
        "id": "experience", "kind": "Oracle ERP", "title": "14+ years of experience", "art": "experience.svg",
        "text": "My career in Oracle ERP, teaching and web development, role by role.",
    },
]

ABOUT = [
    "I have spent 14+ years supporting Oracle E-Business Suite at PETCO and GNPOC: HR, Finance, Supply Chain and "
    "Enterprise Asset Management, along with upgrades, custom forms and reports, workflows and SplashBI reporting.",
    "I am also a Certified Data Scientist (CDSP) who builds machine learning pipelines, CNNs and LSTM models, and "
    "puts them online as working apps. I work in Arabic and English.",
]

EDUCATION = [
    ("2013 \u2013 2014", "MSc Computer Science (Software Engineering)", "University of Khartoum"),
    ("2005 \u2013 2010", "BSc (Honours) Computer Science", "University of Khartoum"),
]
LANGUAGES = "Arabic (native), English (very good: reading, writing and speaking)"

CERTIFICATES = [
    # TOT: fill in the real date and provider, remove the # and move the line to its place by date
    # ("Month Year", "Training of Trainers (TOT)", "Provider, Country"),
    ("Sep – Dec 2026", "Deep Learning Master Class", "Epsilon Training Center, Egypt"),
    ("Nov 2025 – Jun 2026", "Certified Data Scientist Professional (CDSP)", "Epsilon Training Center, Egypt"),
    ("Oct 2025", "Oracle Cloud Infrastructure (OCI) Foundations Associate", "Oracle"),
    ("Aug 2025", "Cognitive Project Management for AI (CPMAI)", "Engineering Tracks Center, Egypt"),
    ("Mar – Apr 2024", "Business Analysis (PMI-PBA) training", "Engineering Tracks Center, Egypt"),
    ("Jan 2024", "Project Management Professional (PMP) training", "Engineering Tracks Center, Egypt"),
    ("Aug – Dec 2023", "Certified Data Analyst Professional (CDAP)", "Epsilon Training Center, Egypt"),
    ("Nov 2022", "Oracle Database 19c", "LKS Training Center, Sudan"),
    ("Sep 2017", "Oracle R12.x: Building OA Framework Applications", "Dubai, UAE"),
]

# ---- Jobs: (dates, title, employer, group, points)
ROLES = [
    ("Sep 2017 – Present", "System Analyst", "Petrolines for Crude Oil Ltd. (PETCO), Sudan", "Oracle ERP", [
        "Lead support for Oracle ERP modules across departments, including system administration and troubleshooting.",
        "Led the ERP System Upgrade Project: contractors, user requirements, UAT and post-implementation training.",
        "Develop SQL scripts in TOAD for custom reports; support HR payroll cycles and Finance period-end closing.",
        "Administer users, responsibilities, menus, alerts and Delegations of Authority; support SplashBI reports.",
        "Designed the Corporate Intranet Portal and launched the bilingual PETCO website.",
    ]),
    ("Mar 2015 – Aug 2017", "Assistant System Analyst", "Petrolines for Crude Oil Ltd. (PETCO), Sudan", "Oracle ERP", [
        "Provided Oracle ERP support and system administration, reducing downtime and improving workflow.",
        "Gathered and documented user requirements, and trained staff on new systems and features.",
    ]),
    ("May 2014 – Feb 2015", "Oracle ERP Techno-Functional Consultant", "Focus R Consultancy and Technology (India), at GNPOC", "Oracle ERP", [
        "Configured, maintained and enhanced HR, eAM, Supply Chain and Finance modules.",
        "Trained staff on new modules and business workflows.",
    ]),
    ("Apr 2012 – Apr 2014", "Oracle ERP Modules Consultant", "Chain-Sys (India), at GNPOC", "Oracle ERP", [
        "Functional and technical support across HR, eAM, Supply Chain and Finance.",
        "Managed Oracle eBS administration: patching, cloning, monitoring and performance tuning.",
    ]),
    ("Dec 2010 – Mar 2012", "Oracle ERP System Administrator", "Greater Nile Petroleum Operating Company (GNPOC), Sudan", "Oracle ERP", [
        "Customized ERP modules for South & North Oil Blocks, with workflows separating MRs/SRs and POs by region.",
        "Created custom control rules in the Purchase Requisition and Purchase Order forms.",
    ]),
    ("2010 – 2013", "Teacher & Teaching Assistant, Computer Science", "Sudan International University and University of Khartoum", "Teaching & Web", [
        "Taught Systems Analysis & Design, Advanced Databases and Software Engineering.",
    ]),
    ("2010 – 2011", "PHP Full Stack Web Developer (National Service)", "National Information Center, Sudan", "Teaching & Web", [
        "Built national intranet portals and government web applications in PHP and MySQL.",
    ]),
]

# ---- Skills: area -> (skills, where they were used)
SKILLS = {
    "Oracle ERP": (
        ["EBS R12 (HR, Finance, Supply Chain, eAM)", "Oracle Forms & Reports", "XML Publisher", "Workflow", "Alerts",
         "Concurrent Programs", "OA Framework", "Patching & Cloning", "Performance Tuning"],
        "PETCO and GNPOC, since December 2010",
    ),
    "AI & Deep Learning": (
        ["TensorFlow / Keras", "CNN", "LSTM / GRU / Bi-LSTM", "NLP", "Embeddings", "Data Augmentation", "Focal Loss", "Macro-F1 Evaluation"],
        "Emotion Recognition from Text and AI Image Recognition",
    ),
    "Data Science": (
        ["Python", "Pandas", "NumPy", "Scikit-learn", "EDA", "Feature Engineering", "Data Visualization", "Streamlit"],
        "ML Insights Dashboard, Emotion Recognition and AI Image Recognition apps",
    ),
    "Databases & BI": (
        ["SQL", "Oracle Database 19c", "MySQL", "SQL Server", "TOAD", "SQL*Loader", "Data Migration", "SplashBI"],
        "PETCO reporting and web portals",
    ),
    "Cloud & Web": (
        ["Oracle Cloud Infrastructure (OCI)", "PHP", "JavaScript", "HTML", "Bootstrap"],
        "PETCO website and intranet, National Information Center portals",
    ),
    "Business Analysis & PM": (
        ["Requirements Gathering", "UAT", "User Training", "Contractor Coordination", "UML", "Documentation"],
        "PETCO ERP System Upgrade Project",
    ),
    "Training & Teaching": (
        ["Certified Trainer (TOT)", "ERP User Training", "Post-Implementation Training", "Tutorials & Labs",
         "Student Assessment", "Systems Analysis & Design", "Advanced Databases", "Software Engineering"],
        "PETCO, GNPOC, Sudan International University and University of Khartoum",
    ),
}

# ---- Your public address: used for the direct link to each project
SITE = "https://elafbahaa.streamlit.app"

# ---- The three track boxes under the projects: title, text, skills and the projects that prove it
TRACKS = [
    {
        "title": "Oracle ERP & Systems Analysis", "color": "blue",
        "text": "14+ years leading Oracle E-Business Suite support, upgrades, custom Forms/Reports, Workflows, and SplashBI "
                "reporting for major oil & gas operators.",
        "skills": ["EBS R12", "Forms & Reports", "Workflow", "SQL", "SplashBI", "UAT"],
        "projects": ["upgrade", "petco", "experience"],
    },
    {
        "title": "Data Science & Deep Learning", "color": "green",
        "text": "Certified Data Scientist (CDSP) building end-to-end ML pipelines, CNNs, and LSTM/NLP models deployed as "
                "interactive Streamlit web applications.",
        "skills": ["Python", "TensorFlow / Keras", "LSTM", "NLP", "Scikit-learn", "Pandas"],
        "projects": ["emotion", "images", "games"],
    },
    {
        "title": "Versatile Certified Trainer (TOT)", "color": "amber",
        "text": "Capable of delivering training across different domains, not just ERP. Trained Oracle ERP users at PETCO and "
                "GNPOC, and taught computer science at two universities in Sudan.",
        "skills": ["ERP user training", "Post-implementation training", "Tutorials and labs"],
        "projects": ["training", "experience"],
    },
]

# ---- Which project belongs to which job, shown as a button in the career section (job title: project id)
ROLE_PROJECTS = {
    "System Analyst": ["upgrade", "petco"],
    "Teacher & Teaching Assistant, Computer Science": ["training"],
}

# ---- Contact: topic -> first line of the message
TOPICS = {
    "Oracle ERP": "I saw your portfolio and would like to talk about Oracle ERP.",
    "Data and AI": "I saw your portfolio and would like to talk about data science and AI.",
    "Training": "I saw your portfolio and would like to talk about training.",
    "Something else": "I saw your portfolio and would like to get in touch.",
}
