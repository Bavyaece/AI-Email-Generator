import streamlit as st
from google import genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Read API key
api_key = os.getenv("GEMINI_API_KEY")

# Check if API key exists
if not api_key:
    st.error("Gemini API Key not found! Please check your .env file.")
    st.stop()

# Create Gemini client
client = genai.Client(api_key=api_key)

# UI
st.title("📧 AI Email Generator")

recipient = st.text_input("Recipient Name")
purpose = st.text_input("Email Purpose")

tone = st.selectbox(
    "Select Tone",
    ["Formal", "Friendly", "Professional"]
)

if st.button("Generate Email"):

    if recipient == "" or purpose == "":
        st.warning("Please fill all fields.")
    else:
        prompt = f"""
Write a {tone} email.

Recipient: {recipient}

Purpose: {purpose}

Include:
- Subject
- Greeting
- Email Body
- Closing
"""

        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

            st.subheader("Generated Email")
            st.write(response.text)

        except Exception as e:
            st.error(f"Error: {e}")