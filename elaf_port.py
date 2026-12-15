from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

from emotion_model import LABELS, EmotionModel

ASSETS = Path(__file__).parent / "assets"
LINKEDIN = "https://www.linkedin.com/in/elaf-bahaa-aldein-50b7552aa/"
GITHUB = "https://github.com/elafbhaa"
WHATSAPP = "https://wa.me/601121664432"
EMAIL = "elafbhaa0@gmail.com"

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Elaf Bahaa Aldein | Interactive ERP & AI Portfolio",
    page_icon=str(ASSETS / "logo.png"),
    layout="wide",
    initial_sidebar_state="auto",
)

st.logo(str(ASSETS / "logo.png"), size="large")

# --- CUSTOM STYLING ---
st.markdown(
    """
    <style>
        .stApp {
            background-color: #0F172A;
            color: #E2E8F0;
        }
        [data-testid="stSidebar"] {
            background-color: #111C33;
            border-right: 1px solid #1E293B;
        }
        [data-testid="stSidebarHeader"] {
            height: auto;
            padding-top: 1.5rem;
        }
        [data-testid="stSidebarLogo"] {
            height: 5rem;
            max-width: none;
        }
        h1, h2, h3 {
            color: #F8FAFC !important;
        }
        .project-card {
            background-color: #1E293B;
            padding: 1.4rem;
            border-radius: 10px;
            border: 1px solid #334155;
            margin-bottom: 1rem;
            transition: transform 0.2s ease, border-color 0.2s ease;
        }
        .project-card:hover {
            border-color: #38BDF8;
        }
        .badge {
            display: inline-block;
            background-color: rgba(56, 189, 248, 0.15);
            color: #38BDF8;
            padding: 0.25rem 0.65rem;
            border-radius: 9999px;
            font-size: 0.8rem;
            font-weight: 500;
            margin-right: 0.4rem;
            margin-top: 0.4rem;
        }
        a {
            color: #38BDF8 !important;
            text-decoration: none;
        }
        a:hover {
            text-decoration: underline;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- HELPER: THE TRAINED LSTM (same weights as the SHEIN app, run with NumPy) ---
@st.cache_resource(show_spinner=False)
def load_model():
    return EmotionModel(ASSETS)


def badges(tags):
    return "".join(f'<span class="badge">{tag}</span>' for tag in tags)


# --- PROJECT 1: EMOTION RECOGNITION (interactive) ---
EMOTION_COLORS = {"Happy": "#34D399", "Neutral": "#94A3B8", "Sad": "#F87171"}
SAMPLE_REVIEWS = {
    "Worried, then won over": "I was worried about the quality but everything fits perfectly and I love it",
    "Never arrived": "My order never arrived and customer service will not refund me",
    "Good start, bad end": "Great app until my order never arrived and they refused to refund me",
    "Simply happy": "I love this app, so many cute clothes and great prices",
}


def use_sample():
    if st.session_state.emotion_sample:
        st.session_state.emotion_text = SAMPLE_REVIEWS[st.session_state.emotion_sample]


def clear_sample():
    st.session_state.emotion_sample = None


@st.fragment
def emotion_project():
    st.subheader("Emotion Recognition from Text", anchor=False)
    st.write(
        "An LSTM that sorts 40,000+ SHEIN customer reviews into sad, neutral and happy. Data augmentation and "
        "focal loss handle the class imbalance and raised Macro-F1 from 58.34% to 67.45%."
    )
    st.markdown(badges(["Python", "TensorFlow / Keras", "LSTM", "NLP", "Streamlit"]), unsafe_allow_html=True)

    first = next(iter(SAMPLE_REVIEWS))
    st.session_state.setdefault("emotion_sample", first)
    st.session_state.setdefault("emotion_text", SAMPLE_REVIEWS[first])
    st.pills("Try an example", list(SAMPLE_REVIEWS), key="emotion_sample", on_change=use_sample)
    review = st.text_input(
        "Or write your own review in English and press Enter",
        key="emotion_text", max_chars=300, on_change=clear_sample,
    )

    words, probs = load_model().read(review)
    if not words:
        st.info("Type a few English words, or pick an example.")
    else:
        cols = st.columns(3)
        best = int(probs[-1].argmax())
        for i, (col, face, name) in enumerate(zip(cols, "😞😐😊", ("Sad", "Neutral", "Happy"))):
            col.metric(f"{face} {name}" + (" (prediction)" if i == best else ""), f"{probs[-1][i]:.0%}")

        rows = [
            {"step": f"{i:03d}|{w}", "word": w, "emotion": name, "share": float(p[k]), "order": k}
            for i, (w, p) in enumerate(zip(words, probs))
            for k, name in enumerate(("Sad", "Neutral", "Happy"))
        ]
        st.markdown("**How the model changes its mind, word by word**")
        chart = (
            alt.Chart(pd.DataFrame(rows))
            .mark_area(interpolate="monotone")
            .encode(
                x=alt.X("step:O", title=None, axis=alt.Axis(
                    labelExpr="split(datum.label, '|')[1]", labelAngle=-40, labelFontSize=13, labelOverlap=True)),
                y=alt.Y("share:Q", title=None, stack="zero", scale=alt.Scale(domain=[0, 1]),
                        axis=alt.Axis(format="%", tickCount=3)),
                color=alt.Color("emotion:N", title=None, sort=["Sad", "Neutral", "Happy"],
                                scale=alt.Scale(domain=list(EMOTION_COLORS), range=list(EMOTION_COLORS.values())),
                                legend=alt.Legend(orient="top", labelFontSize=13)),
                order="order:Q",
                tooltip=[alt.Tooltip("word:N", title="After the word"), alt.Tooltip("emotion:N", title="Emotion"),
                         alt.Tooltip("share:Q", title="Probability", format=".0%")],
            )
            .properties(height=260)
        )
        st.altair_chart(chart)

    a, b = st.columns(2)
    a.link_button("🔗 Open the full app", "https://elaf-shein-emotion-recognition-from-text.streamlit.app/", width="stretch")
    b.link_button("💻 View the code", "https://github.com/elafbhaa/Emotion_Recognition_From_Text_Using_LSTM", width="stretch")


# --- PROJECT 2: VIDEO GAME DASHBOARD (interactive) ---
REGIONS = {
    "Global": "global_sales", "North America": "na_sales", "Europe": "eu_sales",
    "Japan": "jp_sales", "Other": "other_sales",
}


@st.cache_data(show_spinner=False)
def load_games():
    return pd.read_csv(ASSETS / "video_games.csv.gz")


@st.fragment
def games_project():
    st.subheader("Video Game Sales Dashboard", anchor=False)
    st.write(
        "Sales for 16,719 game releases. Change the filters and every number and chart below updates. "
        "The full app adds more views and a random forest model that estimates global sales."
    )
    st.markdown(badges(["Python", "Scikit-learn", "Pandas", "NumPy", "Streamlit"]), unsafe_allow_html=True)

    games = load_games()
    region = st.segmented_control("Region", list(REGIONS), default="Global") or "Global"
    sales = REGIONS[region]
    f1, f2, f3 = st.columns([2, 2, 3])
    genres = f1.multiselect("Genre", sorted(games["genre"].dropna().unique()), placeholder="All genres")
    platforms = f2.multiselect("Platform", sorted(games["platform"].unique()), placeholder="All platforms")
    low, high = int(games["year_of_release"].min()), int(games["year_of_release"].max())
    years = f3.slider("Release year", low, high, (low, high))

    data = games
    if genres:
        data = data[data["genre"].isin(genres)]
    if platforms:
        data = data[data["platform"].isin(platforms)]
    if years != (low, high):  # releases with no known year stay in unless you filter by year
        data = data[data["year_of_release"].between(*years)]

    if data.empty or data[sales].sum() == 0:
        st.info("No sales match these filters. Remove one to see results.")
    else:
        by_genre = data.groupby("genre", as_index=False)[sales].sum().rename(columns={sales: "sales"})
        by_year = data.dropna(subset=["year_of_release"]).groupby("year_of_release", as_index=False)[sales].sum()
        by_year = by_year.rename(columns={sales: "sales", "year_of_release": "year"})
        m1, m2, m3 = st.columns(3)
        m1.metric("Releases", f"{len(data):,}")
        m2.metric("Units sold", f"{data[sales].sum():,.0f} M")
        m3.metric("Top genre", by_genre.loc[by_genre["sales"].idxmax(), "genre"])

        tip = alt.Tooltip("sales:Q", title="Million units", format=",.1f")
        left, right = st.columns(2)
        left.markdown("**Million units sold by genre**")
        left.altair_chart(
            alt.Chart(by_genre).mark_bar(color="#38BDF8", cornerRadiusEnd=4).encode(
                x=alt.X("sales:Q", title=None),
                y=alt.Y("genre:N", title=None, sort="-x", axis=alt.Axis(labelFontSize=12)),
                tooltip=[alt.Tooltip("genre:N", title="Genre"), tip],
            ).properties(height=330)
        )
        right.markdown("**Million units sold by release year**")
        right.altair_chart(
            alt.Chart(by_year).mark_line(color="#38BDF8", strokeWidth=2, point=alt.OverlayMarkDef(color="#38BDF8", size=30)).encode(
                x=alt.X("year:Q", title=None, axis=alt.Axis(format="d"), scale=alt.Scale(zero=False)),
                y=alt.Y("sales:Q", title=None),
                tooltip=[alt.Tooltip("year:Q", title="Year", format="d"), tip],
            ).properties(height=330)
        )
        with st.expander("Top 10 games for these filters"):
            top = data.nlargest(10, sales)[["name", "platform", "year_of_release", "genre", sales]]
            top["year_of_release"] = top["year_of_release"].astype("Int64")
            top.columns = ["Game", "Platform", "Year", "Genre", "Million units"]
            st.dataframe(top, hide_index=True, width="stretch", column_config={"Year": st.column_config.NumberColumn(format="%d")})

    a, b = st.columns(2)
    a.link_button("🔗 Open the full dashboard", "https://epsilonfinalproject-e72xc8amaf3rkbxtibwsvb.streamlit.app/", width="stretch")
    b.link_button("💻 View the code", "https://github.com/elafbhaa/Epsilon_Final_Project", width="stretch")


# --- PROJECT 3: PETCO WEBSITE (browsable gallery) ---
PETCO_SITE = "https://petrolinesd.com/"
PETCO_PAGES = {
    "English home": ("home_en.jpg", "", "The English home page introduces the company and its pipeline work."),
    "Arabic home (العربية)": ("home_ar.jpg", "index_a.html", "The same site in Arabic. Every page has an Ar/En switch."),
    "Health and safety": ("qhse.jpg", "QHSE.html", "The QHSE page, with the policy document and related links."),
}


@st.fragment
def petco_project():
    st.subheader("PETCO Corporate Website & Intranet Portal", anchor=False)
    st.write(
        "I developed and launched the official bilingual (English and Arabic) website for Petrolines for Crude Oil, "
        "and designed the internal Corporate Intranet Portal. Pick a page to look around."
    )
    st.markdown(badges(["PHP", "MySQL", "JavaScript", "HTML / Bootstrap"]), unsafe_allow_html=True)

    page = st.segmented_control("Page", list(PETCO_PAGES), default=next(iter(PETCO_PAGES))) or next(iter(PETCO_PAGES))
    image, path, caption = PETCO_PAGES[page]
    st.image(str(ASSETS / "petco" / image), caption=caption, width="stretch")

    a, b = st.columns(2)
    a.link_button("🔗 Open this page live", PETCO_SITE + path, width="stretch")
    b.link_button("🌐 Visit petrolinesd.com", PETCO_SITE, width="stretch")


# --- SIDEBAR (STICKY HERO & NAVIGATION) ---
with st.sidebar:
    st.title("Elaf Bahaa Aldein")
    st.markdown("**Oracle ERP Techno-Functional Consultant | Data Scientist & AI Engineer | Certified Trainer (TOT)**")
    st.caption("📍 Perak, Malaysia")

   

    # Download CV Button
    st.download_button(
        label="📄 Download CV (PDF)",
        data=(ASSETS / "Elaf_Bahaa_CV.pdf").read_bytes(),
        file_name="Elaf_Bahaa_Aldein_CV.pdf",
        mime="application/pdf",
        width="stretch",
    )

    st.divider()

    # Interactive Navigation
    nav_section = st.radio(
        "Explore Portfolio",
        [
            "Overview & Demo",
            "Featured Projects",
            "Career Timeline",
            "Interactive Skill Matrix",
            "Contact Me",
        ],
    )

    st.divider()
    st.markdown(
        f"""
        - 💻 [GitHub]({GITHUB})
        - 🔗 [LinkedIn]({LINKEDIN})
        - 💬 [WhatsApp]({WHATSAPP})
        - ✉️ [{EMAIL}](https://mail.google.com/mail/?view=cm&fs=1&to={EMAIL})
        """
    )

# ==========================================
# VIEW 1: OVERVIEW & LIVE INTERACTIVE AI DEMO
# ==========================================
if nav_section == "Overview & Demo":
    st.markdown("#### Elaf Bahaa Aldein")  # the sidebar with the name is closed on phones
    st.header("Enterprise ERP Precision + Modern AI Engineering")

    # Key Impact Metrics Row
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Enterprise Experience", "14+ Years")
    m1.caption("Oil & Gas (PETCO, GNPOC)")
    m2.metric("Oracle EBS Modules", "4 Core Suites")
    m2.caption("HR, Finance, SCM, eAM")
    m3.metric("NLP Model Built From Scratch", "+9.11 points")
    m3.caption("58.34% → 67.45% Macro-F1")
    m4.metric("Credentials", "MSc + CDSP")
    m4.caption("OCI, PMP & PMI-PBA training")

    st.divider()

    # Interactive sandbox: the real trained model
    st.subheader("Try My AI Live: Customer Emotion Preview")
    st.caption(
        "This is my real LSTM model from the Emotion Recognition from Text project, trained on 40,000+ SHEIN reviews."
        " Type a review in English and press enter to see what the AI feels"
    )

    sample_review = st.text_input(
        "Enter a customer review to analyze:",
        value="The fabric quality is amazing and delivery was super fast!",
    )

    words, probs = load_model().read(sample_review)
    if words:
        final = probs[-1]
        emotion = LABELS[int(final.argmax())]
        col_res1, col_res2 = st.columns([1, 2])
        with col_res1:
            if emotion == "happy":
                st.success("😊 **Predicted Emotion: HAPPY**")
            elif emotion == "sad":
                st.error("😞 **Predicted Emotion: SAD**")
            else:
                st.info("😐 **Predicted Emotion: NEUTRAL**")
        with col_res2:
            for name, share in zip(LABELS, final):
                st.progress(float(share), text=f"{name.capitalize()}: {share:.0%}")
    else:
        st.caption("Type a few English words to see a prediction.")

    st.divider()

    # Dual-Track Summary
    col1, col2, col3 = st.columns(3)
    with col1:
        st.info(
            "**Track 1: Oracle ERP & Systems Analysis**\n\n"
            "14+ years leading Oracle E-Business Suite support, upgrades, custom Forms/Reports, "
            "Workflows, and SplashBI reporting for major oil & gas operators."
        )
    with col2:
        st.success(
            "**Track 2: Data Science & Deep Learning**\n\n"
            "Certified Data Scientist (CDSP) building end-to-end ML pipelines, CNNs, and LSTM/NLP "
            "models deployed as interactive Streamlit web applications."
        )
    with col3:
        st.warning(
            "**Track 3: Versatile Certified Trainer (TOT)**\n\n"
            "Capable of delivering training across different domains, not just ERP. Trained Oracle ERP users "
            "at PETCO and GNPOC, and taught computer science at two universities in Sudan."
        )

# ==========================================
# VIEW 2: FEATURED PROJECTS (INTERACTIVE)
# ==========================================
elif nav_section == "Featured Projects":
    st.header("Featured Projects")
    st.write("Three projects you can try right here. Pick a tab.")

    tab_emotion, tab_games, tab_petco = st.tabs(
        ["🎭 Emotion Recognition", "🎮 Video Game Dashboard", "🌐 PETCO Website"]
    )
    with tab_emotion:
        emotion_project()
    with tab_games:
        games_project()
    with tab_petco:
        petco_project()

    st.divider()
    st.subheader("More Oracle ERP projects")
    erp_projects = [
        {
            "title": "ERP System Upgrade Project (PETCO)",
            "desc": (
                "Led the ERP system upgrade with full Oracle support across modules: coordinated outsourced "
                "contractors, defined user requirements, facilitated UAT and delivered "
                "post-implementation training."
            ),
            "tags": ["Oracle EBS", "Requirements", "UAT", "Training"],
        },
      
    ]
    for p in erp_projects:
        st.markdown(
            f'<div class="project-card"><h3 style="margin:0;padding:0 0 0.5rem;font-size:1.3rem">{p["title"]}</h3>'
            f'<p style="margin:0 0 0.4rem">{p["desc"]}</p>{badges(p["tags"])}</div>',
            unsafe_allow_html=True,
        )

# ==========================================
# VIEW 3: CAREER TIMELINE
# ==========================================
elif nav_section == "Career Timeline":
    st.header("Career Timeline")

    track = st.segmented_control(
        "Show:", ["All", "Oracle ERP", "Teaching & Web"], default="All"
    )

    roles = [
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

    shown = [x for x in roles if track in (None, "All", x[3])]
    for i, (dates, title, org, _, points) in enumerate(shown):
        with st.expander(f"**{title}** ({dates})", expanded=i == 0):
            st.caption(org)
            st.markdown("\n".join(f"- {point}" for point in points))

    st.subheader("🎓 Education")
    st.markdown(
        "- **MSc Computer Science (Software Engineering)**, University of Khartoum, 2013 – 2014\n"
        "- **BSc (Honours) Computer Science**, University of Khartoum, 2005 – 2010"
    )

    st.subheader("📜 Certifications & Training")
    st.dataframe(
        pd.DataFrame(
            [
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
            ],
            columns=["Date", "Program", "Provider"],
        ),
        hide_index=True,
        width="stretch",
    )

# ==========================================
# VIEW 4: INTERACTIVE SKILL MATRIX
# ==========================================
elif nav_section == "Interactive Skill Matrix":
    st.header("Interactive Skill Matrix")

    skills = {
        "🏢 Oracle ERP": (
            ["EBS R12 (HR, Finance, Supply Chain, eAM)", "Oracle Forms & Reports", "XML Publisher", "Workflow", "Alerts",
             "Concurrent Programs", "OA Framework", "Patching & Cloning", "Performance Tuning"],
            "PETCO and GNPOC, since December 2010",
        ),
        "🤖 AI & Deep Learning": (
            ["TensorFlow / Keras", "CNN", "LSTM / GRU / Bi-LSTM", "NLP", "Embeddings", "Data Augmentation", "Focal Loss", "Macro-F1 Evaluation"],
            "Emotion Recognition from Text",
        ),
        "📊 Data Science": (
            ["Python", "Pandas", "NumPy", "Scikit-learn", "EDA", "Feature Engineering", "Data Visualization", "Streamlit"],
            "ML Insights Dashboard and Emotion Recognition apps",
        ),
        "🗄️ Databases & BI": (
            ["SQL", "Oracle Database 19c", "MySQL", "SQL Server", "TOAD", "SQL*Loader", "Data Migration", "SplashBI"],
            "PETCO reporting and web portals",
        ),
        "☁️ Cloud & Web": (
            ["Oracle Cloud Infrastructure (OCI)", "PHP", "JavaScript", "HTML", "Bootstrap"],
            "PETCO website and intranet, National Information Center portals",
        ),
        "📋 Business Analysis & PM": (
            ["Requirements Gathering", "UAT", "User Training", "Contractor Coordination", "UML", "Documentation"],
            "PETCO ERP System Upgrade Project",
        ),
        "🎓 Training & Teaching": (
            ["Certified Trainer (TOT)", "ERP User Training", "Post-Implementation Training", "Tutorials & Labs",
             "Student Assessment", "Systems Analysis & Design", "Advanced Databases", "Software Engineering"],
            "PETCO, GNPOC, Sudan International University and University of Khartoum",
        ),
    }

    search = st.text_input("Search for a skill", placeholder="For example: Python, Workflow, SQL")
    picked = st.pills("Filter by area:", list(skills), selection_mode="multi")

    found = False
    for area, (tools, used) in skills.items():
        if picked and area not in picked:
            continue
        matches = [t for t in tools if search.strip().lower() in t.lower()]
        if not matches:
            continue
        found = True
        st.markdown(
            f'<div class="project-card"><h3 style="margin:0;padding:0 0 0.3rem;font-size:1.2rem">{area}</h3>'
            f'<p style="margin:0 0 0.3rem;color:#94A3B8">Used in: {used}</p>{badges(matches)}</div>',
            unsafe_allow_html=True,
        )
    if not found:
        st.info("No skill matches that search. Clear the search box or the filters to see everything.")

    st.caption("🌍 Languages: Arabic (native), English (very good: reading, writing and speaking)")

# ==========================================
# VIEW 5: CONTACT
# ==========================================
else:
    st.header("Contact Me")
    st.write("For Oracle ERP, data science, AI or training, choose the way that suits you.")

    c1, c2 = st.columns(2)
    c1.link_button("✉️ Email me", f"https://mail.google.com/mail/?view=cm&fs=1&to={EMAIL}", width="stretch")
    c2.link_button("💬 WhatsApp", WHATSAPP, width="stretch")
    c1.link_button("🔗 LinkedIn", LINKEDIN, width="stretch")
    c2.link_button("💻 GitHub", GITHUB, width="stretch")

    st.caption(f"{EMAIL}  |  +60 11 2166 4432  |  Perak, Malaysia")
