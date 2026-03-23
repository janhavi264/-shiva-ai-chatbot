import streamlit as st
import random
import re
import base64
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

# =========================
# INIT
# =========================
analyzer = SentimentIntensityAnalyzer()

# =========================
# SHIVA QUOTES
# =========================
shiva_quotes = [
    "In silence, you will find me.",
    "You are not your thoughts.",
    "Destroy your fear, and you will find freedom.",
    "What you seek is already within you.",
    "Let go... and become infinite.",
    "Pain transforms into power.",
    "Stillness is where truth reveals itself."
]

# =========================
# BACKGROUND + STYLE
# =========================
def set_bg(image_file):
    with open(image_file, "rb") as f:
        encoded = base64.b64encode(f.read()).decode()

    st.markdown(f"""
    <style>
    .stApp {{
        background-image: url("data:image/jpg;base64,{encoded}");
        background-size: cover;
        background-position: center;
    }}

    .stApp::before {{
        content: "";
        position: fixed;
        width: 100%;
        height: 100%;
        background: rgba(0,0,0,0.7);
        z-index: -1;
    }}

    body::after {{
        content: "";
        position: fixed;
        width: 100%;
        height: 100%;
        background: radial-gradient(circle, rgba(0,255,255,0.2) 1px, transparent 1px);
        background-size: 50px 50px;
        animation: move 20s linear infinite;
        z-index: -1;
    }}

    @keyframes move {{
        from {{background-position: 0 0;}}
        to {{background-position: 1000px 1000px;}}
    }}

    .quote-box {{
        position: fixed;
        bottom: 100px;
        right: 20px;
        color: white;
        font-style: italic;
        max-width: 300px;
    }}

    .user-msg {{
        background-color: #2b6cb0;
        color: white;
        padding: 10px;
        border-radius: 15px;
        margin: 5px;
        text-align: right;
    }}

    .bot-msg {{
        background-color: #444;
        color: white;
        padding: 10px;
        border-radius: 15px;
        margin: 5px;
        text-align: left;
    }}

    /* INPUT FIX */
    .input-container {{
        position: fixed;
        bottom: 20px;
        width: 60%;
        left: 20%;
        display: flex;
        gap: 10px;
        z-index: 1000;
    }}

    .stButton button {{
        height: 40px;
        width: 80px;
        border-radius: 10px;
        font-size: 14px;
    }}

    input {{
        background-color: rgba(255,255,255,0.1) !important;
        color: white !important;
    }}
    </style>
    """, unsafe_allow_html=True)

# =========================
# 🔊 AUDIO
# =========================
def autoplay_audio(file_path, volume, play_sound):
    with open(file_path, "rb") as f:
        data = f.read()
        b64 = base64.b64encode(data).decode()

    mute = "true" if not play_sound else "false"

    st.markdown(f"""
    <audio id="omAudio" autoplay loop {"muted" if not play_sound else ""}>
        <source src="data:audio/mp3;base64,{b64}" type="audio/mp3">
    </audio>

    <script>
    var audio = document.getElementById("omAudio");
    audio.volume = {volume};

    audio.play().then(() => {{
        audio.muted = {mute};
    }}).catch(() => {{
        document.addEventListener("click", function() {{
            audio.muted = {mute};
            audio.play();
        }});
    }});
    </script>
    """, unsafe_allow_html=True)

# =========================
# CLEAN TEXT
# =========================
def clean_text(text):
    return re.sub(r'[^a-z\s]', '', text.lower())

# =========================
# CHATBOT
# =========================
def chatbot(user_input):

    text = clean_text(user_input)

    if any(w in text for w in ["hi", "hello", "hey"]):
        return "🕉️ I am here... speak freely, my child."

    score = analyzer.polarity_scores(user_input)['compound']

    if score <= -0.4:
        return "🕉️ I feel your pain... sit in silence."
    elif score >= 0.4:
        return "🔱 Rise... you are stronger than your fears."
    else:
        return "🔥 Keep walking your path..."

# =========================
# UI
# =========================
st.set_page_config(page_title="Shiva AI", page_icon="🕉️")

set_bg("Mahadev.jpg")

# SOUND CONTROL
st.sidebar.title("🔊 Sound Control")
play_sound = st.sidebar.toggle("OM Chanting", True)
volume = st.sidebar.slider("Volume", 0.0, 1.0, 0.2)

autoplay_audio("om_chanting2.mp3", volume, play_sound)

# TITLE
st.markdown("""
<h1 style='text-align: center; color: white;'>🕉️ Shiva AI</h1>
""", unsafe_allow_html=True)

# QUOTE
st.markdown(f"""
<div class="quote-box">
"{random.choice(shiva_quotes)}"
</div>
""", unsafe_allow_html=True)

# CHAT STORAGE
if "messages" not in st.session_state:
    st.session_state.messages = []

# DISPLAY CHAT
for sender, msg in st.session_state.messages:
    if sender == "You":
        st.markdown(f"<div class='user-msg'>{msg}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='bot-msg'>{msg}</div>", unsafe_allow_html=True)

# INPUT SECTION
with st.container():
    st.markdown('<div class="input-container">', unsafe_allow_html=True)

    col1, col2 = st.columns([5,1])

    with col1:
        user_input = st.text_input("", placeholder="Share your thoughts with Shiva...")

    with col2:
        send = st.button("Send")

    st.markdown('</div>', unsafe_allow_html=True)

# HANDLE INPUT
if send and user_input:
    response = chatbot(user_input)

    st.session_state.messages.append(("You", user_input))
    st.session_state.messages.append(("Shiva", response))

    st.rerun()