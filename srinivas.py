import streamlit as st
from ibm_watson import TextToSpeechV1
from ibm_cloud_sdk_core.authenticators import IAMAuthenticator

# --- IBM Watson Credentials (Replace with Your Own) ---
IBM_API_KEY = "YOUR_IBM_API_KEY"
IBM_SERVICE_URL = "YOUR_IBM_SERVICE_URL"

# --- Simulated Tone-Adaptive Text Rewriting ---
def rewrite_text(text, tone):
    # In a real application, call IBM Watsonx Granite LLM here.
    # For now, just modify text slightly based on tone.
    if tone == "Neutral":
        return text
    elif tone == "Suspenseful":
        return f"Suspense builds... {text}"
    elif tone == "Inspiring":
        return f"Be inspired! {text}"
    else:
        return text

# --- IBM Watson Text-to-Speech Function ---
def get_audio(text, voice):
    authenticator = IAMAuthenticator(IBM_API_KEY)
    tts = TextToSpeechV1(authenticator=authenticator)
    tts.set_service_url(IBM_SERVICE_URL)
    response = tts.synthesize(
        text, voice=voice, accept="audio/mp3"
    ).get_result()
    audio = response.content
    return audio

# --- Streamlit UI ---
st.set_page_config(page_title="EchoVerse – AI Audiobook Tool", layout="wide")
st.title("EchoVerse – AI-Powered Audiobook Creation Tool")
st.write("Convert your text to expressive audio with customizable tone and voice!")

# --- Text Input ---
uploaded_file = st.file_uploader("Upload a .txt file", type="txt")
input_text = st.text_area("Or paste your text here:")

if uploaded_file is not None:
    input_text = uploaded_file.read().decode("utf-8")

# --- Tone Selection ---
tone = st.selectbox("Choose a tone:", ["Neutral", "Suspenseful", "Inspiring"])

# --- Rewrite Button ---
rewritten_text = ""
if st.button("Rewrite Text"):
    if input_text:
        rewritten_text = rewrite_text(input_text, tone)
        st.success("Text rewritten successfully.")

# --- Side-by-Side Text Comparison ---
if input_text and rewritten_text:
    col1, col2 = st.columns(2)
    col1.header("Original Text")
    col1.write(input_text)
    col2.header(f"{tone} Version")
    col2.write(rewritten_text)

# --- Voice Selection ---
voices = {
    "Lisa": "en-US_LisaV3Voice",
    "Michael": "en-US_MichaelV3Voice",
    "Allison": "en-US_AllisonV3Voice"
}
selected_voice = st.selectbox("Choose a voice:", list(voices.keys()))

# --- Audio Generation and Download ---
if rewritten_text:
    if st.button("Generate Audio"):
        try:
            audio_data = get_audio(rewritten_text, voices[selected_voice])
            st.audio(audio_data, format="audio/mp3")
            st.download_button(
                label="Download Narration (MP3)",
                data=audio_data,
                file_name="narration.mp3",
                mime="audio/mp3"
            )
        except Exception as e:
            st.error(f"Error generating audio: {e}")

st.caption("Powered by IBM Watson & Streamlit")