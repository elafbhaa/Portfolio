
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

    <a href="https://wa.me/+601121664432" target="_blank">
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


    <a href="https://drive.google.com/file/d/1RzllvNNukzN5gV6NQy-mbEvsJtkm_sX0/view?usp=drive_link" 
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
        - Provide comprehensive administration and functional support across multiple Oracle ERP modules, ensuring stable and efficient system operations.
        - Conduct detailed requirements gathering, gap analysis, and solution design to guide system enhancements and development activities.
        - Deliver customizations, workflow improvements, and functional upgrades aligned with business needs and operational goals.
        - Design and develop PETCO’s public website with a secure, scalable architecture and user‑centric interface.
        - Build PETCO’s corporate intranet portal to streamline internal communication, collaboration, and document management.
        - Provide ongoing maintenance, issue resolution, and system upgrades to ensure long‑term reliability and continuous improvement.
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
        Faculty of Mathematical Sciences and Informatics, University of Khartoum, 2013–2014  

    **🔶 BSc in Computer Science (Honors)**  
        Faculty of Mathematical Sciences and Informatics, University of Khartoum, 2005–2010  
    """)

elif menu == "Certifications":
    st.header("Certifications")
    
    with st.expander("🔶 Certified Data Scientist Professional (CDSP), 2026"):
            st.write("""
            **[CDSP Certificate](https://drive.google.com/file/d/1SP6MntKtUt6fIwpeXmoAsRJ1FSU-yOSR/view?usp=drive_link)**  
            Skills: Python, Pandas, NumPy, MySQL, EDA, Visualization, Scikit-learn, Preprocessing, ML, Deployment and Streamlit.
            """)

    with st.expander("🔶 Oracle Cloud Infrastructure Certified Foundations Associate (OCI), 2025"):
            st.write("""
            **[OCI Certificate](https://drive.google.com/file/d/1Qhc_nHKUBLlmZ3lb-2nhcBZod7ZL8hkN/view?usp=drive_link)**   
            Skills: OCI services, cloud architecture, IAM security, networking, and cost management.
            """)

    with st.expander("🔶 PHP Full Stack Web Development, 2024"):
            st.write("""
            **[PHP Web Development Certificate](https://drive.google.com/file/d/1-788-swGWj0iJbppYQh_W48d3a8y1wym/view?usp=drive_link)**   
            Skills: Freelancing, HTML, CSS, JavaScrip, JQuary, PHP & MySQL.
            """)
 
    with st.expander("🔶 PMI Professional in Business Analysis (PBA), 2024"):
            st.write("""
            **[ PBA Certificate](https://drive.google.com/file/d/16jFhjmx-wYkvwQnk7LYrq6WzUVdMEOXU/view?usp=drive_link)**  
            Skills: Needs Assessment, Requirements Elicitation, Requirements Analysis, Stakeholder Engagement, Solution Evaluation, Process Modeling, traceability, and change management.
            """)


    with st.expander("🔶 Project Management Professional (PMP), 2024"):
            st.write("""
            **[PMP Certificate](https://drive.google.com/file/d/1FKx-DoQ6-cFqAAUjc9OEJqIdsuWFycD5/view?usp=drive_link)**  
            Skills: Project Planning, Risk Management, Stakeholder Management, Budget Control, and Team Leadership.
            """)  

    with st.expander("🔶 Certified Data Analyst Professional (CDAP), 2023"):
            st.write("""
            **[CDAP Cerificate](https://drive.google.com/file/d/1-cX5E9H1mL2pA0JmhDR3UCS6TnKA16a1/view?usp=drive_link)**  
            Skills: Strong in Data Cleaning, EDA, Data Visualization, SQL, and Statistical Analysis.
            """)   
    
    with st.expander("🔶 R12.x Extend Oracle Applications: Building OA Framework Applications (OAF), 2017"):
            st.write("""
            **[OAF Certificate](https://drive.google.com/file/d/1MKUWrA97qzbjQiBmdFBGQ0aZjW4oc5hX/view?usp=drive_link)**  
            Skills: Forms Personalization, Oracle Workflow, XML Publisher, Oracle Reports, Alerts.
            """)

    with st.expander("🔶 Oracle ERP – Technical Training, 2016"):
            st.write("""
            Skills: SQL/PLSQL, Forms & Reports, XML Publisher, Workflows.
            """)

    with st.expander("🔶 Oracle ERP Administration Training, 2016"):
            st.write("""
            Skills: Strong in System Administration, User & Responsibility Management, Application Security, Concurrent Program Management, Patching & Cloning, Workflow Administration, and Environment Monitoring.
            """)

  
elif menu == "Services":

    st.header("Professional Services")

    with st.expander("🔶 Oracle ERP Techno‑Functional Services"):
        st.write("""
        - ERP Modules Setup & Configuration  
        - Module Troubleshooting & Issue Resolution  
        - User Support, Training & Documentation  
        - Workflow Configuration & Customization  
        - Forms & Reports Enhancements  
        - Functional Testing & UAT Coordination  
        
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

    with st.expander("🔶 Data Scientist – Freelancer"):
        st.write("""
        - Delivered predictive analytics and machine learning solutions.  
        - Built interactive dashboards using Streamlit.  
        """)
        st.markdown("[View Dashboard](https://epsilonfinalproject-e72xc8amaf3rkbxtibwsvb.streamlit.app/)")

    with st.expander("🔶 PETCO – Corporate Intranet & Public Website"):
        st.write("""
        - Designed and developed the Corporate Intranet Portal.  
        - Created and launched the PETCO public website (English & Arabic).  
        """)
        st.markdown("[Visit PETCO Website](https://petrolinesd.com/)")

    with st.expander("🔶 Franco Pinto – Maintenance Management System"):
        st.write("""
        - Analyzed, designed, and implemented a full Maintenance Management System.  
        """)

    with st.expander("🔶 National Information Center – Tourism & Library Systems"):
        st.write("""
        - Designed a Tourism Website using Joomla CMS.  
        - Developed a bilingual Library System (English & Arabic).  
        """)

    with st.expander("🔶 GNPOC – ERP Customization"):
        st.write("""
        - Customized ERP modules for South & North Oil Blocks.  
        - Developed workflow programs for regional segregation.  
        - Implemented custom rules for PR/PO forms.  
          
        """)





elif menu == "Portfolio Gallery":
    st.header("Portfolio Gallery – My Work")

    st.markdown("""
    <style>
    .img-grid {
        display: grid;
        grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
        gap: 18px;
        margin-top: 25px;
    }
    .img-card {
        background: #ffffff;
        padding: 10px;
        border-radius: 12px;
        box-shadow: 0px 4px 10px rgba(0,0,0,0.12);
        transition: 0.25s;
        text-align: center;
    }
    .img-card:hover {
        transform: scale(1.03);
    }
    .img-card img {
        width: 100%;
        border-radius: 10px;
    }
    .img-caption {
        margin-top: 10px;
        font-size: 16px;
        font-weight: 600;
        color: #333;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="img-grid">

        <div class="img-card">
            <img src="dashboard1.png">
            <div class="img-caption">AI/ML Predictive Dashboard</div>
        </div>

        <div class="img-card">
            <img src="dashboard2.png">
            <div class="img-caption">Business KPI Analytics</div>
        </div>

        <div class="img-card">
            <img src="coding1.png">
            <div class="img-caption">Python Automation Script</div>
        </div>

        <div class="img-card">
            <img src="erp_workflow.png">
            <div class="img-caption">Oracle ERP Workflow Customization</div>
        </div>

        <div class="img-card">
            <img src="website_petco.png">
            <div class="img-caption">PETCO Corporate Website</div>
        </div>

        <div class="img-card">
            <img src="intranet_petco.png">
            <div class="img-caption">PETCO Intranet Portal</div>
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
    <span>WhatsApp: +601121664432</span>
</div>
""", unsafe_allow_html=True)



st.markdown("""     ---
<div style='text-align: center; font-size: 18px; color: #999;'>

© 2026 Elaf Bahaa Aldein • All Rights Reserved • 


""", unsafe_allow_html=True)
