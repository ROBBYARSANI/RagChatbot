from src.loader import load_pdf
from src.chunking import split_documents
from src.embedding import get_embeddings
from src.retriever import create_vectorstore


def main():

    print("Load PDF...")

    docs = load_pdf(
        "data/dokumen.pdf"
    )

    print("Chunking...")

    chunks = split_documents(
        docs
    )

    print(
        f"Jumlah chunk: {len(chunks)}"
    )

    print("Load embedding model...")

    embeddings = get_embeddings()

    print("Membuat vector database...")

    create_vectorstore(
        chunks,
        embeddings
    )

    print(
        "Index berhasil dibuat"
    )


if __name__ == "__main__":
    main()