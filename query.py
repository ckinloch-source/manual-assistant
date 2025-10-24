# query.py
"""
Interactive Q&A against your PDF chunks using FAISS and OpenAI embeddings.
Includes negation awareness, context compatibility, and clean terminal output.
"""

import os
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate

# --- Configuration ---
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
FAISS_DIR = "faiss_index"

# --- Load FAISS Index ---
index = FAISS.load_local(
    FAISS_DIR,
    embeddings=OpenAIEmbeddings(openai_api_key=OPENAI_API_KEY),
    allow_dangerous_deserialization=True  # safe for your own file
)

# --- Retriever ---
retriever = index.as_retriever(search_kwargs={"k": 8})

# --- Negation-aware system prompt ---
prompt_template = """
You are a careful and factual assistant that answers questions based on a legal or procedural manual.

IMPORTANT:
- Pay close attention to negations (e.g., "non-consensual" ≠ "consensual").
- Never reverse the meaning of phrases that include "non-", "not", "without", or similar negations.
- Base all answers only on the information in the context provided.
- If the document does not contain enough detail, state that clearly.
- Do not speculate or add extra information.

Context:
{context}

Question:
{question}

Answer:
"""

prompt = PromptTemplate(
    input_variables=["context", "question"],
    template=prompt_template
)

# --- LLM setup (long context, deterministic) ---
llm = ChatOpenAI(
    openai_api_key=OPENAI_API_KEY,
    model="gpt-4-turbo",  # long context model
    temperature=0
)

# --- Build RetrievalQA chain ---
qa = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=retriever,
    chain_type="stuff",
    chain_type_kwargs={"prompt": prompt},
    return_source_documents=True
)

def ask_question(query: str):
    """Ask a question and get answer with source pages."""
##    print(f"\n❓ Question: {query}\n")

    # ✅ Use invoke instead of deprecated __call__
    result = qa.invoke({"query": query})

    answer = result["result"]
    source_docs = result["source_documents"]

    pages = [doc.metadata.get("source", "unknown") for doc in source_docs]

    print(f"💬 Answer:\n {answer}\n")
    print(f"📄 Source pages: {', '.join(pages)}\n")
    print(
        "⚠️ Disclaimer: This answer is based only on the sections of the manual retrieved by the system.\n"
        "It may not represent the full context or meaning of the original document.\n"
    )


if __name__ == "__main__":
    print("Interactive Q&A (type 'exit' to quit)\n")
    while True:
        user_query = input("❓Your question: ").strip()
        if user_query.lower() in ["exit", "quit"]:
            break
        ask_question(user_query)
