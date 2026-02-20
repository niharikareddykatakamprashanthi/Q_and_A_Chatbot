# Q&A Chat Bot
from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os
import streamlit as st
st.write("API KEY FOUND:", bool(os.getenv("OPENAI_API_KEY")))
load_dotenv()

# Function to Load OpenAI model and get responses

def get_openai_response(question):

    llm = ChatOpenAI(api_key= os.getenv('OPENAI_API_KEY'),model = "gpt-4o-mini",temperature = 0.5)
    resp =llm.invoke(question)
    return resp.content

# Initilise streamlit app
st.set_page_config(page_title="Q&A Demo")
st.header("Langchain Application")

input = st.text_input("Input: ",key="input")

submit = st.button("Ask the question")

# If the ask button is clicked

if submit:
    resp = get_openai_response(input)
    st.subheader("The Response is")
    st.write(resp)