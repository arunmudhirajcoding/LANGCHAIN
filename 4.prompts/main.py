from langchain_groq import ChatGroq
from dotenv import load_dotenv
import streamlit as st 

load_dotenv()
llm = ChatGroq(model="llama-3.1-8b-instant",temperature=1.5)

# uv run streamlit run .\4.prompts\main.py
st.header("Research tool ")
user_input = st.text_input("Enter your prompt")

if st.button('Summarize'):
    result = llm.invoke(user_input)
    st.write(result.content)
    
