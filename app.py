import json
from pathlib import Path

import streamlit as st

# Read the verses and actions from data.json
data_file = Path(__file__).parent / "data.json"
data = json.loads(data_file.read_text(encoding="utf-8"))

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
    st.write(f"Surah {item['surah_name']}, {item['reference']}")
    st.write(item["explanation"])

    st.subheader("One Daily Action")
    st.success(item["action"])
