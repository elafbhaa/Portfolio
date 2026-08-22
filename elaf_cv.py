
import streamlit as st

st.set_page_config(page_title="Elaf Bahaa – CV", page_icon="📄", layout="wide")

# ============================
#   SIDEBAR MENU
# ============================

menu = st.sidebar.radio(
    "📌 Navigate CV Sections",
    [
        "Summary",
        "Experience",
        "Education",
        "Training & Certifications",
        "Technical Skills",
        "Achievements",
        "Personal Information",
        "References"
    ]
)

# ============================
#   PAGE HEADER
# ============================

st.markdown(
    """
    <h1 style='text-align:center; font-size:60px; font-weight:800; margin-bottom:10px;'>
        Elaf Bahaa Aldein Almubark Ali
    </h1>
    <h3 style='text-align:center; color:#4f4f4f; font-size:26px;'>
        Oracle ERP Techno‑Functional Specialist • Software Engineer • AI/ML Practitioner
    </h3>
    <p style='text-align:center; font-size:18px;'>
        📧 elafbhaa0@gmail.com &nbsp; | &nbsp; 📞 +20 1124701815 &nbsp; | &nbsp; Cairo, Egypt <br>
        <a href='https://github.com/elafbhaa' target='_blank'>GitHub</a> &nbsp; | &nbsp;
        <a href='https://www.linkedin.com/in/elaf-bahaa-aldein-50b7552aa/' target='_blank'>LinkedIn</a>
    </p>
    <hr>
    """,
    unsafe_allow_html=True
)

# ============================
#   SECTIONS LOGIC
# ============================

if menu == "Summary":
    st.header("📌 Career Summary")
    st.write("""
    Elaf Bahaa is a technology-driven professional specializing in Oracle ERP support, system development, analytical dashboards, and AI/ML predictive solutions. Her work focuses on improving business efficiency, automating workflows, and delivering data-driven insights for strategic decision-making.
    """)

elif menu == "Experience":
    st.header("💼 Job Experience")

    st.subheader("Software Engineer – PETCO, Sudan (2017–Present)")
    st.write("""
    - Oracle ERP modules support and administration  
    - Requirements analysis, system development, and enhancements  
    - Developed PETCO public website and corporate intranet portal  
    - Delivered post‑implementation support and upgrades  
    """)

    st.subheader("ICT Teacher – Parents British International School, Cairo (2023–2024)")
    st.write("""
    - Delivered ICT curriculum for Oxford Primary & Lower Secondary  
    - Developed lesson plans on digital literacy, safe internet use, and coding  
    """)

    st.subheader("System Analyst – PETCO, Sudan (2015–2017)")
    st.write("""
    - ERP support, troubleshooting, and requirements gathering  
    - Delivered training and documentation  
    """)

    st.subheader("Oracle ERP Techno‑Functional Consultant – GNPOC (2014–2015)")
    st.write("""
    - Supported HR, eAM, Supply Chain, and Finance modules  
    - Conducted training and stakeholder engagement  
    """)

    st.subheader("Oracle ERP Consultant – Chain‑Sys India (2012–2014)")
    st.write("""
    - Functional & technical support across ERP modules  
    - Managed eBS administration, patching, cloning, and tuning  
    """)

    st.subheader("Teaching Assistant – University of Khartoum (2010–2013)")
    st.write("""
    - Delivered tutorials, labs, assessments, and academic support  
    """)

    st.subheader("Teacher – Sudan International University (2011–2013)")
    st.write("""
    - Taught Systems Analysis, Advanced Databases, Software Engineering  
    """)

    st.subheader("PHP Full Stack Developer – National Information Center (2010–2011)")
    st.write("""
    - Portal administration and government web development  
    """)

elif menu == "Education":
    st.header("🎓 Education")
    st.write("""
    **MSc in Computer Science (Software Engineering)**  
    University of Khartoum, 2013–2014  

    **BSc in Computer Science (Honors)**  
    University of Khartoum, 2005–2010  
    """)

elif menu == "Training & Certifications":
    st.header("📚 Training & Certifications")
    st.write("""
    - Certified Data Scientist Professional (CDSP), 2026  
    - OCI Foundations Associate, 2025  
    - CPMAI – AI Project Management, 2025  
    - PHP Full Stack Web Development, 2024  
    - PMI‑PBA – Business Analysis, 2024  
    - PMP – Project Management Professional, 2024  
    - Certified Data Analyst Professional (CDAP), 2023  
    - Oracle Database 19c, 2022  
    - Business Analysis, 2022  
    - GITEX Global Workshop, Dubai 2021  
    - SQL Server Trainings (2014–2020)  
    - Oracle R12.x OA Framework, 2017  
    - Oracle ERP Technical & Admin Trainings (2010–2016)  
    """)

elif menu == "Technical Skills":
    st.header("🛠 Technical Skills")
    st.write("""
    ### Data Analysis & ML
    - Pandas, NumPy  
    - EDA, preprocessing, ML deployment  

    ### Web Development
    - PHP, JS, HTML, Bootstrap  
    - Joomla CMS  

    ### Databases
    - SQL, Oracle, MySQL  
    - SQL Developer, TOAD  

    ### Oracle Technologies
    - Reports, XML Publisher, Forms, Alerts, Workflow  

    ### Tools
    - Microsoft Office, SplashBI, WinSCP  
    """)

elif menu == "Achievements":
    st.header("🏆 Key Achievements")
    st.write("""
    - Built PETCO Corporate Intranet Portal  
    - Developed PETCO public website  
    - Led ERP System Upgrade Project  
    - Designed Maintenance Management System (Franco Pinto)  
    - Built Tourism Website for Sudan  
    - Developed Library System (English & Arabic)  
    - Customized ERP modules for GNPOC operations  
    """)

elif menu == "Personal Information":
    st.header("📄 Personal Information")
    st.write("""
    - Gender: Female  
    - Date of Birth: 12‑Sep‑1988  
    - Nationality: Sudanese  
    - Marital Status: Married  
    - Religion: Muslim  
    - National Service: Completed  
    """)

elif menu == "References":
    st.header("📞 References")
    st.write("Available upon request.")

# ============================
#   FOOTER
# ============================


st.markdown("""     ---
<div style='text-align: center; font-size: 18px; color: #999;'>

© 2026 Elaf Bahaa Aldein • All Rights Reserved • 
<a href="mailto:elafbhaa0@gmail.com" style="color:#999; text-decoration:none;">Email</a> • 
<a href="https://github.com/elafbhaa" target="_blank" style="color:#6e6e6e; text-decoration:none;">GitHub</a> • 
<a href="https://www.linkedin.com/in/elaf-bahaa-aldein-50b7552aa/" target="_blank" style="color:#0A66C2; text-decoration:none;">LinkedIn</a> •
<a href="https://wa.me/201557549995?text=Hi%20Elaf,%20I%20visited%20your%20Video%20Game%20Dashboard" 
target="_blank" style="color:#25D366; text-decoration:none;">WhatsApp
</a>
</div>
""", unsafe_allow_html=True)
