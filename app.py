
import re
import html
from pathlib import Path
from datetime import datetime

import joblib
import pandas as pd
import streamlit as st


# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="ScamShield AI | Smart Message Protection",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

BASE_DIR = Path(__file__).parent
MODEL_PATH = BASE_DIR / "scamshield_model.pkl"


# --------------------------------------------------
# 2. CUSTOM STYLING
# --------------------------------------------------

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background:
        radial-gradient(ellipse at 10% 5%,
        rgba(248, 210, 219, 0.35), transparent 30%),
        radial-gradient(ellipse at 90% 20%,
        rgba(211, 232, 248, 0.40), transparent 30%),
        #FAF9F7;
    color: #17243C;
}

.block-container {
    max-width: 1120px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

#MainMenu, footer {
    visibility: hidden;
}

/* Navigation */

.brand {
    font-size: 22px;
    font-weight: 800;
    color: #17243C;
    letter-spacing: -0.8px;
}

.brand span {
    color: #E47D91;
}

.nav-note {
    color: #778094;
    font-size: 13px;
    text-align: right;
    padding-top: 7px;
}

/* Hero */

.hero {
    background:
        radial-gradient(circle at 80% 20%,
        rgba(255, 189, 202, 0.60), transparent 35%),
        radial-gradient(circle at 95% 90%,
        rgba(174, 218, 242, 0.55), transparent 38%),
        linear-gradient(120deg, #FFFFFF, #F9F3F4);
    border: 1px solid #F0E9E9;
    border-radius: 26px;
    padding: 43px 38px;
    margin-top: 22px;
    margin-bottom: 32px;
}

.hero-tag {
    display: inline-block;
    background: #FCE8ED;
    color: #A74E66;
    border-radius: 30px;
    padding: 7px 13px;
    font-size: 12px;
    font-weight: 700;
}

.hero h1 {
    font-size: clamp(32px, 5vw, 49px);
    line-height: 1.12;
    letter-spacing: -2px;
    color: #17243C;
    margin: 19px 0 12px 0;
}

.hero p {
    color: #687387;
    font-size: 15px;
    line-height: 1.8;
    max-width: 590px;
}

.hero-icon {
    font-size: 90px;
    text-align: center;
}

/* Sections */

.section-title {
    font-size: 25px;
    font-weight: 800;
    color: #17243C;
    letter-spacing: -0.8px;
    margin-bottom: 5px;
}

.section-subtitle {
    color: #7B8493;
    font-size: 13px;
    margin-bottom: 20px;
}

/* Cards */

.info-card {
    background: rgba(255,255,255,0.83);
    border: 1px solid #F0ECEB;
    border-radius: 19px;
    padding: 22px;
    min-height: 145px;
    box-shadow: 0 8px 25px rgba(36, 43, 64, 0.035);
}

.info-card h4 {
    color: #17243C;
    margin: 10px 0 7px 0;
    font-size: 16px;
}

.info-card p {
    color: #778094;
    font-size: 13px;
    line-height: 1.65;
}

.pastel-icon {
    font-size: 25px;
}

.analyzer-card {
    background: #FFFFFF;
    border: 1px solid #F0E9E9;
    border-radius: 22px;
    padding: 22px;
    box-shadow: 0 12px 35px rgba(36,43,64,0.045);
}

/* Inputs */

.stTextArea textarea {
    background: #FCFBFA !important;
    border: 1px solid #EAE6E5 !important;
    border-radius: 13px !important;
    color: #17243C !important;
    font-size: 14px !important;
}

.stTextArea textarea:focus {
    border-color: #E49AAA !important;
    box-shadow: 0 0 0 2px rgba(228,154,170,0.12) !important;
}

/* Buttons */

.stButton button,
.stFormSubmitButton button {
    background: #17243C;
    color: white;
    border: none;
    border-radius: 11px;
    padding: 11px 23px;
    font-weight: 700;
    transition: 0.2s ease;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    background: #E47D91;
    color: white;
    border: none;
}

/* Results */

.result-box {
    padding: 24px;
    border-radius: 18px;
    margin-top: 16px;
    border: 1px solid transparent;
}

.spam-result {
    background: #FCE8E9;
    border-color: #F4CFD2;
}

.ham-result {
    background: #E5F4EA;
    border-color: #CBE8D3;
}

.result-title {
    font-size: 23px;
    font-weight: 800;
    color: #17243C;
}

.result-description {
    color: #596477;
    font-size: 13px;
    line-height: 1.7;
}

/* Footer */

.footer {
    border-top: 1px solid #EEE9E8;
    padding-top: 22px;
    margin-top: 45px;
    text-align: center;
    color: #858C99;
    font-size: 12px;
}

div[data-testid="stMetric"] {
    background: white;
    border: 1px solid #F0ECEB;
    padding: 15px;
    border-radius: 15px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# 3. LOAD TRAINED MODEL
# --------------------------------------------------

@st.cache_resource
def load_model():

    if not MODEL_PATH.exists():
        return None

    return joblib.load(MODEL_PATH)


model = load_model()


# --------------------------------------------------
# 4. TEXT PREPROCESSING
# Must match training preprocessing
# --------------------------------------------------

def clean_text(text):

    text = text.lower()

    text = re.sub(
        r"http\S+|www\S+",
        " URL ",
        text
    )

    text = re.sub(
        r"[^a-zA-Z0-9\s]",
        " ",
        text
    )

    text = re.sub(
        r"\s+",
        " ",
        text
    ).strip()

    return text


# --------------------------------------------------
# 5. SUSPICIOUS KEYWORD DETECTION
# Heuristic indicators, not model explanations
# --------------------------------------------------

SUSPICIOUS_WORDS = [
    "urgent",
    "winner",
    "won",
    "prize",
    "claim",
    "free",
    "cash",
    "reward",
    "click",
    "verify",
    "account",
    "password",
    "bank",
    "suspended",
    "limited time",
    "congratulations",
    "selected",
    "credit",
    "transfer"
]


def find_suspicious_words(text):

    text_lower = text.lower()

    return [
        word for word in SUSPICIOUS_WORDS
        if re.search(
            r"(?<!\w)" + re.escape(word) + r"(?!\w)",
            text_lower
        )
    ]


# --------------------------------------------------
# 6. SESSION STATE
# --------------------------------------------------

if "history" not in st.session_state:
    st.session_state.history = []

if "result" not in st.session_state:
    st.session_state.result = None


# --------------------------------------------------
# 7. NAVIGATION
# --------------------------------------------------

nav_left, nav_right = st.columns([3, 1])

with nav_left:
    st.markdown(
        '<div class="brand">SCAMSHIELD<span>.</span> AI</div>',
        unsafe_allow_html=True
    )

with nav_right:
    st.markdown(
        '<div class="nav-note">✦ Intelligent Message Protection</div>',
        unsafe_allow_html=True
    )


# --------------------------------------------------
# 8. HERO SECTION
# --------------------------------------------------

hero_left, hero_right = st.columns([3, 1])

with hero_left:

    st.markdown("""
    <div class="hero">
        <span class="hero-tag">
            ✦ AI-POWERED MESSAGE ANALYSIS
        </span>

        <h1>Think before you<br>click.</h1>

        <p>
            Suspicious message in your inbox?
            Let ScamShield AI analyze it using
            Natural Language Processing and Machine Learning.
            Make more informed decisions before responding.
        </p>
    </div>
    """, unsafe_allow_html=True)

with hero_right:
    st.markdown("""
    <div class="hero">
        <div class="hero-icon">🛡️</div>
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# 9. MODEL AVAILABILITY
# --------------------------------------------------

if model is None:

    st.error(
        "Model file not found. "
        "Please upload scamshield_model.pkl "
        "to the GitHub repository root."
    )

    st.stop()


# --------------------------------------------------
# 10. MESSAGE ANALYZER
# --------------------------------------------------

st.markdown(
    '<div class="section-title">Message Analyzer</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">'
    'Paste a message below and let our model inspect it.'
    '</div>',
    unsafe_allow_html=True
)

samples = {
    "Select a sample message": "",
    "Suspicious prize message":
        "Congratulations! You won a free prize. "
        "Click here to claim your cash reward now!",

    "Normal personal message":
        "Hey, are we meeting tomorrow? "
        "Please let me know.",

    "Suspicious account message":
        "URGENT! Your bank account is suspended. "
        "Click the link to verify your password.",

    "Normal reminder":
        "Please call me when you reach home."
}

with st.form("message_form"):

    selected_sample = st.selectbox(
        "Try a sample message",
        list(samples.keys())
    )

    message = st.text_area(
        "Your message",
        value=samples[selected_sample],
        placeholder="Paste your SMS message here...",
        height=155,
        max_chars=5000
    )

    analyze_button = st.form_submit_button(
        "✦ Analyze Message",
        use_container_width=True
    )

    if analyze_button:

        if not message.strip():
            st.warning("Please enter a message first.")

        else:

            cleaned = clean_text(message)

            prediction = model.predict([cleaned])[0]

            probabilities = model.predict_proba([cleaned])[0]

            classes = list(model.classes_)

            spam_probability = float(
                probabilities[classes.index("spam")]
            )

            confidence = float(max(probabilities)) * 100

            suspicious_words = find_suspicious_words(message)

            result = {
                "message": message,
                "prediction": prediction,
                "spam_probability": spam_probability,
                "confidence": confidence,
                "suspicious_words": suspicious_words
            }

            st.session_state.result = result

            st.session_state.history.append({
                "time": datetime.now().strftime("%H:%M:%S"),
                "prediction": prediction.upper(),
                "spam_probability": round(
                    spam_probability * 100, 2
                )
            })


# --------------------------------------------------
# 11. ANALYSIS RESULTS
# --------------------------------------------------

result = st.session_state.result

if result:

    st.markdown("---")

    st.markdown(
        '<div class="section-title">Analysis Results</div>',
        unsafe_allow_html=True
    )

    is_spam = result["prediction"] == "spam"

    if is_spam:

        st.markdown("""
        <div class="result-box spam-result">
            <div class="result-title">
                ⚠️ Potential Spam Detected
            </div>
            <div class="result-description">
                The model classified this message as spam.
                Avoid clicking unknown links or sharing
                sensitive information.
            </div>
        </div>
        """, unsafe_allow_html=True)

    else:

        st.markdown("""
        <div class="result-box ham-result">
            <div class="result-title">
                ✓ Likely Legitimate Message
            </div>
            <div class="result-description">
                The model classified this message as legitimate.
                However, this does not guarantee that
                the message is safe.
            </div>
        </div>
        """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Spam Probability",
            f"{result['spam_probability'] * 100:.2f}%"
        )

    with col2:
        st.metric(
            "Model Confidence",
            f"{result['confidence']:.2f}%"
        )

    with col3:
        st.metric(
            "Suspicious Indicators",
            len(result["suspicious_words"])
        )

    st.markdown("#### Suspicious keywords")

    if result["suspicious_words"]:

        tags = " ".join(
            f"`{word}`"
            for word in result["suspicious_words"]
        )

        st.markdown(tags)

    else:

        st.info(
            "No predefined suspicious keywords were detected."
        )

    st.caption(
        "Keyword indicators are rule-based hints, "
        "not an explanation of the ML model's internal decision."
    )

    with st.expander("View analyzed message"):

        st.write(result["message"])


# --------------------------------------------------
# 12. HOW IT WORKS
# --------------------------------------------------

st.markdown("---")

st.markdown(
    '<div class="section-title">How ScamShield Works</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-subtitle">'
    'Three simple steps to analyze your messages.'
    '</div>',
    unsafe_allow_html=True
)

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("""
    <div class="info-card">
        <div class="pastel-icon">💬</div>
        <h4>01. Paste Message</h4>
        <p>Enter any SMS message you want to inspect.</p>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="info-card">
        <div class="pastel-icon">🧠</div>
        <h4>02. AI Analysis</h4>
        <p>Our NLP pipeline processes text and predicts its category.</p>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="info-card">
        <div class="pastel-icon">🛡️</div>
        <h4>03. Get Results</h4>
        <p>Review the classification and suspicious indicators.</p>
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# 13. RECENT ACTIVITY
# --------------------------------------------------

st.markdown("---")

st.markdown(
    '<div class="section-title">Recent Activity</div>',
    unsafe_allow_html=True
)

history = st.session_state.history

if history:

    history_df = pd.DataFrame(history)

    total = len(history_df)

    spam_count = (
        history_df["prediction"] == "SPAM"
    ).sum()

    ham_count = total - spam_count

    h1, h2, h3 = st.columns(3)

    h1.metric("Analyzed Messages", total)
    h2.metric("Spam Detected", int(spam_count))
    h3.metric("Legitimate", int(ham_count))

    st.dataframe(
        history_df.iloc[::-1],
        use_container_width=True,
        hide_index=True
    )

    if st.button("Clear History"):

        st.session_state.history = []
        st.session_state.result = None
        st.rerun()

else:

    st.info(
        "Your recent analyses will appear here."
    )


# --------------------------------------------------
# 14. FOOTER
# --------------------------------------------------

st.markdown("""
<div class="footer">
    <b>SCAMSHIELD AI</b><br><br>
    Built with Python, NLP & Machine Learning<br>
    Academic Portfolio Project · 2026<br><br>
    This tool is experimental and cannot guarantee
    that any message is safe or fraudulent.
</div>
""", unsafe_allow_html=True)
