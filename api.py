import streamlit as st
import google.generativeai as genai

st.title("Welcome to my streamlit App")

user_input = st.text_input("Ask me anything")
genai.configure(api_key="AIzaSyDwukPf-dDf1UdlxQm0M8VJTFfjtPtPVJs")

model = genai.GenerativeModel("models/gemini-2.5-flash")

if user_input:
    respose = model.generate_content(user_input)
    st.write("Generated text")
    st.write(respose.text)