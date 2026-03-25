from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import streamlit as st
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
groq_apikey = os.getenv("GROQ_API_KEY")

# Streamlit UI
st.title("Chatbot with LangChain and Groq")

if not groq_apikey:
    st.error("❌ Need GROQ_API_KEY in .env file")
    st.stop()

try:
    # LLM (Groq)
    llm = ChatGroq(
        groq_api_key=groq_apikey,
        model_name="llama-3.1-8b-instant"
    )
    
    # Prompt Template
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "You are a helpful assistant that answers questions about the world."),
            ("human", "{question}"),
        ]
    )
    
    # Output parser
    output_parser = StrOutputParser()
    
    # Chain
    chain = prompt | llm | output_parser
    
except Exception as e:
    st.error(f"❌ Error initializing chatbot: {str(e)}")
    st.stop()

# User input
question = st.text_input("Ask a question about the world:")

if question:
    with st.spinner("Thinking..."):
        try:
            response = chain.invoke({"question": question})
            st.success("✅ Response:")
            st.write(response)
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")