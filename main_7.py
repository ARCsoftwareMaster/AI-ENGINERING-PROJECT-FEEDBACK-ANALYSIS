import os
os.environ["TRANSFORMERS_VERBOSITY"] = "error"
from langchain_community.document_loaders import PyPDFLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter


CHROMA_DIR = "chrome_store"
COLLECTION = "guides"
PDF_PATH = os.path.join("data", "telecom_guide.pdf")
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-V2"
CHUNK_SIZE = 600
CHUNK_OVERLAP = 100

def main():
    print("")
    loader = PyPDFLoader(PDF_PATH)
    pages = loader.load()
    print(f"{len(pages)}")
    
    print(f"(size={CHUNK_SIZE},  overlap={CHUNK_OVERLAP})")
    splitter = RecursiveCharacterTextSplitter(
        chunk_size= CHUNK_SIZE,
        chunk_overlap= CHUNK_OVERLAP,
        separators=[""]
    )
    
    chunks= splitter.split_documents(pages)
    for i,chunk in enumerate(chunks):
        chunk.metadata["source"] = "guide"
        chunk.metadata["chunk_index"] = i
        
    print(f"{len(chunks)}")
    
    print("")
    embeddings= HuggingFaceEmbeddings(model_name=EMBED_MODEL)
    
    print(f"{COLLECTION}")
    vectorstore= Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name=COLLECTION,
        persist_directory=CHROMA_DIR
    )
    
    print(f" Done. {vectorstore._collection.count()}")
    
if __name__ == "__main__":
    main()