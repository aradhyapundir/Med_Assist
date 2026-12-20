import html
import random
from pathlib import Path

import pandas as pd
import streamlit as st
from googletrans import Translator
from sentence_transformers import SentenceTransformer, util


st.set_page_config(
    page_title="MediGuide | Health Assistant",
    page_icon="🌿",
    layout="centered",
)

DATASET_PATH = Path(__file__).resolve().parent / "dataset - Sheet1.csv"
SIMILARITY_THRESHOLD = 0.5


@st.cache_resource
def load_resources():
    df = pd.read_csv(DATASET_PATH)
    required_columns = {"disease", "cure"}
    missing_columns = required_columns.difference(df.columns)
    if missing_columns:
        raise ValueError(
            "The health dataset is missing required columns: "
            + ", ".join(sorted(missing_columns))
        )

    model = SentenceTransformer("all-MiniLM-L6-v2")
    disease_embeddings = model.encode(df["disease"].tolist(), convert_to_tensor=True)
    return df, model, disease_embeddings


@st.cache_resource
def get_translator():
    return Translator()


health_tips = {
    "sleep": [
        "Try to get 7–8 hours of sleep and keep a regular bedtime.",
        "A calm, screen-free wind-down can make it easier to fall asleep.",
    ],
    "energy": [
        "Drink water regularly and take a short movement break if you can.",
        "Regular meals and a gentle walk may help support your energy.",
    ],
    "stress": [
        "Pause for a few slow breaths and take a short break if possible.",
        "A little gentle movement or time outdoors may help you reset.",
    ],
    "general": [
        "Keep water nearby and sip throughout the day.",
        "A short walk and a balanced meal can be a good starting point.",
    ],
}

language_codes = {
    "English": "en",
    "Hindi": "hi",
    "Gujarati": "gu",
    "Korean": "ko",
    "Turkish": "tr",
    "German": "de",
    "French": "fr",
    "Arabic": "ar",
    "Urdu": "ur",
    "Tamil": "ta",
    "Telugu": "te",
    "Chinese": "zh-CN",
    "Japanese": "ja",
}


def get_personalized_health_tip(user_input):
    user_input_lower = user_input.lower()
    if "tired" in user_input_lower or "fatigue" in user_input_lower:
        category = "energy"
    elif "sleep" in user_input_lower or "rest" in user_input_lower:
        category = "sleep"
    elif "stress" in user_input_lower or "anxious" in user_input_lower:
        category = "stress"
    else:
        category = "general"
    return random.choice(health_tips[category])


def find_health_guidance(user_input, df, model, disease_embeddings):
    user_embedding = model.encode(user_input, convert_to_tensor=True)
    similarities = util.pytorch_cos_sim(user_embedding, disease_embeddings)[0]
    best_match_idx = int(similarities.argmax().item())
    best_match_score = similarities[best_match_idx].item()

    if best_match_score < SIMILARITY_THRESHOLD:
        return (
            "I couldn’t find a close match in my reference dataset. "
            "Please contact a healthcare professional for advice."
        )
    return df.iloc[best_match_idx]["cure"]


def translate_text(text, destination):
    if destination == "en":
        return text
    return get_translator().translate(text, dest=destination).text


st.markdown(
    """
    <style>
    :root {
        --ink: #173a35;
        --muted: #58716c;
        --green: #187b68;
        --mint: #e8f4ef;
        --paper: #f7faf7;
    }
    .stApp {
        background:
            radial-gradient(ellipse at 12% 0%, #e8f4ef 0, transparent 34rem),
            var(--paper);
        color: var(--ink);
    }
    [data-testid="stHeader"] { background: transparent; }
    [data-testid="stMainBlockContainer"] {
        max-width: 860px;
        padding-top: 3rem;
        padding-bottom: 2rem;
    }
    h1, h2, h3, p, label { color: var(--ink); }
    .eyebrow {
        color: var(--green);
        font-size: 0.8rem;
        font-weight: 700;
        letter-spacing: 0.13em;
        text-transform: uppercase;
        margin-bottom: 0.35rem;
    }
    .subtitle { color: var(--muted); font-size: 1.05rem; }
    .safety-note {
        background: #fff7e8;
        border: 1px solid #f1dfb8;
        border-radius: 12px;
        color: #60491e;
        padding: 0.9rem 1rem;
        margin: 1.2rem 0 1.5rem;
        font-size: 0.92rem;
    }
    div[data-testid="stTextArea"] textarea,
    div[data-testid="stSelectbox"] [data-baseweb="select"] > div {
        background: #ffffff;
        border-color: #d7e4de;
        border-radius: 12px;
    }
    div[data-testid="stButton"] > button {
        background: var(--green);
        border: 1px solid var(--green);
        border-radius: 11px;
        color: #ffffff;
        min-height: 2.8rem;
        font-weight: 650;
        transition: background 150ms ease, transform 150ms ease;
    }
    div[data-testid="stButton"] > button:hover {
        background: #126755;
        border-color: #126755;
        color: #ffffff;
        transform: translateY(-1px);
    }
    .result-card {
        background: #ffffff;
        border: 1px solid #dce9e2;
        border-left: 5px solid var(--green);
        border-radius: 13px;
        padding: 1rem 1.2rem;
        margin-top: 1rem;
    }
    .result-label {
        color: var(--green);
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        margin-bottom: 0.35rem;
    }
    .footer {
        border-top: 1px solid #dce9e2;
        color: var(--muted);
        font-size: 0.85rem;
        margin-top: 2.5rem;
        padding-top: 1rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown('<div class="eyebrow">Your everyday wellness companion</div>', unsafe_allow_html=True)
st.title("MediGuide 🌿")
st.markdown(
    '<p class="subtitle">Ask a health question or get a small, personalized wellness tip.</p>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="safety-note"><strong>A helpful reminder:</strong> MediGuide provides '
    'general information, not a diagnosis or treatment. Always consult a qualified '
    'healthcare professional about medical concerns.</div>',
    unsafe_allow_html=True,
)

if not DATASET_PATH.is_file():
    st.error(f"Could not find the health dataset: {DATASET_PATH.name}")
    st.stop()

with st.spinner("Getting your health guide ready..."):
    df, model, disease_embeddings = load_resources()

user_input = st.text_area(
    "What would you like help with?",
    placeholder="For example: I have a sore throat and mild fever",
    height=120,
    key="health_question",
)
language_choice = st.selectbox("Response language", list(language_codes.keys()))

guidance_button, tip_button = st.columns(2)
with guidance_button:
    get_guidance = st.button("Explore health guidance", use_container_width=True)
with tip_button:
    get_tip = st.button("Get a wellness tip", use_container_width=True)

if get_guidance or get_tip:
    if not user_input.strip():
        st.info("Type a question or a few words about how you’re feeling first.")
    else:
        if get_guidance:
            response = find_health_guidance(user_input, df, model, disease_embeddings)
            label = "General health information"
        else:
            response = get_personalized_health_tip(user_input)
            label = "Your wellness tip"

        translated_response = translate_text(
            response, language_codes[language_choice]
        )
        st.markdown(
            f'<div class="result-card"><div class="result-label">{label}</div>'
            f'<div>{html.escape(translated_response)}</div></div>',
            unsafe_allow_html=True,
        )
        if language_choice != "English":
            st.caption("Translations are automated and may not be fully accurate.")

st.markdown(
    '<div class="footer">Created by Aradhya Pundir · For educational use only</div>',
    unsafe_allow_html=True,
)
