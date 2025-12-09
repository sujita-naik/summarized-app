import streamlit as st
from google import genai
client = genai.Client(api_key="AIzaSyBtQK7t5e2pZ4SO4B8xiLoNQ9JwGSELwiI")

st.title("Sujita GPT")
file = st.file_uploader("Upload a file", type=["txt", "pdf", "docx"])
if file:
    st.success("File uploaded successfully!")

def answer(question):

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=question
    )
    return response.text

question = st.text_input("Enter your question")

if st.button("Generate"):
    if question:
        result = answer(question)
        st.write("**Answer:**", result)
        st.snow()
    else:
        st.warning("Please enter a question!")

