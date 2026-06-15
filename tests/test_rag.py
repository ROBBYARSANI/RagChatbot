from src.embedding import get_embeddings
from src.retriever import load_vectorstore
from src.rag_chain import ask_question


def test_rag():

    embeddings = get_embeddings()

    db = load_vectorstore(
        embeddings
    )

    retriever = db.as_retriever(
        search_kwargs={"k": 3}
    )

    answer, docs = ask_question(
        "Apa tujuan penelitian ini?",
        retriever
    )

    assert answer is not None
    assert len(answer) > 0