# ai_chatbot
# 📄 RAG-based Chatbot (LangChain + FAISS + OpenAI)

A Retrieval-Augmented Generation (RAG) based chatbot that allows users to ask questions from documents (PDF).
The system retrieves relevant chunks using a vector database and generates accurate answers using an LLM.

---


## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```
git clone <your-repo-url>
cd <your-project-folder>
```

---

### 2️⃣ Create virtual environment

```
conda create -n chatbot_env python=3.10
conda activate chatbot_env
```

---

### 3️⃣ Install dependencies

```
pip install langchain langchain-community langchain-core langchain-openai openai faiss-cpu pypdf python-dotenv
```

---

### 4️⃣ Set API Key

####  Option 1: Using environment variable


```
set OPENAI_API_KEY=your_api_key
```

---

####  Option 2 : Using `.env`

Create a `.env` file:

```
OPENAI_API_KEY=your_api_key
```

---

## ▶️ Run the Application

```
python chatbot.py
```

---

## 💬 Usage

* Enter your query in the terminal
* The chatbot retrieves relevant document chunks
* Generates an answer using LLM

Example:

```
Ask a query: What are the skills mentioned in the resume?
Answer: The candidate has experience in Python, Machine Learning...
```

---

## 🔧 Dependencies

```
langchain
langchain-community
langchain-core
langchain-openai
faiss-cpu
python-dotenv
pypdf
```
