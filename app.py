
import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()
try:
   api_key = os.getenv("GEMINI_API_KEY")
except Exception:
    api_key = os.getenv("GEMINI_API_KEY")


# Connect Gemini AI
if api_key:
    client = genai.Client(api_key=api_key)
else:
    client = None

# Page settings
st.set_page_config(
    page_title="AI Communication Coach",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 AI Communication & Interview Coach")
st.write("Your personal AI assistant for communication and interview preparation.")

if not client:
    st.error("Gemini API key not found. Please check your .env file.")
    st.stop()

# Choose feature
option = st.selectbox(
    "Choose what you want to do:",
    [
        "Interview Answer Improvement",
        "Grammar Correction",
        "Professional Introduction",
        "Interview Practice",
        "Communication Tips"
    ]
)

# User input
if option == "Interview Practice":
    user_input = st.text_input("Enter your interview topic:")
else:
    user_input = st.text_area(
        "Enter your text or question:",
        height=150
    )

if st.button("Generate with AI"):
    if not user_input.strip():
        st.warning("Please enter something first.")

    else:
        with st.spinner("AI is thinking..."):
            try:
                prompts = {
                    "Interview Answer Improvement":
                    "Improve this interview answer. Make it professional, natural and easy to speak.",

                    "Grammar Correction":
                    "Correct the grammar and explain the important corrections simply.",

                    "Professional Introduction":
                    "Create a professional and natural self-introduction for a college student.",

                    "Interview Practice":
                    "Act as a friendly interviewer. Ask one interview question about this topic and give tips for answering it.",

                    "Communication Tips":
                    "Give practical communication improvement tips based on this situation."
                }

                prompt = (
                    prompts[option]
                    + "\n\nUser input:\n"
                    + user_input
                )

                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

                st.subheader("AI Response")
                st.write(response.text)

            except Exception as e:
                st.error(f"Something went wrong: {e}")
