
# This magic command MUST be on the first line

import streamlit as st
import google.generativeai as genai
import os  # <-- THIS IS THE FIX (Part 1)

# --- 1. SET UP THE "BRAIN" (THE BACK-END) ---

def call_gemini_api(text_to_summarize):
    """
    Calls the Gemini API to summarize the text.
    Adds error handling for a better user experience.
    """
    try:
        # <-- THIS IS THE FIX (Part 2)
        # Get the API key from the system's environment variables
        API_KEY = os.environ.get('GEMINI_API_KEY')

        if not API_KEY:
            # This error will show up *in the app* if the key is missing
            return "Error: GEMINI_API_KEY not found in environment."

        genai.configure(api_key=API_KEY)

        model = genai.GenerativeModel('gemini-2.5-flash-preview-09-2025')

        system_prompt = "You are an expert academic assistant. Summarize the following text into 3-5 key bullet points for a student."

        response = model.generate_content([system_prompt, text_to_summarize])

        return response.text

    except Exception as e:
        # Catch all other errors (e.g., API connection, bad key)
        return f"An error occurred: {e}"

# --- 2. BUILD THE "BODY" (THE FRONT-END) ---

st.set_page_config(layout="centered")
st.title("Student Summarizer")

user_notes = st.text_area(
    "Paste your notes here:",
    placeholder="""E.g., 'Photosynthesis is the process by which...""",
    height=250
)

if st.button("Summarize"):
    # --- 3. WIRE THE BRAIN TO THE BODY ---

    # Add validation: Check if the text area is empty
    if not user_notes.strip():
        st.error("Please paste some notes to summarize.")
    else:
        # Show a "thinking" spinner
        with st.spinner("AI is thinking..."):
            # Call the "brain"
            summary = call_gemini_api(user_notes)

            # Display the result
            st.subheader("Your Summary:")
            st.markdown(summary)
