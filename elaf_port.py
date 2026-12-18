"""Elaf Bahaa Aldein: portfolio. Run with:  streamlit run elaf_port.py
To change the text, edit content.py. To change colours or layout, edit styles.css."""
import base64
from datetime import date
from pathlib import Path
from urllib.parse import quote

import altair as alt
import pandas as pd
import numpy as np
import streamlit as st
from PIL import Image, ImageOps

import content as c
from image_model import CLASSES as CLOTHES, ICONS as CLOTHES_ICONS, FashionCNN, load_samples as load_clothes, prepare_photo
from emotion_model import EmotionModel

ROOT = Path(__file__).parent
ASSETS = ROOT / "assets"

st.set_page_config(
    page_title=f"{c.NAME} | Oracle ERP and AI portfolio",
    page_icon=str(ASSETS / "logo.png"),
    layout="wide",
    initial_sidebar_state="collapsed",
)

# Colours for Streamlit's own buttons and inputs. They are set here, so no .streamlit folder is needed.
THEME = {
    "base": "light", "primaryColor": "#2447C9", "backgroundColor": "#FFFFFF",
    "secondaryBackgroundColor": "#F0F4FE", "textColor": "#0B1437", "borderColor": "#CBD5EE",
}
if st.get_option("theme.primaryColor") != THEME["primaryColor"]:
    for name, value in THEME.items():
        st._config.set_option(f"theme.{name}", value)
    st.rerun()


# ============================== helpers ==============================
def b64(path):
    return base64.b64encode(path.read_bytes()).decode()


@st.cache_data(show_spinner=False)
def picture(name, stamp):
    kind = {"svg": "svg+xml", "jpg": "jpeg"}.get(name.rsplit(".", 1)[-1], "png")
    return f"data:image/{kind};base64,{b64(ASSETS / name)}"


def img(name, alt_text="", css=""):
    src = picture(name, (ASSETS / name).stat().st_mtime)
    return f'<img src="{src}" alt="{alt_text}" class="{css}">'


@st.cache_data(show_spinner=False)
def load_css(stamp):
    def face(family, file, extra):
        return (f'@font-face{{font-family:"{family}";src:url(data:font/woff2;base64,{b64(ASSETS / file)}) '
                f'format("woff2");font-display:swap;{extra}}}')

    fonts = face("Instrument Sans", "instrument-sans.woff2", "font-weight:400 700;")
    fonts += face("Instrument Serif", "instrument-serif-latin-400-italic.woff2", "font-style:italic;font-weight:400;")
    return f"<style>{fonts}{(ROOT / 'styles.css').read_text('utf-8')}</style>"


@st.cache_resource(show_spinner=False)
def load_model():
    return EmotionModel(ASSETS)


def chips(items):
    return "<div>" + "".join(f'<span class="chip">{x}</span>' for x in items) + "</div>"


def link(url, text):
    return f'<a href="{url}" target="_blank" rel="noopener">{text}</a>'


# ============================== project windows ==============================
# --- PROJECT 1: EMOTION RECOGNITION (interactive) ---
EMOTION_COLORS = {"Happy": "#4FC9A4", "Neutral": "#BFD2FF", "Sad": "#FF6B4A"}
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


EMOTION_APP = "https://elaf-shein-emotion-recognition-from-text.streamlit.app/"
EMOTION_CODE = "https://github.com/elafbhaa/Emotion_Recognition_From_Text_Using_LSTM"


def emotion_reader():
    """The interactive model: examples, your own review and one clear answer."""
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
        return
    final = [float(x) for x in probs[-1]]
    names = ("Sad", "Neutral", "Happy")
    best = final.index(max(final))
    st.html(
        f'<div class="result answer" role="status"><p class="said">The customer sounds</p>'
        f'<p class="verdict big" style="color:{"#C2410C" if best == 0 else "#0B1437"}">{"😞😐😊"[best]} {names[best]}</p>'
        f'<p class="sure">{final[best]:.0%} sure</p></div>'
    )



def emotion_links():
    a, b = st.columns(2)
    a.link_button("Open the full app", EMOTION_APP, width="stretch", type="primary")
    b.link_button("View the code", EMOTION_CODE, width="stretch")


# --- PROJECT: AI IMAGE RECOGNITION (live app) ---
IMAGES_APP = "https://elaf-ai-image-recognition.streamlit.app/"
IMAGES_CODE = "https://github.com/elafbhaa/ELaf_AI_Image_Recognition"


def images_links():
    a, b = st.columns(2)
    a.link_button("Open the app", IMAGES_APP, width="stretch", type="primary")
    b.link_button("View the code", IMAGES_CODE, width="stretch")


# --- PROJECT 2: VIDEO GAME DASHBOARD (interactive) ---
REGIONS = {
    "Global": "global_sales", "North America": "na_sales", "Europe": "eu_sales",
    "Japan": "jp_sales", "Other": "other_sales",
}


@st.cache_data(show_spinner=False)
def load_games():
    return pd.read_csv(ASSETS / "video_games.csv.gz")


GAMES_APP = "https://epsilonfinalproject-e72xc8amaf3rkbxtibwsvb.streamlit.app/"
GAMES_CODE = "https://github.com/elafbhaa/Epsilon_Final_Project"


def games_explorer():
    """The interactive dashboard: filters, key numbers, two charts and the top 10 games."""
    games = load_games()
    region = st.segmented_control("Region", list(REGIONS), default="Global", key="gx_region") or "Global"
    sales = REGIONS[region]
    f1, f2, f3 = st.columns([2, 2, 3])
    genres = f1.multiselect("Genre", sorted(games["genre"].dropna().unique()), placeholder="All genres", key="gx_genre")
    platforms = f2.multiselect("Platform", sorted(games["platform"].unique()), placeholder="All platforms", key="gx_platform")
    low, high = int(games["year_of_release"].min()), int(games["year_of_release"].max())
    years = f3.slider("Release year", low, high, (low, high), key="gx_years")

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
            alt.Chart(by_genre).mark_bar(color="#2447C9", cornerRadiusEnd=4).encode(
                x=alt.X("sales:Q", title=None),
                y=alt.Y("genre:N", title=None, sort="-x", axis=alt.Axis(labelFontSize=12)),
                tooltip=[alt.Tooltip("genre:N", title="Genre"), tip],
            ).properties(height=330)
        )
        right.markdown("**Million units sold by release year**")
        right.altair_chart(
            alt.Chart(by_year).mark_line(color="#2447C9", strokeWidth=2, point=alt.OverlayMarkDef(color="#2447C9", size=30)).encode(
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


def games_links():
    """In the project window: only the two links (the dashboard itself is on the home page)."""
    a, b = st.columns(2)
    a.link_button("Open the full dashboard", GAMES_APP, width="stretch", type="primary")
    b.link_button("View the code", GAMES_CODE, width="stretch")


# --- PROJECT 3: PETCO WEBSITE (browsable gallery) ---
PETCO_SITE = "https://petrolinesd.com/"
PETCO_PAGES = {
    "English home": ("home_en.jpg", "", "The English home page introduces the company and its pipeline work."),
    "Arabic home (العربية)": ("home_ar.jpg", "index_a.html", "The same site in Arabic. Every page has an Ar/En switch."),
    "Health and safety": ("qhse.jpg", "QHSE.html", "The QHSE page, with the policy document and related links."),
}


def petco_demo():
    page = st.segmented_control("Page", list(PETCO_PAGES), default=next(iter(PETCO_PAGES))) or next(iter(PETCO_PAGES))
    image, path, caption = PETCO_PAGES[page]
    st.html(f'{img("petco/" + image, page, "shot")}<p class="shot-text">{caption}</p>')

    a, b = st.columns(2)
    a.link_button("Open this page live", PETCO_SITE + path, width="stretch")
    b.link_button("Visit petrolinesd.com", PETCO_SITE, width="stretch")


def experience_list():
    groups = ["All"] + list(dict.fromkeys(r[3] for r in c.ROLES))
    group = st.pills("Show", groups, default="All", label_visibility="collapsed", key="role_group") or "All"
    for i, (dates, title, org, _, points) in enumerate(r for r in c.ROLES if group in ("All", r[3])):
        with st.expander(f"**{title}** ({dates})", expanded=i == 0):
            st.markdown(f"{org}\n\n" + "\n".join(f"- {p}" for p in points))


DEMOS = {
    "emotion": ("", emotion_links),
    "images": ("", images_links),
    "games": ("", games_links),
    "petco": ("Look around the site", petco_demo),
}


def open_next(pid):
    """Remember which project to show, so its window opens when the page reloads."""
    st.session_state.next_project = pid


def show_project(project):
    @st.dialog(project["kind"], width="large")
    def window():
        pid = project["id"]
        st.html(f'<h2 class="win">{project["title"]}</h2><p class="win-text">{project["text"]}</p>')
        if pid == "experience":
            experience_list()
        else:
            st.html(
                f'<div class="case"><h3>The challenge</h3><p>{project["challenge"]}</p>'
                f'<h3>My contribution</h3><p>{project["contribution"]}</p>{chips(project["tags"])}</div>'
            )
        if pid in DEMOS:
            label, demo = DEMOS[pid]
            if label:
                with st.container(key="demo"):
                    st.html(f'<h3 class="try">{label}</h3>')
                    demo()
            else:
                demo()
        ids = [p["id"] for p in c.PROJECTS]
        following = ids[(ids.index(pid) + 1) % len(ids)]
        if st.button("Next project", type="primary", key=f"next_{pid}"):
            open_next(following)
            st.rerun()

    window()


@st.dialog("Professional profile", width="large")
def credentials():
    st.html(f'<h2 class="win">{c.NAME}</h2><p class="win-text">{c.LOCATION}. {c.LANGUAGES}.</p>')

    def rows(items):
        return "".join(f'<div class="row"><b>{name}</b><span>{place}</span><time>{when}</time></div>' for when, name, place in items)

    st.html(f'<div class="case"><h3>Education</h3>{rows(c.EDUCATION)}<h3>Certificates and training</h3>{rows(c.CERTIFICATES)}</div>')


# ============================== page sections ==============================
def top_bar():
    with st.container(key="bar"):
        st.html(
            f'<nav class="bar"><a class="me" href="#top">{img("logo.png")}{c.NAME}</a>'
            '<a href="#projects">Projects</a><a href="#tracks">Tracks</a><a href="#try">Try it</a><a href="#career">Career</a>'
            '<a href="#skills">Skills</a><a href="#contact">Contact</a></nav>'
        )
        st.download_button(
            "Download CV", (ASSETS / "Elaf_Bahaa_CV.pdf").read_bytes(), file_name="Elaf_Bahaa_Aldein_CV.pdf",
            mime="application/pdf", on_click="ignore",
        )


def hero():
    with st.container(key="hero"):
        st.html(
            f'<div id="top">{img("art/hero.svg", "Illustration of two screens on a desk, Oracle ERP modules and a deep learning model, with an oil field behind", "art")}'
            f'<div class="copy"><p class="where">ERP and AI portfolio, {c.LOCATION}</p>'
            f'<h1 class="head">{c.HEADLINE[0]}<i>{c.HEADLINE[1]}<b>.</b></i></h1><p class="intro">{c.INTRO}</p></div></div>'
        )
        with st.container(key="cta"):
            st.html('<a class="go" href="#projects">Explore projects</a>')
            if st.button("View credentials", key="cred_top"):
                credentials()


def card(project):
    with st.container(key=f"card_{project['id']}"):
        st.html(
            f'<div class="cover">{img("art/" + project["art"])}</div><div class="card-text"><p class="kind">{project["kind"]}</p>'
            f'<h3>{project["title"]}</h3><p>{project["text"]}</p></div>'
        )
        # this button covers the whole card; its label is read by screen readers
        if st.button(f"Open {project['title']}", key=f"open_{project['id']}"):
            show_project(project)


def projects():
    with st.container(key="work"):
        with st.container(key="head"):
            st.html('<h2 id="projects">Selected projects</h2>')
            kinds = ["All projects"] + list(dict.fromkeys(p["kind"] for p in c.PROJECTS))
            kind = st.pills("Filter projects", kinds, default=kinds[0], label_visibility="collapsed") or kinds[0]
        shown = [p for p in c.PROJECTS if kind in (kinds[0], p["kind"])]
        per_row = 4
        for i in range(0, len(shown), per_row):
            for col, project in zip(st.columns(per_row, gap="medium"), shown[i:i + per_row]):
                with col:
                    card(project)


def open_window(pid):
    if pid == "credentials":
        credentials()
    else:
        show_project(next(p for p in c.PROJECTS if p["id"] == pid))


def go_to(pid):
    """Open a window from inside a section that updates on its own."""
    open_next(pid)
    st.rerun()


def title_of(pid):
    return next(p["title"] for p in c.PROJECTS if p["id"] == pid)


# ---------------------------------------------------------------- try it: the AI model and the gaming dashboard side by side
@st.fragment
def try_ai():
    st.html('<h3>Customer mood reader</h3><p>Type what a customer might say, and my AI model tells you how they feel.</p>')
    emotion_reader()
    if st.button("Open the full app", key="to_emotion"):
        go_to("emotion")


@st.cache_resource(show_spinner=False)
def clothes_model():
    return FashionCNN()


@st.fragment
def try_images():
    st.html("<h3>Clothes &amp; shoes recognizer</h3><p>Pick an item or upload a photo, and my AI model tells you what it is.</p>")
    xs, ys = load_clothes()
    names = [f"{CLOTHES_ICONS[int(y)]} {CLOTHES[int(y)]}" for y in ys]
    pick = st.pills("Try an example", names, default=names[7], key="img_pick") or names[7]
    photo = st.file_uploader("Or upload a photo of one item on a plain background", type=["jpg", "jpeg", "png"], key="img_upload")

    try:
        if photo is not None:
            original = Image.open(photo)
            img28, shown = prepare_photo(original), ImageOps.exif_transpose(original)
        else:
            img28 = xs[names.index(pick)]
            shown = Image.fromarray(np.uint8(img28 * 255)).resize((168, 168), Image.NEAREST)
    except ValueError as err:
        st.info("This photo has a busy background, so the AI can't see the item clearly. Try one item on a plain, "
                "light background, like a photo from an online shop." if "busy" in str(err)
                else "We couldn't find an item in that photo. Try one item on a plain background.")
        img28 = None
    except Exception:
        st.info("We couldn't read that photo. Try a JPG or PNG image.")
        img28 = None

    if img28 is not None:
        probs = clothes_model().predict(img28)
        top = int(np.argmax(probs))
        sure = probs[top] >= 0.80
        left, right = st.columns([1, 2], vertical_alignment="center")
        left.image(shown, width="stretch")
        if sure:
            right.html(
                f'<div class="result answer" role="status"><p class="said">The AI sees</p>'
                f'<p class="verdict big">{CLOTHES_ICONS[top]} {CLOTHES[top]}</p>'
                f'<p class="sure">{probs[top]:.0%} sure</p></div>'
            )
        else:
            # not sure: show the three closest answers, so visitors see how the model is torn
            rows = "".join(
                f'<div class="guess{" first" if n == 0 else ""}"><span>{CLOTHES_ICONS[i]} {CLOTHES[i]}</span>'
                f'<i><u style="width:{probs[i]:.0%}"></u></i><b>{probs[i]:.0%}</b></div>'
                for n, i in enumerate(np.argsort(probs)[::-1][:3])
            )
            right.html(f'<div class="result answer" role="status"><p class="said">Not sure. Its top 3 guesses:</p>{rows}</div>')
    if st.button("Open the full app", key="to_images"):
        go_to("images")


@st.fragment
def try_games():
    st.html("<h3>Gaming dashboard</h3><p>Which games sell best, where and when? Use the filters and every chart updates.</p>")
    games_explorer()
    if st.button("Open the full dashboard", key="to_games"):
        go_to("games")


def try_it():
    with st.container(key="try"):
        st.html('<h2 id="try">Try it yourself</h2>')
        left, right = st.columns(2, gap="medium")
        with left, st.container(key="try_ai"):
            try_ai()
        with right, st.container(key="try_images"):
            try_images()
        with st.container(key="try_games"):
            try_games()


# ---------------------------------------------------------------- three tracks
def tracks():
    with st.container(key="tracks"):
        st.html('<h2 id="tracks">My three tracks</h2>')
        for n, (col, t) in enumerate(zip(st.columns(3, gap="medium"), c.TRACKS), start=1):
            with col, st.container(key=f"box_{t['color']}"):
                st.html(f'<div class="track"><p class="no">Track {n}</p><h3>{t["title"]}</h3><p>{t["text"]}</p>{chips(t["skills"])}</div>')
                for pid in t["projects"]:
                    if st.button(title_of(pid), key=f"track_{n}_{pid}", width="stretch"):
                        open_window(pid)


# ---------------------------------------------------------------- career
MONTHS = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())}


def year_of(text, end=False):
    """'Sep 2017' -> 2017.67, '2013' -> 2013.0 (or 2014.0 as an end), 'Present' -> today."""
    if text == "Present":
        return date.today().year + date.today().month / 12
    *month, year = text.split()
    if not month:
        return int(year) + (1 if end else 0)
    return int(year) + (MONTHS[month[0]] + (1 if end else 0)) / 12


@st.fragment
def career():
    with st.container(key="career"):
        with st.container(key="head_career"):
            st.html('<h2 id="career">Career</h2>')
            groups = ["All"] + list(dict.fromkeys(r[3] for r in c.ROLES))
            group = st.pills("Filter jobs", groups, default="All", label_visibility="collapsed", key="career_group") or "All"
        shown = [r for r in c.ROLES if group in ("All", r[3])]
        strip = st.empty()
        left, right = st.columns([5, 7], gap="large")
        with left:
            i = st.radio(
                "Choose a job", range(len(shown)), format_func=lambda k: f"**{shown[k][1]}**  \n{shown[k][0]}",
                label_visibility="collapsed", key=f"job_{group}",
            )
        dates, title, org, _, points = shown[i]
        with right:
            items = "".join(f"<li>{p}</li>" for p in points)
            st.html(f'<div class="job"><time>{dates}</time><h3>{title}</h3><p>{org}</p><ul>{items}</ul></div>')
            for pid in c.ROLE_PROJECTS.get(title, []):
                if st.button(f"Open: {title_of(pid)}", key=f"job_{pid}"):
                    go_to(pid)
        first, last = 2010, year_of("Present")
        bars = ""
        for k, r in enumerate(shown):
            start, end = (year_of(x.strip(), n == 1) for n, x in enumerate(r[0].split("–")))
            x0, x1 = (start - first) / (last - first) * 100, (end - first) / (last - first) * 100
            lane = "side" if r[3] != "Oracle ERP" else "main"
            bars += f'<i class="{lane}{" on" if k == i else ""}" style="left:{x0:.2f}%;width:calc({x1 - x0:.2f}% - 3px)"></i>'
        ticks = "".join(f'<span style="left:{(y - first) / (last - first) * 100:.2f}%">{y}</span>' for y in range(2010, int(last), 5) if (y - first) / (last - first) < 0.88)
        strip.html(f'<div class="strip" aria-hidden="true">{bars}<div class="ticks">{ticks}<span class="now">Now</span></div></div>')


# ---------------------------------------------------------------- skills
@st.fragment
def skills():
    with st.container(key="skills"):
        st.html('<h2 id="skills">Skills</h2>')
        a, b = st.columns([4, 8], gap="medium", vertical_alignment="bottom")
        search = a.text_input("Search for a skill", placeholder="Python, Workflow, SQL", key="skill_search").strip().lower()
        picked = b.pills("Or choose areas", list(c.SKILLS), selection_mode="multi", key="skill_areas")
        blocks, count = "", 0
        for area, (tools, used) in c.SKILLS.items():
            if picked and area not in picked:
                continue
            found = tools if search in area.lower() else [t for t in tools if search in t.lower()]
            if found:
                count += len(found)
                blocks += f'<div class="skill"><h3>{area}</h3><p>Used in: {used}</p>{chips(found)}</div>'
        if blocks:
            st.html(f'<p class="count" role="status">{count} skills</p><div class="skills">{blocks}</div>')
        else:
            st.html('<p class="count" role="status">No skill matches. Clear the search or the areas to see everything.</p>')


# ---------------------------------------------------------------- about and contact
@st.fragment
def contact():
    st.html('<h3 id="contact">Send me a message</h3><p>Pick a topic and I will start the message for you.</p>')
    topic = st.pills("Topic", list(c.TOPICS), default=next(iter(c.TOPICS)), label_visibility="collapsed", key="topic") or next(iter(c.TOPICS))
    text = st.text_area("Your message", f"Hello Elaf,\n\n{c.TOPICS[topic]}\n\n", height=150, key=f"message_{topic}")
    a, b = st.columns(2)
    a.link_button("Send by email", f"{c.GMAIL}&su={quote('Portfolio: ' + topic)}&body={quote(text)}", width="stretch", type="primary")
    b.link_button("Send by WhatsApp", f"{c.WHATSAPP}?text={quote(text)}", width="stretch")


def about():
    with st.container(key="about"):
        left, right = st.columns([6, 5], gap="large")
        with left:
            st.html(
                f'<div id="about"><h2>{c.NAME}</h2><p class="role">{c.TITLE}</p></div><div class="body">'
                + "".join(f"<p>{p}</p>" for p in c.ABOUT)
                + f'<div class="ways">{link(c.LINKEDIN, "LinkedIn")}{link(c.GITHUB, "GitHub")}{link(c.GMAIL, "Email")}{link(c.WHATSAPP, "WhatsApp")}</div></div>'
            )
            if st.button("View credentials", key="cred_about"):
                credentials()
        with right, st.container(key="contact"):
            contact()
    with st.container(key="foot"):
        st.html(f'<div class="foot"><a href="#top">Back to top</a><span>{c.EMAIL}, {c.PHONE}, {c.LOCATION}</span></div>')


st.html(load_css((ROOT / "styles.css").stat().st_mtime))
top_bar()
hero()
projects()
tracks()
try_it()
career()
skills()
about()

# Open a window that was asked for: by "Next project", by a section button, or by a link such as /?project=emotion
waiting = st.session_state.pop("next_project", None)
if not waiting and not st.session_state.get("link_used"):
    waiting = st.query_params.get("project")
st.session_state.link_used = True
if waiting in [p["id"] for p in c.PROJECTS] + ["credentials"]:
    open_window(waiting)
