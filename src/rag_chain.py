from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="llama3.2:3b"
)


def ask_question(question, retriever):

    docs = retriever.invoke(question)

    print("\n===== RETRIEVED DOCS =====")

    for i, doc in enumerate(docs):

        print(f"\nDOC {i+1}")
        print(
            "PAGE:",
            doc.metadata.get("page", 0) + 1
        )

        print(
            doc.page_content[:500]
        )

    context = "\n".join(
        [doc.page_content for doc in docs]
    )

    prompt = f"""
    Anda adalah asisten AI yang menjawab berdasarkan dokumen.

    ATURAN:
    1. Gunakan hanya informasi dari konteks.
    2. Jika informasi tidak tersedia, jawab:
       "Informasi tidak ditemukan pada dokumen."
    3. Berikan jawaban yang jelas dan ringkas.
    4. Jika memungkinkan, jelaskan dengan bahasa sederhana.
    KONTEKS:
    {context}

    PERTANYAAN:
    {question}

    JAWABAN:
    """

    response = llm.invoke(prompt)

    return response.content, docs