# Multilingual RAG Pipeline

A simple Multilingual Retrieval-Augmented Generation (RAG) system that allows users to ask questions in different languages using semantic search and LLMs.

## Features

* PDF document ingestion
* Multilingual embeddings
* Vector search using ChromaDB
* Cross-language question answering
* LLM-based response generation

---

## Tech Stack

* Python
* Sentence Transformers
* ChromaDB
* OpenAI API
* PyMuPDF
* LangChain

---

## Project Structure

```bash
RAG/
│
├── app/
│   ├── main.py
│   ├── embeddings.py
│   ├── ingestion.py
│   ├── llm.py
│   ├── rag_pipeline.py
│   ├── vectordb.py
│   ├── chroma_db/
│   └── data/
│
├── .env
├── requirements.txt
└── run.py
```

---

## Installation

```bash
python -m venv venv
```

Activate virtual environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Add OpenAI API Key

Create a `.env` file:

```env
OPENAI_API_KEY=your_api_key_here
```

---

## Run PDF Ingestion

Place PDF files inside:

```bash
app/data/
```

Run:

```bash
python run.py
```

---

## Run Chatbot

```bash
python app/main.py
```

---

## Example Queries

```text
What is AI?
```

```text
AI क्या है?
```

```text
AI అంటే ఏమిటి?
```

```text
مصنوعی ذہانت کیا ہے؟
```


