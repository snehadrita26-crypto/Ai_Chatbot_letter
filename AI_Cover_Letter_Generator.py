import streamlit as st
import google.generativeai as genai
import os

# Configure API key correctly
genai.configure(api_key=os.environ["GOOGLE_API_KEY"])

# Use a valid model
model = genai.GenerativeModel("gemini-1.5-flash")

st.title("AI Cover Letter Generator")

job_title = st.text_input("Job Title")
summary = st.text_area("Resume Summary")

if st.button("Generate Cover Letter"):
    if not job_title or not summary:
        st.error("Please fill in both Job Title and Resume Summary")
        st.stop()

    prompt = f"""
    Write a professional cover letter for the role of {job_title}
    using the following resume summary:
    {summary}
    """

    response = model.generate_content(prompt)
    st.write(response.text)

