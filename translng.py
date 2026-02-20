import streamlit as st
from google import genai

# Initialize Gemini Client
client = genai.Client(api_key=st.secrets["GOOGLE_API_KEY"])

st.set_page_config(
    page_title="AI-Powered Language Translator",
    page_icon="🌐"
)

st.header("🌐 AI-Powered Language Translator")

# 🌍 Full Language Dictionary
LANGUAGES = {
    "English": "English",
    "Spanish": "Spanish",
    "French": "French",
    "German": "German",
    "Chinese (Simplified)": "Chinese",
    "Hindi": "Hindi",
    "Telugu": "Telugu",
    "Tamil": "Tamil",
    "Kannada": "Kannada",
    "Malayalam": "Malayalam",
    "Japanese": "Japanese",
    "Korean": "Korean",
    "Arabic": "Arabic",
    "Russian": "Russian",
    "Portuguese": "Portuguese",
    "Italian": "Italian",
    "Dutch": "Dutch",
    "Turkish": "Turkish",
    "Bengali": "Bengali",
    "Urdu": "Urdu",
    "Thai": "Thai",
    "Vietnamese": "Vietnamese",
    "Greek": "Greek",
    "Polish": "Polish",
    "Swedish": "Swedish",
    "Indonesian": "Indonesian",
    "Hebrew": "Hebrew",
    "Czech": "Czech",
    "Hungarian": "Hungarian",
    "Romanian": "Romanian",
    "Ukrainian": "Ukrainian"
}

def translate_text(text, source_language, target_language):
    prompt = f"""
    Translate the following text from {source_language} to {target_language}.
    Ensure the translation is accurate, fluent, and natural.

    Text:
    {text}
    """

    response = client.models.generate_content(
        model="models/gemini-flash-latest",
        contents=prompt
    )

    return response.text


text = st.text_area("✍️ Enter text to translate:")

source_language = st.selectbox(
    "🌍 Select source language:",
    list(LANGUAGES.keys())
)

target_language = st.selectbox(
    "🎯 Select target language:",
    list(LANGUAGES.keys())
)

if st.button("🔁 Translate"):
    if text.strip():
        translated_text = translate_text(text, source_language, target_language)
        st.subheader("📘 Translated Text:")
        st.write(translated_text)
    else:
        st.warning("⚠️ Please enter text to translate.")

