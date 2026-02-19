# -Warehouse-AI-Assistant
AI-powered warehouse management dashboard with local LLMs, vector search, and real-time inventory insights.
**An AI-powered warehouse management dashboard built with Streamlit, LangChain, Ollama, and ChromaDB.**
This system enables intelligent inventory search, low-stock insights, shipment analysis, and conversational AI — all running locally with no cloud dependency.

**✨ Features
📊 Dashboard & UI**

Animated warehouse-themed background

Real-time KPIs (Inventory, Shipments, SKUs, AI status)

Inventory CSV / Excel upload

Inventory preview & analytics

Activity logs & session tracking

**🤖 AI Capabilities**

Conversational Warehouse AI Assistant

Multi-mode support:

Inventory Assistant

Shipment Assistant

Multi-Task Assistant

Context-aware responses using vector search

Zero hallucinations (answers only from uploaded data)

GPT-style response accuracy scoring

**🧠 Vector Search**

CSV data ingested into ChromaDB

High-quality embeddings using Ollama

Fast semantic retrieval with metadata support

Persistent local vector storage

**🔒 Privacy & Security
**
Runs 100% locally

No external APIs

No data leaves your machine

**🧰 Tech Stack**
Layer	Technology
Frontend	Streamlit
AI Framework	LangChain
LLM Runtime	Ollama
Embeddings	mxbai-embed-large
Vector DB	ChromaDB
Language	Python 3.11
UI	Custom CSS + Animations
**📁 Project Structure**
warehouse-ai-dashboard/
│
├── app.py                 # Streamlit dashboard
├── vector1.py             # CSV ingestion + vector retriever
├── vector_store/          # Persistent Chroma database
├── requirements.txt       # Python dependencies
├── README.md              # Project documentation
└── assets/                # (optional) icons, images

**⚙️ Setup Instructions**
**1️⃣ Install Ollama**

Download and install Ollama:

https://ollama.com


Pull required models:

ollama pull mxbai-embed-large
ollama pull gemma:latest

**2️⃣ Create Virtual Environment (Python 3.11)**
py -3.11 -m venv venv
venv\Scripts\activate

**3️⃣ Install Dependencies**
pip install -U pip
pip install -r requirements.txt


If you don’t have requirements.txt yet:

pip install langchain langchain-core langchain-community \
langchain-ollama langchain-chroma chromadb \
streamlit pandas ollama plotly

**📥 Ingest Inventory Data**

Update CSV path in vector1.py, then run:

python vector1.py


This will:

Read inventory CSV

Generate embeddings

Store vectors in ChromaDB

Run only once (or when data changes).

**▶️ Run the Dashboard**
streamlit run app.py

**
Open in browser:
**
http://localhost:8501
