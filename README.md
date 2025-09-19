# 🤖 Codebasics Q&A Chatbot

## 📌 Project Overview

This is a **Question Answering (QA) system** built using **LangChain**, **Google Generative AI (Gemini)**, and **Streamlit**.  
It allows users to ask questions based on a **CSV knowledge base** (Codebasics FAQs dataset), and get accurate answers derived directly from the provided context.

The system uses:
- **Google Gemini API** for natural language understanding and generation.
- **HuggingFace Embeddings** with **ChromaDB** as the vector store for semantic search.
- **Streamlit** for a simple, interactive web interface.

---

## 🔧 Tech Stack

- **Python 3.10+**
- **LangChain** (orchestration)
- **Google Generative AI (Gemini)**
- **HuggingFace Instructor Embeddings**
- **ChromaDB** (vector database)
- **Streamlit** (UI)
- **dotenv** (environment management)

---

## 🚀 Features & Implementation

### 1. 📂 Knowledge Base Creation
- Loads `codebasics_faqs_with_ans.csv` using `CSVLoader`.
- Converts FAQs into vector embeddings with `hkunlp/instructor-large`.
- Stores embeddings locally in a persistent ChromaDB.

### 2. 🔍 Question Answering
- Retrieves the most relevant chunks using semantic similarity search.
- Passes the retrieved context into Gemini via LangChain.
- Generates **context-aware answers**.
- If the answer is not found → responds with `"I don't know."`.

### 3. 🎨 Streamlit Interface
- Simple UI with:
  - A **"Create Knowledge Base"** button.
  - A **text input box** for questions.
  - A **response area** to display the generated answer.

---

## 📱 Workflow

1. **User Input** → Type a question into the Streamlit app.  
2. **Retriever** → Search knowledge base (Chroma + HuggingFace embeddings).  
3. **LLM (Gemini)** → Generate an answer based on retrieved context.  
4. **Output** → Display answer in the Streamlit app.  

---

## ✅ Best Practices Followed
- `.env` file for secure API key management.
- Persistent ChromaDB (no need to rebuild on every run).
- Clear separation of logic (`langchain_helper.py` for database & chain setup).
- Prompt engineering ensures **faithful answers** (no hallucinations).

---


---

## ⚙️ Local Development Setup

### 1. Clone Repository
```bash
# 1. Clone Repository
git clone https://github.com/your-username/CodebasicsQandAProject.git
cd CodebasicsQandAProject

# 2. Create Virtual Environment
python -m venv venv
# Activate venv:
# Mac/Linux:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# 3. Install Dependencies
pip install -r requirements.txt

# 4. Add Environment Variables
# Create a .env file in the project root with the following content:
# GOOGLE_API_KEY=your_google_api_key_here

# 5. Run the App
streamlit run app.py
```

--- 

## 💡 Developer 
**Kushal Mittal** 
📧 Email: kushalmittal2022@gmail.com 
💼 LinkedIn: [linkedin.com/in/kushalmittal04](https://www.linkedin.com/in/kushalmittal04) 
🧑‍💻 GitHub: [@kushalmittal04](https://github.com/kushalmittal04) 

---
