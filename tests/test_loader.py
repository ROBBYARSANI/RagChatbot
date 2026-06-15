from src.loader import load_pdf


def test_loader():

    docs = load_pdf(
        "data/dokumen.pdf"
    )

    assert len(docs) > 0