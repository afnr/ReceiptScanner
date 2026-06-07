import streamlit as st
import json
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from PIL import Image

# Load environment variables
load_dotenv()

# Initialize the Gemini Client
# It automatically picks up GEMINI_API_KEY from the environment
client = genai.Client()

st.set_page_config(page_title="Receipt Auto-Fill AI", page_icon="🧾", layout="centered")

st.title("🧾 Receipt-to-Form Auto-Fill")
st.write("Upload a receipt image, and AI will extract the data into an editable form.")

# Initialize session state to store extracted data so it persists across form edits
if "extracted_data" not in st.session_state:
    st.session_state.extracted_data = {"merchant_name": "", "date": "", "total_amount": "", "currency": ""}

# 1. File Uploader Component
uploaded_file = st.file_uploader("Choose a receipt image...", type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    # Display the uploaded image
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Receipt", use_container_width=True)
    
    # Trigger AI Extraction when the user clicks the button
    if st.button("✨ Extract Data with AI", type="primary"):
        with st.spinner("Analyzing receipt... Please wait..."):
            try:
                # Define the strict structure we want back from the AI using Pydantic-like schema structure
                prompt = """
                Analyze this receipt image and extract the following fields:
                - merchant_name (The name of the store or company)
                - date (The transaction date, formatted as YYYY-MM-DD if possible)
                - total_amount (The final total amount paid as a number/string)
                - currency (The currency symbol or code, e.g., RM, MYR, USD, $)
                
                Return the output STRICTLY as a valid JSON object. Do not include markdown formatting or extra text.
                """
                
                # Call Gemini 2.5 Flash (Multimodal: handles text + images easily)
                response = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=[image, prompt],
                    # Force the model to return structured JSON
                    config=types.GenerateContentConfig(
                        response_mime_type="application/json",
                    )
                )
                
                # Parse the JSON response
                result = json.loads(response.text)
                
                # Update session state with extracted data (safely handling missing keys)
                st.session_state.extracted_data["merchant_name"] = result.get("merchant_name", "")
                st.session_state.extracted_data["date"] = result.get("date", "")
                st.session_state.extracted_data["total_amount"] = str(result.get("total_amount", ""))
                st.session_state.extracted_data["currency"] = result.get("currency", "")
                
                st.success("Extraction complete! Review the form below.")
                
            except Exception as e:
                st.error(f"An error occurred: {e}")

# 2. Editable Form Component
st.write("---")
st.subheader("📋 Review & Edit Extracted Data")

# The text fields pull data from the session state (which updates after AI runs)
with st.form("receipt_form"):
    merchant = st.text_input("Merchant Name", value=st.session_state.extracted_data["merchant_name"])
    date = st.text_input("Date", value=st.session_state.extracted_data["date"])
    total = st.text_input("Total Amount", value=st.session_state.extracted_data["total_amount"])
    currency = st.text_input("Currency", value=st.session_state.extracted_data["currency"])
    
    # Form submission button
    submitted = st.form_submit_button("Submit Form Data")
    if submitted:
        # Mock database saving behavior
        st.balloons()
        st.success("Data successfully submitted and saved locally!")
        st.info(f"""
        **Saved Record Details:**
        * **Merchant:** {merchant}
        * **Date:** {date}
        * **Amount:** {currency} {total}
        """)