import pandas as pd
import os
import sqlite3
os.environ["TRANSFORMERS_VERBOSITY"] = "error"
from langchain_core.documents import Document
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

CHROMA_DIR = "chrome_store"
COLLECTION = "tickets"
DB_PATH = os.path.join("data", "tickets.db")
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-V2"


def load_ticket_document(db_path: str) -> list[Document]:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        "SELECT * FROM tickets WHERE status = 'resolved'"
    ).fetchall()
    conn.close()
    
    docs = []
    for row in rows:
        content = (
            f"Issue: {row['issue_type']}\n"
            f"Description:{row['description']}\n"
            f"Resolution: {row['resolution']}\n"
        )
        
        docs.append(Document(
            page_content=content,
            metadata={
                "source": "ticket",
                "ticket_id": row["ticket_id"],
                "category": row["category"],
                "status": row["status"]
            }
        ))
        
        return docs
    
def main():
    print("")
    docs = load_ticket_document(DB_PATH)
    print(f"{len(docs)}")
    
    print("Initializing ")
    embeddings = HuggingFaceEmbeddings(model_name=EMBED_MODEL)
    
    print(f"{COLLECTION}")
    vectorstore = Chroma.from_documents(
        documents=docs,
        embedding=embeddings,
        collection_name=COLLECTION,
        persist_directory=CHROMA_DIR
    )
    
    print(f"Done. {vectorstore._collection.count()} vectors stored.")
    
if __name__ == "__main__":
    main()