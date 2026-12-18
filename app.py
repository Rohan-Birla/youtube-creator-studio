import os
import re
import io
import sqlite3
import hashlib
import secrets
import hmac
from datetime import datetime

import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

# ================= CONFIGURATION =================

st.set_page_config(
    page_title="Creator Studio AI",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

DB = "creator_studio.db"
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")

# Model ka naam sirf yahin badalna hai.
# (.env me GROQ_MODEL likha ho to wahi use hoga, isliye wahan purana naam na rakhein)
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")

# ================= PAGE NAMES (emoji ke saath) =================

P_HOME = "🏠 Dashboard"
P_SCRIPT = "✍️ AI Script Writer"
P_THUMB = "🖼️ Thumbnail Studio"
P_SEO = "🔎 SEO Booster"
P_VOICE = "🎙️ AI Voice Studio"
P_SHORTS = "⚡ Shorts Maker"
P_HISTORY = "🗂️ My Projects"
P_PROFILE = "🙋 My Profile"

PAGES = [P_HOME, P_SCRIPT, P_THUMB, P_SEO, P_VOICE, P_SHORTS, P_HISTORY, P_PROFILE]

FEATURE_ICONS = {
    "Script": "✍️",
    "Thumbnail": "🖼️",
    "SEO": "🔎",
    "Voice": "🎙️",
    "Shorts": "⚡",
}

# ================= PREMIUM DESIGN =================
# Palette
#   Background  #0b0f1a   Surface #141b2d   Surface-2 #1c2540
#   Border      #2c3757   Text    #f1f5f9   Muted     #a9b4cc
#   Accent      #ff5a5f (coral)  #ffb703 (gold)  #2dd4bf (teal)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"], .stApp, button, input, textarea {
    font-family: 'Plus Jakarta Sans', 'Segoe UI', sans-serif;
}

/* ---------- Background ---------- */
.stApp {
    background:
        radial-gradient(900px 500px at 85% -10%, rgba(255,90,95,0.14), transparent 60%),
        radial-gradient(800px 500px at -10% 110%, rgba(45,212,191,0.10), transparent 60%),
        #0b0f1a;
    color: #f1f5f9;
}

/* Upar ka white bar hatao */
header[data-testid="stHeader"] {
    background: transparent !important;
}
[data-testid="stToolbar"], [data-testid="stDecoration"] {
    background: transparent !important;
}
[data-testid="stToolbar"] * {
    color: #cbd5e1 !important;
}

.block-container {
    padding-top: 3.2rem;
    max-width: 1200px;
}

/* ---------- Text colors (sab kuch clear dikhe) ---------- */
.stApp p, .stApp li, .stApp span, .stApp div {
    color: #e8edf7;
}
h1, h2, h3, h4, h5, h6,
[data-testid="stHeadingWithActionElements"] * {
    color: #ffffff !important;
    font-weight: 800 !important;
}
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] * {
    color: #a9b4cc !important;
}

/* Widget labels (Video Topic, Password, etc.) */
label, [data-testid="stWidgetLabel"], [data-testid="stWidgetLabel"] p,
[data-testid="stWidgetLabel"] span {
    color: #f1f5f9 !important;
    font-weight: 600 !important;
    opacity: 1 !important;
}

/* ---------- Titles ---------- */
.main-title {
    font-size: 44px;
    font-weight: 800;
    line-height: 1.15;
    background: linear-gradient(90deg, #ff5a5f, #ffb703);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.sub-title {
    color: #b7c1d8 !important;
    font-size: 17px;
    margin-bottom: 8px;
}

/* ---------- Sidebar ---------- */
[data-testid="stSidebar"] {
    background: #0f1524;
    border-right: 1px solid #2c3757;
}
[data-testid="stSidebar"] * {
    color: #e8edf7;
}
[data-testid="stSidebar"] [role="radiogroup"] label {
    padding: 8px 10px;
    border-radius: 10px;
    margin-bottom: 2px;
}
[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: #1c2540;
}
[data-testid="stSidebar"] [role="radiogroup"] label p {
    font-size: 15px;
    font-weight: 600;
    color: #f1f5f9 !important;
}

/* ---------- Inputs ---------- */
[data-baseweb="input"], [data-baseweb="base-input"],
[data-baseweb="textarea"], [data-baseweb="select"] > div {
    background-color: #1a2238 !important;
    border: 1px solid #34406a !important;
    border-radius: 10px !important;
}
[data-baseweb="input"]:focus-within, [data-baseweb="textarea"]:focus-within,
[data-baseweb="select"] > div:focus-within {
    border-color: #ff5a5f !important;
    box-shadow: 0 0 0 1px #ff5a5f;
}
input, textarea,
[data-baseweb="select"] div, [data-baseweb="select"] span {
    color: #f8fafc !important;
    -webkit-text-fill-color: #f8fafc !important;
}
input::placeholder, textarea::placeholder {
    color: #8b97b3 !important;
    -webkit-text-fill-color: #8b97b3 !important;
    opacity: 1 !important;
}
[data-baseweb="select"] svg, [data-baseweb="input"] svg {
    fill: #cbd5e1 !important;
    color: #cbd5e1 !important;
}

/* Dropdown list */
[data-baseweb="popover"] ul, [data-baseweb="menu"] {
    background: #1a2238 !important;
}
[data-baseweb="popover"] li, [data-baseweb="menu"] li {
    color: #f1f5f9 !important;
    background: #1a2238 !important;
}
[data-baseweb="popover"] li:hover, [data-baseweb="menu"] li:hover {
    background: #2a3558 !important;
}

/* ---------- Buttons ---------- */
div.stButton > button,
[data-testid="stFormSubmitButton"] > button,
button[kind="secondaryFormSubmit"], button[kind="primaryFormSubmit"] {
    background: linear-gradient(90deg, #ff5a5f, #ff7a45) !important;
    color: #ffffff !important;
    border: 0 !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
    min-height: 46px;
    box-shadow: 0 6px 18px rgba(255, 90, 95, 0.25);
}
div.stButton > button p,
[data-testid="stFormSubmitButton"] > button p {
    color: #ffffff !important;
    font-weight: 700 !important;
}
div.stButton > button:hover,
[data-testid="stFormSubmitButton"] > button:hover {
    filter: brightness(1.08);
    border: 0 !important;
    color: #ffffff !important;
}

div.stDownloadButton > button {
    background: transparent !important;
    color: #2dd4bf !important;
    border: 1.5px solid #2dd4bf !important;
    border-radius: 12px !important;
    font-weight: 700 !important;
    min-height: 44px;
}
div.stDownloadButton > button p {
    color: #2dd4bf !important;
    font-weight: 700 !important;
}
div.stDownloadButton > button:hover {
    background: rgba(45, 212, 191, 0.12) !important;
}

/* ---------- Tabs ---------- */
button[data-baseweb="tab"] p {
    color: #b7c1d8 !important;
    font-weight: 700;
    font-size: 16px;
}
button[data-baseweb="tab"][aria-selected="true"] p {
    color: #ffffff !important;
}
[data-baseweb="tab-highlight"] {
    background-color: #ff5a5f !important;
}

/* ---------- Forms / Metrics / Expanders ---------- */
div[data-testid="stForm"] {
    background: #141b2d;
    border: 1px solid #2c3757;
    border-radius: 16px;
    padding: 24px;
}
div[data-testid="stMetric"] {
    background: #141b2d;
    padding: 16px;
    border-radius: 14px;
    border: 1px solid #2c3757;
    border-left: 4px solid #ffb703;
}
[data-testid="stMetricLabel"] p { color: #b7c1d8 !important; font-weight: 600; }
[data-testid="stMetricValue"] { color: #ffffff !important; font-weight: 800; }

[data-testid="stExpander"] {
    background: #141b2d;
    border: 1px solid #2c3757 !important;
    border-radius: 12px;
}
[data-testid="stExpander"] summary p { color: #f1f5f9 !important; font-weight: 600; }

/* ---------- Alerts (success / error / info) ---------- */
[data-testid="stAlert"] {
    border-radius: 12px;
}
[data-testid="stAlert"] p, [data-testid="stAlert"] div {
    color: #ffffff !important;
    font-weight: 500;
}
[data-testid="stAlertContentSuccess"] { background: rgba(34, 197, 94, 0.22); }
[data-testid="stAlertContentError"]   { background: rgba(239, 68, 68, 0.25); }
[data-testid="stAlertContentInfo"]    { background: rgba(59, 130, 246, 0.22); }
[data-testid="stAlertContentWarning"] { background: rgba(250, 204, 21, 0.20); }

hr { border-color: #2c3757 !important; }

/* ---------- Feature cards ---------- */
.feature-card {
    background: #141b2d;
    border: 1px solid #2c3757;
    border-radius: 16px;
    padding: 20px;
    margin-bottom: 16px;
    min-height: 150px;
}
.feature-card .icon {
    font-size: 34px;
    margin-bottom: 8px;
}
.feature-card .name {
    font-size: 18px;
    font-weight: 800;
    color: #ffffff !important;
    margin-bottom: 4px;
}
.feature-card .desc {
    font-size: 14px;
    color: #b7c1d8 !important;
    line-height: 1.5;
}
.c-coral { border-top: 4px solid #ff5a5f; }
.c-gold  { border-top: 4px solid #ffb703; }
.c-teal  { border-top: 4px solid #2dd4bf; }
.c-blue  { border-top: 4px solid #60a5fa; }
.c-pink  { border-top: 4px solid #f472b6; }
.c-green { border-top: 4px solid #4ade80; }
</style>
""", unsafe_allow_html=True)


# ================= DATABASE =================

def db():
    return sqlite3.connect(DB)


def init_db():
    con = db()
    con.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            salt TEXT NOT NULL
        )
    """)
    con.execute("""
        CREATE TABLE IF NOT EXISTS history(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            feature TEXT NOT NULL,
            topic TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)
    con.commit()
    con.close()


def make_hash(password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt.encode(),
        300000
    ).hex()


def signup(name, email, username, password):
    salt = secrets.token_hex(16)
    hashed = make_hash(password, salt)

    try:
        con = db()
        con.execute("""
            INSERT INTO users(name,email,username,password_hash,salt)
            VALUES(?,?,?,?,?)
        """, (
            name, email.lower(), username, hashed, salt
        ))
        con.commit()
        con.close()
        return True, "Account created successfully!"

    except sqlite3.IntegrityError:
        return False, "Email ya Username already registered hai."


def login_user(login, password):
    con = db()
    user = con.execute("""
        SELECT id,name,email,username,password_hash,salt
        FROM users WHERE email=? OR username=?
    """, (login.lower(), login)).fetchone()
    con.close()

    if not user:
        return None

    entered = make_hash(password, user[5])

    if hmac.compare_digest(entered, user[4]):
        return {
            "id": user[0],
            "name": user[1],
            "email": user[2],
            "username": user[3]
        }

    return None


def save_history(user_id, feature, topic, content):
    con = db()
    con.execute("""
        INSERT INTO history(user_id,feature,topic,content,created_at)
        VALUES(?,?,?,?,?)
    """, (
        user_id,
        feature,
        topic,
        content,
        datetime.now().strftime("%d-%m-%Y %I:%M %p")
    ))
    con.commit()
    con.close()


def get_history(user_id):
    con = db()
    rows = con.execute("""
        SELECT id,feature,topic,content,created_at
        FROM history WHERE user_id=?
        ORDER BY id DESC
    """, (user_id,)).fetchall()
    con.close()
    return rows


def delete_history(item_id, user_id):
    con = db()
    con.execute(
        "DELETE FROM history WHERE id=? AND user_id=?",
        (item_id, user_id)
    )
    con.commit()
    con.close()


init_db()


# ================= AI ENGINE =================

def generate_ai(prompt, system_prompt=None):
    if not GROQ_API_KEY:
        raise ValueError(
            "GROQ_API_KEY nahi mili. Apni .env file check karein."
        )

    client = Groq(api_key=GROQ_API_KEY)

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": system_prompt or
                "You are a professional YouTube content creation assistant. "
                "Give useful, original, detailed answers."
            },
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        max_tokens=6000
    )

    return response.choices[0].message.content


def language_instruction(language):
    if language == "Hindi":
        return "Write the complete output in natural Hindi."
    elif language == "Hinglish":
        return "Write in natural Hindi-English Hinglish."
    return "Write the complete output in English."


def feature_card(icon, name, desc, color):
    st.markdown(
        f"""
        <div class="feature-card {color}">
            <div class="icon">{icon}</div>
            <div class="name">{name}</div>
            <div class="desc">{desc}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# ================= LOGIN / SIGNUP =================

def auth_screen():

    st.markdown(
        '<div class="main-title">🎬 Creator Studio AI</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="sub-title">🚀 Your Professional YouTube Content Workspace</div>',
        unsafe_allow_html=True
    )

    st.write("")

    left, center, right = st.columns([1, 2, 1])

    with center:
        login_tab, signup_tab = st.tabs(
            ["🔐 Login", "✨ Create Account"]
        )

        with login_tab:
            st.subheader("👋 Welcome Back!")

            with st.form("login_form"):
                login = st.text_input(
                    "📧 Email or Username",
                    placeholder="Enter your Gmail or username"
                )
                password = st.text_input(
                    "🔑 Password",
                    type="password",
                    placeholder="Enter your password"
                )
                submit = st.form_submit_button(
                    "🔓 Login",
                    use_container_width=True
                )

                if submit:
                    if not login.strip() or not password:
                        st.warning("Please enter all details.")
                    else:
                        user = login_user(login.strip(), password)

                        if user:
                            st.session_state.user = user
                            st.session_state.logged_in = True
                            st.rerun()
                        else:
                            st.error(
                                "Email/Username ya Password galat hai."
                            )

        with signup_tab:
            st.subheader("🎉 Create Your Account")

            with st.form("signup_form"):
                name = st.text_input(
                    "🙂 Full Name",
                    placeholder="Enter your full name"
                )
                email = st.text_input(
                    "📧 Gmail / Email",
                    placeholder="example@gmail.com"
                )
                username = st.text_input(
                    "🏷️ Username",
                    placeholder="Choose a username"
                )
                password = st.text_input(
                    "🔑 Create Password",
                    type="password",
                    placeholder="Minimum 8 characters"
                )
                confirm = st.text_input(
                    "🔒 Confirm Password",
                    type="password",
                    placeholder="Enter password again"
                )

                submit = st.form_submit_button(
                    "🚀 Create My Account",
                    use_container_width=True
                )

                if submit:
                    if not all([
                        name.strip(), email.strip(),
                        username.strip(), password, confirm
                    ]):
                        st.warning("Please fill all fields.")

                    elif not re.fullmatch(
                        r"[^@\s]+@[^@\s]+\.[^@\s]+",
                        email.strip()
                    ):
                        st.error("Enter a valid email address.")

                    elif len(username.strip()) < 3:
                        st.error("Username must be at least 3 characters.")

                    elif not re.fullmatch(
                        r"[A-Za-z0-9_.-]+", username.strip()
                    ):
                        st.error("Username mein letters, numbers, _ . - use karein.")

                    elif len(password) < 8:
                        st.error("Password must be at least 8 characters.")

                    elif password != confirm:
                        st.error("Passwords do not match.")

                    else:
                        success, message = signup(
                            name.strip(),
                            email.strip(),
                            username.strip(),
                            password
                        )

                        if success:
                            st.success(message)
                            st.info(
                                "Ab Login tab par jaakar login karein."
                            )
                        else:
                            st.error(message)


# ================= MAIN DASHBOARD =================

def dashboard():

    user = st.session_state.user

    with st.sidebar:
        st.markdown("## 🎬 Creator Studio AI")
        st.caption("✨ Your AI YouTube Workspace")
        st.divider()

        page = st.radio("MAIN MENU", PAGES)

        st.divider()
        st.write(f"👋 Hello, **{user['name']}**")
        st.caption(f"📧 {user['email']}")

        if st.button("🚪 Logout", use_container_width=True):
            for key in [
                "user", "last_result", "last_topic", "thumbnail_result",
                "seo_result", "shorts_result", "voice_audio"
            ]:
                st.session_state.pop(key, None)
            st.session_state.logged_in = False
            st.rerun()

    st.markdown(
        '<div class="main-title">🎬 Creator Studio AI</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="sub-title">Create smarter. Grow faster. Make better videos. 🚀</div>',
        unsafe_allow_html=True
    )

    # ================= HOME =================

    if page == P_HOME:

        st.subheader("🚀 Your Creator Dashboard")

        history = get_history(user["id"])

        c1, c2, c3 = st.columns(3)

        c1.metric("📁 Total Projects", len(history))
        c2.metric(
            "✍️ Scripts Created",
            sum(1 for x in history if x[1] == "Script")
        )
        c3.metric(
            "⚡ Shorts Created",
            sum(1 for x in history if x[1] == "Shorts")
        )

        st.write("")
        st.subheader("🛠️ AI Tools")

        features = [
            ("✍️", "AI Script Writer",
             "Hook se CTA tak, record karne ke liye ready full script.", "c-coral"),
            ("🖼️", "Thumbnail Studio",
             "Click-worthy thumbnail ke liye detailed image prompt.", "c-gold"),
            ("🔎", "SEO Booster",
             "Titles, description, keywords, tags aur hashtags ek jagah.", "c-teal"),
            ("🎙️", "AI Voice Studio",
             "Script ko MP3 voice-over me badlo.", "c-blue"),
            ("⚡", "Shorts Maker",
             "Fast-paced Shorts script captions aur visuals ke saath.", "c-pink"),
            ("🗂️", "My Projects",
             "Purane scripts aur prompts dobara dekho aur download karo.", "c-green"),
        ]

        cols = st.columns(3)

        for i, (icon, name, desc, color) in enumerate(features):
            with cols[i % 3]:
                feature_card(icon, name, desc, color)

        st.info(
            "👈 Sidebar se koi bhi AI tool select karke apna project shuru karein."
        )

    # ================= SCRIPT GENERATOR =================

    elif page == P_SCRIPT:

        st.subheader("✍️ AI YouTube Script Writer")

        with st.form("script_form"):
            topic = st.text_input(
                "🎯 Video Topic",
                placeholder="Example: Black Holes ke 10 Rahasya"
            )

            language = st.selectbox(
                "🌐 Script Language",
                ["Hindi", "Hinglish", "English"]
            )

            duration = st.selectbox(
                "⏱️ Video Duration",
                ["1 Minute", "3 Minutes", "5 Minutes",
                 "8 Minutes", "10 Minutes", "15 Minutes", "20 Minutes"]
            )

            style = st.selectbox(
                "🎭 Video Style",
                ["Educational", "Documentary", "Storytelling",
                 "Motivational", "Entertainment", "Facts"]
            )

            submitted = st.form_submit_button(
                "✨ Generate Full Script",
                use_container_width=True
            )

        if submitted:
            if not topic.strip():
                st.warning("Please enter a video topic.")
            else:
                prompt = f"""
                Create a complete YouTube video script.

                Topic: {topic}
                Language: {language}
                Duration: {duration}
                Style: {style}

                Include:
                1. Powerful opening hook.
                2. Introduction.
                3. Detailed main content with sections.
                4. Interesting examples.
                5. Audience engagement.
                6. Strong conclusion.
                7. Subscribe and like CTA.

                Make the script engaging, original and ready to record.
                {language_instruction(language)}
                """

                with st.spinner("🧠 AI is writing your script..."):
                    try:
                        result = generate_ai(prompt)
                        save_history(
                            user["id"], "Script", topic, result
                        )
                        st.session_state.last_result = result
                        st.session_state.last_topic = topic
                        st.success("🎉 Your script is ready!")

                    except Exception as e:
                        st.error(f"AI Error: {e}")

        if st.session_state.get("last_result"):
            st.markdown("### 📄 Generated Script")
            st.text_area(
                "Your Script",
                st.session_state.last_result,
                height=450
            )
            st.download_button(
                "⬇️ Download Script",
                st.session_state.last_result,
                file_name="youtube_script.txt",
                mime="text/plain"
            )

    # ================= THUMBNAIL GENERATOR =================

    elif page == P_THUMB:

        st.subheader("🖼️ AI Thumbnail Prompt Studio")

        with st.form("thumbnail_form"):
            topic = st.text_input(
                "🎯 Video Topic",
                placeholder="Example: 7 Biggest Space Mysteries"
            )
            style = st.selectbox(
                "🎨 Thumbnail Style",
                ["Cinematic", "MrBeast Style", "Documentary",
                 "Realistic", "Gaming", "Minimal"]
            )
            language = st.selectbox(
                "🔤 Text Language",
                ["Hindi", "English", "Hinglish"]
            )

            submitted = st.form_submit_button(
                "🎨 Generate Thumbnail Prompt",
                use_container_width=True
            )

        if submitted:
            if not topic.strip():
                st.warning("Enter a video topic.")
            else:
                prompt = f"""
                Create a professional AI image generation prompt
                for a YouTube thumbnail.

                Topic: {topic}
                Style: {style}
                Text language: {language}

                Include:
                - 16:9 landscape composition
                - Main subject and facial expression
                - Background and lighting
                - Strong color contrast
                - Large readable headline suggestion
                - Composition and visual hierarchy
                - Professional high-click-through design
                - Negative prompt to avoid visual mistakes

                Give a detailed ready-to-use image prompt.
                """

                with st.spinner("🎨 Creating thumbnail prompt..."):
                    try:
                        result = generate_ai(prompt)
                        save_history(
                            user["id"], "Thumbnail", topic, result
                        )
                        st.session_state.thumbnail_result = result
                        st.success("🖼️ Thumbnail prompt ready!")

                    except Exception as e:
                        st.error(f"AI Error: {e}")

        if st.session_state.get("thumbnail_result"):
            st.markdown("### 🖼️ Your Thumbnail Prompt")
            st.text_area(
                "Image Generation Prompt",
                st.session_state.thumbnail_result,
                height=350
            )
            st.download_button(
                "⬇️ Download Prompt",
                st.session_state.thumbnail_result,
                file_name="thumbnail_prompt.txt"
            )

    # ================= SEO GENERATOR =================

    elif page == P_SEO:

        st.subheader("🔎 YouTube SEO Booster")

        with st.form("seo_form"):
            topic = st.text_input(
                "🎯 Video Topic",
                placeholder="Enter your video topic"
            )
            language = st.selectbox(
                "🌐 SEO Language",
                ["Hindi", "English", "Hinglish"]
            )

            submitted = st.form_submit_button(
                "🚀 Generate SEO",
                use_container_width=True
            )

        if submitted:
            if not topic.strip():
                st.warning("Enter a topic.")
            else:
                prompt = f"""
                Generate a complete YouTube SEO package.

                Topic: {topic}
                Language: {language}

                Provide:
                1. 5 attractive SEO titles.
                2. SEO optimized description.
                3. 20 relevant search keywords.
                4. 15 relevant hashtags.
                5. YouTube tags separated by commas.
                6. Pinned comment.
                7. Audience search intent.

                Do not promise guaranteed rankings.
                {language_instruction(language)}
                """

                with st.spinner("🔎 Generating SEO package..."):
                    try:
                        result = generate_ai(prompt)
                        save_history(
                            user["id"], "SEO", topic, result
                        )
                        st.session_state.seo_result = result
                        st.success("🔎 SEO package ready!")

                    except Exception as e:
                        st.error(f"AI Error: {e}")

        if st.session_state.get("seo_result"):
            st.markdown("### 📈 SEO Results")
            st.text_area(
                "SEO Content",
                st.session_state.seo_result,
                height=400
            )
            st.download_button(
                "⬇️ Download SEO",
                st.session_state.seo_result,
                file_name="youtube_seo.txt"
            )

    # ================= VOICE GENERATOR =================

    elif page == P_VOICE:

        st.subheader("🎙️ Text to Speech Voice Studio")

        st.info(
            "🎧 Text ko MP3 audio mein convert karein. "
            "Is feature ke liye gTTS aur internet connection chahiye."
        )

        text_input = st.text_area(
            "📝 Enter your script",
            height=250,
            placeholder="Paste your YouTube script here..."
        )

        voice_language = st.selectbox(
            "🌐 Voice Language",
            ["Hindi", "English", "Hinglish"]
        )

        if st.button("🎙️ Generate MP3", use_container_width=True):

            if not text_input.strip():
                st.warning("Please enter your script.")
            else:
                try:
                    from gtts import gTTS

                    lang = "hi" if voice_language == "Hindi" else "en"

                    with st.spinner("🎙️ Generating voice..."):
                        audio = gTTS(
                            text=text_input,
                            lang=lang,
                            slow=False
                        )

                        buffer = io.BytesIO()
                        audio.write_to_fp(buffer)
                        audio_bytes = buffer.getvalue()

                        st.session_state.voice_audio = audio_bytes

                        save_history(
                            user["id"],
                            "Voice",
                            "Voice generation",
                            text_input
                        )

                    st.success("🎧 Voice generated successfully!")

                except Exception as e:
                    st.error(f"Voice Error: {e}")

        if st.session_state.get("voice_audio"):
            st.audio(
                st.session_state.voice_audio,
                format="audio/mp3"
            )

            st.download_button(
                "⬇️ Download MP3",
                st.session_state.voice_audio,
                file_name="youtube_voice.mp3",
                mime="audio/mpeg"
            )

    # ================= SHORTS GENERATOR =================

    elif page == P_SHORTS:

        st.subheader("⚡ YouTube Shorts Maker")

        with st.form("shorts_form"):
            topic = st.text_input(
                "🎯 Shorts Topic",
                placeholder="Example: 3 Amazing Facts About Earth"
            )

            language = st.selectbox(
                "🌐 Language",
                ["Hindi", "Hinglish", "English"]
            )

            duration = st.selectbox(
                "⏱️ Shorts Duration",
                ["15 Seconds", "30 Seconds", "45 Seconds", "60 Seconds"]
            )

            submitted = st.form_submit_button(
                "⚡ Generate Shorts Script",
                use_container_width=True
            )

        if submitted:
            if not topic.strip():
                st.warning("Enter a topic.")
            else:
                prompt = f"""
                Create an engaging YouTube Shorts script.

                Topic: {topic}
                Language: {language}
                Duration: {duration}

                Include:
                1. Attention-grabbing first 2 seconds.
                2. Fast paced script.
                3. Interesting facts or story.
                4. Suggested visual changes.
                5. On-screen captions.
                6. Strong ending and CTA.

                Make it engaging and easy to speak.
                {language_instruction(language)}
                """

                with st.spinner("⚡ Creating Shorts..."):
                    try:
                        result = generate_ai(prompt)
                        save_history(
                            user["id"], "Shorts", topic, result
                        )
                        st.session_state.shorts_result = result
                        st.success("⚡ Shorts script ready!")

                    except Exception as e:
                        st.error(f"AI Error: {e}")

        if st.session_state.get("shorts_result"):
            st.markdown("### 📱 Your Shorts Script")
            st.text_area(
                "Your Shorts Script",
                st.session_state.shorts_result,
                height=350
            )
            st.download_button(
                "⬇️ Download Shorts",
                st.session_state.shorts_result,
                file_name="youtube_shorts.txt"
            )

    # ================= HISTORY =================

    elif page == P_HISTORY:

        st.subheader("🗂️ Your Creation History")

        rows = get_history(user["id"])

        if not rows:
            st.info("📭 Abhi koi project history mein nahi hai.")
        else:
            st.metric("📁 Total Saved Projects", len(rows))

            for item in rows:
                item_id, feature, topic, content, created = item
                icon = FEATURE_ICONS.get(feature, "📄")

                with st.expander(
                    f"{icon} {feature} | {topic} | {created}"
                ):
                    st.text_area(
                        "Saved Content",
                        content,
                        height=200,
                        key=f"history_{item_id}"
                    )

                    c1, c2 = st.columns(2)

                    with c1:
                        st.download_button(
                            "⬇️ Download",
                            content,
                            file_name=f"{feature.lower()}_{item_id}.txt",
                            key=f"download_{item_id}"
                        )

                    with c2:
                        if st.button(
                            "🗑️ Delete",
                            key=f"delete_{item_id}"
                        ):
                            delete_history(item_id, user["id"])
                            st.rerun()

    # ================= PROFILE =================

    elif page == P_PROFILE:

        st.subheader("🙋 My Profile")

        st.markdown("### 🪪 Account Information")

        st.write(f"**🙂 Full Name:** {user['name']}")
        st.write(f"**📧 Email:** {user['email']}")
        st.write(f"**🏷️ Username:** {user['username']}")

        st.divider()

        rows = get_history(user["id"])

        st.metric("📁 Your Total Projects", len(rows))

        st.success("✅ Your account is active!")


# ================= APPLICATION ENTRY =================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user" not in st.session_state:
    st.session_state.user = None

if not st.session_state.logged_in:
    auth_screen()
    st.stop()

dashboard()
