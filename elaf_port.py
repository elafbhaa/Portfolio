
import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(page_title="Elaf Bahaa – CV", page_icon="📄", layout="wide")

# ============================
#   SIDEBAR MENU
# ============================

menu = st.sidebar.radio(
    "🔴 Explore My Profile 🔴",
    [
        
        "Home",
        "About Me",
        "Experience",
        "Education",
        "Certifications",
        "Services",
        "Achievements",
        "Contact"
    ]
)

# ============================

# ============================
#   SOCIAL ICONS (TOP RIGHT)
# ============================

components.html(
    """
    <style>
    .top-right-icons {
        position: fixed;
        top: 15px;
        right: 25px;
        z-index: 9999;
    }
    .top-right-icons a {
        margin-left: 15px;
        text-decoration: none;
    }
    </style>

  <div class="top-right-icons">

    <a href="mailto:elafbhaa0@gmail.com" target="_blank">
        <img src="https://cdn-icons-png.flaticon.com/512/732/732200.png" width="28">
    </a>

    <a href="https://github.com/elafbhaa" target="_blank">
        <img src="https://cdn-icons-png.flaticon.com/512/5968/5968866.png" width="28">
    </a>

    <a href="https://www.linkedin.com/in/elaf-bahaa-aldein-50b7552aa/" target="_blank">
        <img src="https://cdn-icons-png.flaticon.com/512/174/174857.png" width="28">
    </a>

    <a href="https://wa.me/201557549995" target="_blank">
        <img src="https://cdn-icons-png.flaticon.com/512/733/733585.png" width="28">
    </a>

 

</div>

    """,
    height=80,
)


# ============================
#   PAGE HEADER
# ============================

col1, col2 = st.columns([2,1])

with col1:
    st.markdown(
    """
       
    <h1 style="text-align:left; font-size:60px; font-weight:800; margin-bottom:10px;">
    Elaf Bahaa Aldein
    </h1>

    <h6 style="text-align:left; font-size:40px; font-weight:600; margin-top:-10px;">
        &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Oracle ERP Techno- Functional Consultant & 
    </h6>
    <h6 style="text-align:left; font-size:40px; font-weight:600; margin-top:-10px;">
          &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Dashboard Analysis & AI/ Machine Learning
    </h6>

    <hr>
    """,
    unsafe_allow_html=True
)

with col2:
    st.image("logo.png", width=205)   # <-- your image in same folder






# ###################



# ###################

# ============================
#   SECTIONS LOGIC
# ============================
st.markdown("""
<style>
.explore-button {
    display: inline-block;
    background-color: #ef4444;
    color: white;
    padding: 12px 22px;
    border-radius: 10px;
    font-size: 18px;
    font-weight: 600;
    cursor: pointer;
    margin-top: 15px;
    transition: 0.2s;
}
.explore-button:hover {
    background-color: #dc2626;
}
</style>
""", unsafe_allow_html=True)







if menu == "Home":
    st.title("Welcome to My Portfolio")
 
    st.write("""
    Elaf Bahaa is a technology-driven professional specializing in Oracle ERP support, system development,
    analytical dashboards, and AI/ML predictive solutions. My work focuses on improving business efficiency,
    automating workflows, and delivering data-driven insights for strategic decision-making.
    """)


    st.markdown("""
        
    <div class="explore-button">
        <span>Explore My Profile</span>
    </div>


    <a href="https://drive.google.com/file/d/1Ztwmt4ZdmIlqoIABArqRi4ZXrCj1Uw8B/view?usp=sharing" 
    target="_blank"
    style="color:white; border-radius:6px; text-decoration:none;">
        <div class="explore-button">
            <span>Download Resume</span>
        </div>
    </a>


    """, unsafe_allow_html=True)
   

elif menu == "About Me":
    
    
    st.header("About Me")

    with st.expander("🔶 Concise & Executive Summary"):
        st.write("""
        **Software Engineer and Oracle ERP Techno‑Functional Specialist** with expertise in 
        system development, business analysis, and AI/ML solutions.  
        I build scalable systems, optimize ERP workflows, and deliver data‑driven insights 
        that support strategic decisions and operational excellence.
        """)

    with st.expander("🔶 Personal & Story‑Driven"):
        st.write("""
        I’ve always been driven by one question: **How can technology make work simpler and smarter?**  
        This curiosity led me into software engineering, Oracle ERP, and later into data analytics 
        and AI/ML. Today, I help organizations streamline processes, automate workflows, and make 
        better decisions through intelligent systems and meaningful data insights.
        """)

    with st.expander("🔶 Highly Technical Profile"):
        st.write("""
        **Software Engineer specializing in Oracle ERP techno‑functional development**, backend systems, 
        automation, data modeling, and machine learning.  
        Skilled in Python, SQL/PLSQL, ERP workflows, dashboard analytics, and predictive modeling.  
        Focused on building reliable, scalable, and insight‑driven solutions.
        """)

    
elif menu == "Experience":
    st.header("Job Experience")

    with st.expander("🔶 Software Engineer – PETCO, Sudan (2017–Present)"):
        st.write("""
        - Oracle ERP modules support and administration  
        - Requirements analysis, system development, and enhancements  
        - Developed PETCO public website and corporate intranet portal  
        - Delivered post‑implementation support and upgrades  
        """)

        st.markdown("""
        ### 🔧 Oracle ERP Support
        Provided comprehensive administration and functional support across multiple Oracle ERP modules, ensuring stable and efficient system operations.

        ### 📊 Requirements Analysis
        Conducted detailed requirements gathering, gap analysis, and solution design to guide system enhancements and development activities.

        ### 🛠️ System Development
        Delivered customizations, workflow improvements, and functional upgrades aligned with business needs and operational goals.

        ### 🌐 PETCO Public Website
        Designed and developed PETCO’s public website with a secure, scalable architecture and user‑centric interface.

        ### 🏢 Corporate Intranet Portal
        Built PETCO’s corporate intranet portal to streamline internal communication, collaboration, and document management.

        ### 🔄 Post‑Implementation Support
        Provided ongoing maintenance, issue resolution, and system upgrades to ensure long‑term reliability and continuous improvement.
        """)



    with st.expander("🔶 ICT Teacher – Parents British International School, Cairo (2023–2024)"):
        st.write("""
        - Delivered ICT curriculum for Oxford Primary & Lower Secondary  
        - Developed lesson plans on digital literacy, safe internet use, and coding  
        """)

    with st.expander("🔶 System Analyst – PETCO, Sudan (2015–2017)"):
        st.write("""
        - ERP support, troubleshooting, and requirements gathering  
        - Delivered training and documentation  
        """)

    with st.expander("🔶 Oracle ERP Techno‑Functional Consultant – GNPOC (2014–2015)"):
        st.write("""
        - Supported HR, eAM, Supply Chain, and Finance modules  
        - Conducted training and stakeholder engagement  
        """)

    with st.expander("🔶 Oracle ERP Consultant – Chain‑Sys India (2012–2014)"):
        st.write("""
        - Functional & technical support across ERP modules  
        - Managed eBS administration, patching, cloning, and tuning  
        """)

    with st.expander("🔶 Teaching Assistant – University of Khartoum (2010–2013)"):
        st.write("""
        - Delivered tutorials, labs, assessments, and academic support  
        """)

    with st.expander("🔶 Teacher – Sudan International University (2011–2013)"):
        st.write("""
        - Taught Systems Analysis, Advanced Databases, Software Engineering  
        """)

    with st.expander("🔶 PHP Full Stack Developer – National Information Center (2010–2011)"):
        st.write("""
        - Portal administration and government web development  
        """)


elif menu == "Education":
    st.header("Education")
    st.write("""
    **🔶 MSc in Computer Science (Software Engineering)**  
        University of Khartoum, 2013–2014  

    **🔶 BSc in Computer Science (Honors)**  
        University of Khartoum, 2005–2010  
    """)

elif menu == "Certifications":
    st.header("Certifications")
    
    with st.expander("🔶 Certified Data Scientist Professional (CDSP), 2026"):
            st.write("""
            **[Certified Data Scientist Professional (CDSP)](ca://s?q=Show_Software_Engineering_Certification)**  
            Skills: Python, .,kdlkg;lfs and ljgoijrg.
            """)

    with st.expander("🔶 OCI Foundations Associate Certified, 2025"):
            st.write("""
            **[OCI Foundations Associate Certified](ca://s?q=Show_Data_Analytics_Certification)**   
            Skills: 
            """)

    with st.expander("🔶 PHP Full Stack Web Development, 2024"):
            st.write("""
            **[PHP Full Stack Web Development](ca://s?q=Show_Cloud_Computing_Certification)**   
            Skills: 
            """)
 
    with st.expander("🔶 PMI Professional in Business Analysis, 2024"):
            st.write("""
            **[ (PMI‑PBA)](ca://s?q=Show_Web_Development_Certification)**  
            Skills: 
            """)

    with st.expander("🔶 PMI Professional in Business Analysis, 2024"):
            st.write("""
            **[ (PMI‑PBA)](ca://s?q=Show_Web_Development_Certification)**  
            Skills: 
            """)


    with st.expander("🔶 Project Management Professional (PMP), 2024"):
            st.write("""
            **[Project Management Professional (PMP)](ca://s?q=Show_Web_Development_Certification)**  
            Skills: 
            """)  

    with st.expander("🔶 Certified Data Analyst Professional (CDAP), 2023"):
            st.write("""
            **[Certified Data Analyst Professional (CDAP)](ca://s?q=Show_Web_Development_Certification)**  
            Skills: 
            """)   
    
    with st.expander("🔶 Oracle R12.x Extend Oracle Applications, 2017"):
            st.write("""
            **[Oracle R12.x Extend Oracle Applications](ca://s?q=Show_Web_Development_Certification)**  
            Skills: 
            """)

    with st.expander("🔶 Oracle ERP – Technical Training, 2016"):
            st.write("""
            **[Oracle ERP – Technical Training](ca://s?q=Show_Web_Development_Certification)** 
            Skills: 
            """)

    with st.expander("🔶 Oracle ERP Administration Training, 2016"):
            st.write("""
            **[Oracle ERP Administration Training](ca://s?q=Show_Web_Development_Certification)**  
            Skills: 
            """)

  
elif menu == "Services":

    st.header("Professional Services")

    with st.expander("🔶 Oracle ERP Techno‑Functional Services"):
        st.write("""
        - Module Troubleshooting & Issue Resolution  
        - User Support, Training & Documentation  
        - Workflow Configuration & Customization  
        - Forms & Reports Enhancements  
        - Functional Testing & UAT Coordination  
        - ERP Modules Setup & Configuration  
        """)

    with st.expander("🔶 System Development Services"):
        st.write("""
        - Requirements Gathering & Business Analysis  
        - System Design, Development & Coding  
        - Application Testing & Validation  
        - Deployment & Release Management  
        - System Maintenance & Technical Support  
        - Technical Documentation & User Guides  
        """)

    with st.expander("🔶 Dashboard & Analytics Services"):
        st.write("""
        - KPI Dashboard Development  
        - Data Visualization & Storytelling  
        - Business Performance Analysis  
        - Reporting & Insights Delivery  
        - Data Quality Validation & Audit  
        """)

    with st.expander("🔶 AI & Machine Learning Services"):
        st.write("""
        - Predictive Modeling & Forecasting  
        - Classification & Regression Solutions  
        - Data Preprocessing & Feature Engineering  
        - Model Deployment & Integration  
        - Model Evaluation & Optimization  
        - Automated Data Pipelines  
        """)


elif menu == "Achievements":


    st.header("Achievements")

    # ======== Achievements Styling ========
    st.markdown("""
    <style>
    .ach-card {
        background-color: #ffffff;
        padding: 20px;
        border-radius: 12px;
        margin-bottom: 22px;
        border: 2px solid #000000;
        position: relative;
        display: flex;
        gap: 20px;
        align-items: flex-start;
        transition: 0.25s ease;
    }
    .ach-card:hover {
        transform: scale(1.02);
        box-shadow: 0px 4px 14px rgba(0,0,0,0.18);
    }
    .ach-title {
        font-size: 22px;
        font-weight: 700;
        color: #000000;
        margin-bottom: 6px;
    }
    .ach-body {
        font-size: 16px;
        color: #000000;
        line-height: 1.5;
    }

    /* FIX BUTTON TEXT COLOR */
    .ach-button {
        background-color: #ef4444;
        color: white !important;        /* Force white text */
        padding: 8px 14px;
        border-radius: 8px;
        display: inline-block;
        margin-top: 10px;
        font-weight: 600;
        text-decoration: none !important; /* Remove underline */
    }

    /* Keep same color on hover */
    .ach-button:hover {
        background-color: #ef4444;
        color: white !important;
        text-decoration: none !important;
    }

    /* Override Streamlit default link styling */
    .ach-button:link,
    .ach-button:visited,
    .ach-button:active {
        color: white !important;
        text-decoration: none !important;
    }
</style>

    """, unsafe_allow_html=True)

    # ======== Achievements Cards ========

    st.markdown("""
    <div class="ach-card">
        <div>
            <div class="ach-title">Data Scientist – Freelancer</div>
            <div class="ach-body">
                Delivered predictive analytics and machine learning solutions.<br>
                Built interactive dashboards using Streamlit.
            </div>
            <a class="ach-button" href="https://epsilonfinalproject-e72xc8amaf3rkbxtibwsvb.streamlit.app/" target="_blank">
                View Dashboard
            </a>
        </div>
    </div>

    <div class="ach-card">
        <div>
            <div class="ach-title">PETCO – Petrolines for Crude Oil Ltd.</div>
            <div class="ach-body">
                Designed and developed the Corporate Intranet Portal.<br>
                Created and launched the PETCO public website (English & Arabic).
            </div>
            <a class="ach-button" href="https://petrolinesd.com/" target="_blank">
                Visit PETCO Website
            </a>
        </div>
    </div>

    <div class="ach-card">
        <div>
            <div class="ach-title">Franco Pinto (Sudan)</div>
            <div class="ach-body">
                Analyzed, designed, and implemented a full Maintenance Management System.
            </div>
        </div>
    </div>

    <div class="ach-card">
        <div>
            <div class="ach-title">National Information Center</div>
            <div class="ach-body">
                Designed a Tourism Website using Joomla CMS.<br>
                Developed a bilingual Library System (English & Arabic).
            </div>
        </div>
    </div>

    <div class="ach-card">
        <div>
            <div class="ach-title">Greater Nile Petroleum Operating Company (GNPOC)</div>
            <div class="ach-body">
                Customized ERP modules for South & North Oil Blocks.<br>
                Developed workflow programs for regional segregation.<br>
                Implemented custom rules for PR/PO forms.<br>
                Defined new Employee Type ‘RSS’ for HR‑Payroll.
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)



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

elif menu == "Contact":
    

    st.header("Contact")
    st.subheader("Feel free to reach out through any of the channels below:")
    st.markdown("""
<div style="display:flex; align-items:center; margin-bottom:8px;">
    <img src="https://cdn-icons-png.flaticon.com/512/732/732200.png" width="22" style="margin-right:10px;">
    <span>Email: elafbhaa0@gmail.com</span>
</div>

<div style="display:flex; align-items:center; margin-bottom:8px;">
    <img src="https://cdn-icons-png.flaticon.com/512/5968/5968866.png" width="22" style="margin-right:10px;">
    <span>GitHub: https://github.com/elafbhaa</span>
</div>

<div style="display:flex; align-items:center; margin-bottom:8px;">
    <img src="https://cdn-icons-png.flaticon.com/512/174/174857.png" width="22" style="margin-right:10px;">
    <span>LinkedIn: https://www.linkedin.com/in/elaf-bahaa-aldein-50b7552aa/</span>
</div>

<div style="display:flex; align-items:center; margin-bottom:8px;">
    <img src="https://cdn-icons-png.flaticon.com/512/684/684908.png" width="22" style="margin-right:10px;">
    <span>Location: Seri Iskandar, Perak, Malaysia</span>
</div>

<div style="display:flex; align-items:center; margin-bottom:8px;">
    <img src="https://cdn-icons-png.flaticon.com/512/733/733585.png" width="22" style="margin-right:10px;">
    <span>WhatsApp: +20-1124701815</span>
</div>
""", unsafe_allow_html=True)



st.markdown("""     ---
<div style='text-align: center; font-size: 18px; color: #999;'>

© 2026 Elaf Bahaa Aldein • All Rights Reserved • 


""", unsafe_allow_html=True)
