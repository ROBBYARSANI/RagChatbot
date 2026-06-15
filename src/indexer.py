from src.loader import load_pdf
from src.chunking import split_documents
from src.embedding import get_embeddings
from src.retriever import create_vectorstore


def build_index(pdf_path):

    docs = load_pdf(
        pdf_path
    )

    chunks = split_documents(
        docs
    )

    embeddings = get_embeddings()

    create_vectorstore(
        chunks,
        embeddings
    )

    return {
        "pages": len(docs),
        "chunks": len(chunks)
    }