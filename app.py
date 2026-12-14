import json
from pathlib import Path

import re

import streamlit as st
from groq import Groq

# Read the verses and actions from data.json
data_file = Path(__file__).parent / "data.json"
data = json.loads(data_file.read_text(encoding="utf-8"))

def ask_ai(feeling, item):
    """Return a short reflection and action from Groq, or None if it is not available."""
    try:
        client = Groq(api_key=st.secrets["GROQ_API_KEY"], timeout=15, max_retries=1)
        reply = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            reasoning_effort="low",
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": "You are a gentle assistant for Muslim users. "
                 "Reply in simple English as JSON with two keys: reflection (2 short sentences) "
                 "and action (1 small practical step). Never quote or cite the Quran, Hadith, "
                 "scholars or any religious source. No Arabic text, rulings or medical advice."},
                {"role": "user", "content": f"Feeling: {feeling}. Theme: {item['explanation']}"},
            ],
        )
        result = json.loads(reply.choices[0].message.content)
        text = f"{result['reflection']} {result['action']}"
        # Safety check: reject Arabic text, verse numbers or religious citations
        if re.search(r"[\u0600-\u06FF]|\d+:\d+|hadith|surah|quran|prophet", text, re.I):
            return None
        return result
    except Exception:
        return None


# Design: soft gold geometric band (eight-point stars) and calm colours
STYLE = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Amiri&display=swap');
.stApp { background: #FAF5E9; color: #2F3E33; }
.band { height: 48px; background: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='48' height='48' fill='none' stroke='%23B8975A'%3E%3Cpath d='M12 12h24v24H12z'/%3E%3Cpath d='M24 7l17 17-17 17L7 24z'/%3E%3Cpath d='M0 24h7M41 24h7'/%3E%3C/svg%3E"); }
h1, h3 { color: #56705A !important; text-align: center; }
.welcome { text-align: center; }
.stButton button { width: 100%; background: #56705A; color: #FFFFFF; border: 1px solid #B8975A; }
.verse { direction: rtl; text-align: center; font-family: 'Amiri', serif; font-size: 2rem;
         line-height: 2.3; padding: 1rem; border-block: 2px solid #B8975A; }
</style>
<div class="band"></div>
"""

st.html(STYLE)
st.title("Sukoon & Direction")
st.markdown("<p class='welcome'>Assalamu alaikum. Take a quiet moment for yourself.</p>", unsafe_allow_html=True)

feeling = st.selectbox("How are you feeling today?", list(data.keys()))

if st.button("Get My Guidance"):
    item = data[feeling]

    st.subheader("Quranic Guidance")
    st.markdown(f"<p class='verse' lang='ar'>{item['arabic']}</p>", unsafe_allow_html=True)
    # Real recitation by a human qari, one file for each ayah
    file_name = f"{item['surah_number']:03d}{item['ayah_number']:03d}.mp3"
    st.audio(f"https://everyayah.com/data/Alafasy_128kbps/{file_name}")
    st.caption("Recitation: Mishary Rashid Alafasy, from [EveryAyah](https://everyayah.com/)")
    st.write(f"Surah {item['surah_name']}, {item['reference']}")
    st.write(item["explanation"])

    with st.spinner("Preparing your reflection..."):
        ai = ask_ai(feeling, item)

    if ai:
        st.subheader("Reflection (written by AI)")
        st.write(ai["reflection"])

    st.subheader("One Daily Action")
    st.success(ai["action"] if ai else item["action"])
