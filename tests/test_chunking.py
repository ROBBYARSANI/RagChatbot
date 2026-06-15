from src.loader import load_pdf
from src.chunking import split_documents


def test_chunking():

    docs = load_pdf(
        "data/dokumen.pdf"
    )

    chunks = split_documents(
        docs
    )

    assert len(chunks) > 0