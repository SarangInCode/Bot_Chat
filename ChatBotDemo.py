import streamlit as st
from langchain_community.llms import Ollama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant. Answer clearly in 3-5 lines. No self introduction. No unnecessary explanation."),
    ("user", "Question: {question}")
])

st.title("ChatBot Demo with Ollama and LangChain")

user_input = st.text_input("Ask a question:", placeholder="Type your question here...")

llm = Ollama(model="gemma:2b")
output_parser = StrOutputParser()

chain = prompt | llm | output_parser

if user_input:
    response = chain.invoke({"question": user_input})
    st.write("AI Response:", response)
