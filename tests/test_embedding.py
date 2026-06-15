from src.embedding import get_embeddings


def test_embedding():

    embeddings = get_embeddings()

    vector = embeddings.embed_query(
        "Apa itu FFT?"
    )

    assert len(vector) > 0