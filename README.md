# RAG Chatbot for PDF Documents

## 📌 Overview

This project is a **Retrieval-Augmented Generation (RAG) Chatbot** that allows users to upload and query PDF documents. The chatbot extracts information from PDFs and provides accurate, context-aware answers using a language model.

It is built using Python and integrates document processing, vector embeddings, and a generative AI model to enable intelligent question-answering over documents.

---

## 🚀 Features

* Upload and process PDF files
* Extract and chunk text from documents
* Generate embeddings for semantic search
* Retrieve relevant document sections based on user queries
* Answer questions using an LLM with context from PDFs
* Simple command-line / web interface (based on your app.py implementation)

---

## 🛠️ Tech Stack

* Python
* LangChain / LLM Framework (if used)
* FAISS / Vector Database (if used)
* OpenAI / Other LLM APIs
* PyPDF / PDF processing libraries

---

## 📂 Project Structure

```
RAG_CHATBOT/
│
├── app.py
├── requirements.txt
├── Aiesl Employees service regulation.pdf
├── .env (not included in repo)
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/singhnupurvns/Rag_chatbot_PDF-S.git
cd Rag_chatbot_PDF-S
```

### 2. Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔐 Environment Variables

Create a `.env` file in the root directory and add:

```
OPENAI_API_KEY=your_api_key_here
```

⚠️ Do NOT upload `.env` to GitHub.

---

## ▶️ Running the Application

```bash
python app.py
```

If using Streamlit:

```bash
streamlit run app.py
```

---

## 📌 How It Works

1. PDF is uploaded or loaded into the system
2. Text is extracted and split into chunks
3. Embeddings are generated for each chunk
4. A vector store is created for similarity search
5. User query is matched with relevant chunks
6. LLM generates a final response using retrieved context

---

## 📈 Future Improvements

* Multi-PDF support
* Chat history memory
* Better UI (Streamlit/React)
* Faster vector search optimization
* Support for more file types (DOCX, TXT)

---

## 👨‍💻 Author

**Nupur Singh**
GitHub: https://github.com/singhnupurvns

---

## 📜 License

This project is open-source and available under the MIT License.
