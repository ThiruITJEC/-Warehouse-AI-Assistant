# ==================================================
# vector1.py
# Inventory Vector Store using Chroma + Ollama
# Python 3.11 Compatible | Error-Free Version
# ==================================================

import os
import pandas as pd
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

# ==================================================
# CONFIG
# ==================================================
CSV_FILE = r"C:\Users\user\Downloads\archive (3)\ML-Dataset.csv"
DB_LOCATION = "./vector_store/inventory_db"
COLLECTION_NAME = "inventory_management_data"
EMBED_MODEL = "mxbai-embed-large"

# Ensure DB directory exists
os.makedirs(DB_LOCATION, exist_ok=True)

# ==================================================
# LOAD EMBEDDINGS
# ==================================================
def load_embeddings():
    return OllamaEmbeddings(model=EMBED_MODEL)

# ==================================================
# GET RETRIEVER (USED BY STREAMLIT)
# ==================================================
def get_retriever():
    embeddings = load_embeddings()

    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        persist_directory=DB_LOCATION,
        embedding_function=embeddings
    )

    return vector_store.as_retriever(search_kwargs={"k": 10})

# ==================================================
# INGEST INVENTORY CSV INTO CHROMA
# ==================================================
def ingest_csv():
    print("🚀 Starting Inventory CSV ingestion...")

    if not os.path.exists(CSV_FILE):
        raise FileNotFoundError(f"❌ CSV file not found: {CSV_FILE}")

    df = pd.read_csv(CSV_FILE)
    print(f"📄 Rows found in CSV: {len(df)}")

    embeddings = load_embeddings()

    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        persist_directory=DB_LOCATION,
        embedding_function=embeddings
    )

    # Prevent duplicate ingestion
    try:
        existing_count = vector_store._collection.count()
    except Exception:
        existing_count = 0

    if existing_count > 0:
        print(f"✅ Database already has {existing_count} records. Skipping ingestion.")
        return

    documents = []
    ids = []

    for idx, row in df.iterrows():
        content = (
            f"Product ID: {row.get('ProductID', idx)}. "
            f"Product Name: {row.get('ProductName', 'Unknown')}. "
            f"Category: {row.get('Category', 'General')}. "
            f"Available quantity is {row.get('Quantity', 'N/A')} units. "
            f"Reorder level is {row.get('ReorderLevel', 'N/A')} units. "
            f"Supplier: {row.get('Supplier', 'Unknown')}. "
            f"Unit price is {row.get('Price', 'N/A')} USD. "
            f"Warehouse location: {row.get('Warehouse', 'Main')}. "
            f"Last updated on {row.get('LastUpdated', 'Unknown')}."
        )

        documents.append(
            Document(
                page_content=content,
                metadata={
                    "product_id": str(row.get("ProductID", idx)),
                    "category": str(row.get("Category", "General")),
                    "warehouse": str(row.get("Warehouse", "Main"))
                }
            )
        )

        ids.append(str(idx))

    vector_store.add_documents(documents=documents, ids=ids)
    vector_store.persist()

    print("🎉 Ingestion completed successfully!")
    print(f"📦 Total inventory records ingested: {len(documents)}")

# ==================================================
# MAIN (RUN ONCE FOR INGESTION)
# ==================================================
if __name__ == "__main__":
    ingest_csv()
