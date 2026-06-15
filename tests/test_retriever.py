from src.loader import load_pdf
from src.chunking import split_documents
from src.embedding import get_embeddings


def test_retriever():

    docs = load_pdf(
        "data/dokumen.pdf"
    )

    chunks = split_documents(
        docs[:5]
    )

    embeddings = get_embeddings()

    vector = embeddings.embed_query(
        chunks[0].page_content
    )

    assert len(vector) > 0