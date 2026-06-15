import os
import tempfile
import streamlit as st
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# ----------------------------------
# Load Environment Variables
# ----------------------------------
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# ----------------------------------
# Streamlit UI
# ----------------------------------
st.set_page_config(page_title="PDF Chat Assistant", layout="wide")

st.title("📄 PDF Question Answering using Groq + LangChain")
st.write("Upload a PDF and ask questions from the document.")

uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

# ----------------------------------
# Process PDF
# ----------------------------------
if uploaded_file:

    with st.spinner("Processing PDF..."):

        # Save uploaded PDF temporarily
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
            tmp_file.write(uploaded_file.read())
            pdf_path = tmp_file.name

        # Load PDF
        loader = PyPDFLoader(pdf_path)
        documents = loader.load()

        # Split Text
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=300,
            chunk_overlap=30
        )

        chunks = text_splitter.split_documents(documents)

        # Embeddings
        embeddings = HuggingFaceEmbeddings(
            model_name="all-MiniLM-L6-v2"
        )

        # Vector Store
        vectorstore = FAISS.from_documents(
            chunks,
            embeddings
        )

        retriever = vectorstore.as_retriever(
            search_kwargs={"k": 3}
        )

        # LLM
        chat = ChatGroq(
            model="llama-3.3-70b-versatile",
            api_key=GROQ_API_KEY
        )

        # Prompt
        prompt = PromptTemplate(
            input_variables=["context", "question"],
            template="""
You are an intelligent assistant trained to answer questions
using only the provided context.

Context:
{context}

Question:
{question}

Provide a clear and concise answer.
"""
        )

        # Chain
        chain = (
            {
                "context": retriever,
                "question": RunnablePassthrough()
            }
            | prompt
            | chat
            | StrOutputParser()
        )

        st.success("PDF processed successfully!")

        # Store chain in session state
        st.session_state.chain = chain

# ----------------------------------
# Ask Questions
# ----------------------------------
if "chain" in st.session_state:

    question = st.text_input(
        "Ask a question about the PDF:"
    )

    if st.button("Get Answer"):

        if question:

            with st.spinner("Generating answer..."):
                answer = st.session_state.chain.invoke(
                    question
                )

            st.subheader("Answer")
            st.write(answer)