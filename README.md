# Sukoon & Direction

A small Islamic guidance app. Choose how you feel to get a Quranic verse (Arabic text and recitation), a short explanation and one daily action.

Built with Python, Streamlit and the Groq API as Aspire Generative AI course practice (Week 1, Session 1).

## Run on Windows
1. Install Python from https://www.python.org/downloads/
2. Extract the ZIP and double-click `run_app.bat`.

## Groq AI (optional)
On Streamlit Community Cloud, add this under app Settings > Secrets:

    GROQ_API_KEY = "your-key"

To run locally, copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and add your key.
Without a key the app still works with saved actions. Never upload your key to GitHub.

## Sources and limits
- Arabic text: `quran-json` dataset
- Recitation: Mishary Rashid Alafasy, from https://everyayah.com/
- Explanations were drafted with AI and should be checked against a reliable tafsir.
- AI reflections are not religious rulings or medical advice.
