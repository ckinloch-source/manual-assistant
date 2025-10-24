# ingest.py
import os
from langchain_community.document_loaders import PyMuPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

def main():
    # ---- CONFIG ----
    MANUAL_PATH = "manual.pdf"  # update this if the file name has changed
    CHUNK_SIZE = 1500           # larger chunks for better context
    CHUNK_OVERLAP = 200
    FAISS_DIR = "faiss_index"
    EMBEDDING_MODEL = "text-embedding-3-small"
    # -----------------

    # Check API key
    OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
    if not OPENAI_API_KEY:
        raise RuntimeError(
            "OPENAI_API_KEY not found. Set it in your shell with "
            "export OPENAI_API_KEY='sk-xxx...' or use a .env file."
        )

    print("Loading full document:", MANUAL_PATH)
    loader = PyMuPDFLoader(MANUAL_PATH)
    docs = loader.load()  # load ALL pages
    print(f"Loaded {len(docs)} pages from the full manual.")

    print("Splitting into chunks...")
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    )

    all_chunks = []
    for i, doc in enumerate(docs, start=1):
        text = doc.page_content
        metadata = {"source": f"page_{i}"}
        split_docs = splitter.create_documents([text], metadatas=[metadata])
        all_chunks.extend(split_docs)

    print(f"Produced {len(all_chunks)} chunks with metadata.")

    print("Creating embeddings (this uses OpenAI API calls)...")
    embeddings = OpenAIEmbeddings(
        openai_api_key=OPENAI_API_KEY,
        model=EMBEDDING_MODEL
    )

    print("Building FAISS vectorstore...")
    db = FAISS.from_documents(all_chunks, embeddings)

    db.save_local(FAISS_DIR)
    print(f"✅ Manual processed and saved to: {FAISS_DIR}")


if __name__ == "__main__":
    main()



    
 



    





 
