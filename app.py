import json
from pathlib import Path

import streamlit as st

# Read the verses and actions from data.json
data_file = Path(__file__).parent / "data.json"
data = json.loads(data_file.read_text(encoding="utf-8"))

st.title("Sukoon & Direction")
st.write("Assalamu alaikum. Take a quiet moment for yourself.")

feeling = st.selectbox("How are you feeling today?", list(data.keys()))

if st.button("Get My Guidance"):
    item = data[feeling]

    st.subheader("Quranic Guidance")
    st.markdown(
        f"<p dir='rtl' lang='ar' style='font-size:2rem; line-height:2.2'>{item['arabic']}</p>",
        unsafe_allow_html=True,
    )
    st.write(f"Surah {item['surah_name']}, {item['reference']}")
    st.write(item["explanation"])

    st.subheader("One Daily Action")
    st.success(item["action"])
