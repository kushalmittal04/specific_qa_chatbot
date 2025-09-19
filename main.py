from langchain_helper import create_vector_db, get_qa_chain
import streamlit as st

st.title("Specific QA Chatbot🌱")
btn = st.button("Create Knowledge Base")
if btn:
    pass

question = st.text_input("Question: ")
if question:
    chain = get_qa_chain()
    response = chain.invoke(question)
    st.header("Answer: ")
    st.write(response["result"])