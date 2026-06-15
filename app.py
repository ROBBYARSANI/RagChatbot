import os
import streamlit as st

from src.embedding import get_embeddings
from src.retriever import load_vectorstore
from src.rag_chain import ask_question
from src.indexer import build_index


# ============================================================
# KONFIGURASI HALAMAN
# ============================================================

st.set_page_config(
    page_title="AI Document Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Document Assistant")

st.write(
    "Chat dengan dokumen PDF menggunakan RAG + Ollama + FAISS"
)


# ============================================================
# SIDEBAR
# ============================================================

st.sidebar.header("📄 Upload PDF")

uploaded_file = st.sidebar.file_uploader(
    "Pilih file PDF",
    type=["pdf"]
)

if uploaded_file:

    save_path = os.path.join(
        "data",
        uploaded_file.name
    )

    with open(
        save_path,
        "wb"
    ) as f:

        f.write(
            uploaded_file.getbuffer()
        )

    st.sidebar.success(
        "PDF berhasil diupload"
    )

    if st.sidebar.button(
        "🚀 Build Index"
    ):

        with st.spinner(
            "Membuat vector database..."
        ):

            info = build_index(
                save_path
            )

        st.sidebar.success(
            "Index berhasil dibuat"
        )

        st.sidebar.write(
            f"📄 Jumlah halaman: {info['pages']}"
        )

        st.sidebar.write(
            f"🧩 Jumlah chunk: {info['chunks']}"
        )

        st.cache_resource.clear()

        st.rerun()


st.sidebar.divider()

st.sidebar.subheader(
    "ℹ️ Informasi Sistem"
)

st.sidebar.write(
    "LLM: llama3.2:3b"
)

st.sidebar.write(
    "Embedding: nomic-embed-text"
)

st.sidebar.write(
    "Vector Database: FAISS"
)

if st.sidebar.button(
    "🗑 Hapus Chat"
):

    st.session_state.messages = []

    st.rerun()


# ============================================================
# CHAT HISTORY
# ============================================================

if "messages" not in st.session_state:

    st.session_state.messages = []


# ============================================================
# LOAD RETRIEVER
# ============================================================

@st.cache_resource
def load_components():

    embeddings = get_embeddings()

    db = load_vectorstore(
        embeddings
    )

    retriever = db.as_retriever(
        search_kwargs={
            "k": 5
        }
    )

    return retriever


try:

    retriever = load_components()

except Exception:

    retriever = None

    st.warning(
        "Belum ada vector database. Upload PDF lalu klik Build Index."
    )


# ============================================================
# TAMPILKAN CHAT SEBELUMNYA
# ============================================================

for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):

        st.markdown(
            message["content"]
        )


# ============================================================
# INPUT USER
# ============================================================

prompt = st.chat_input(
    "Tanyakan sesuatu tentang dokumen..."
)


if prompt and retriever:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    with st.chat_message(
        "user"
    ):

        st.markdown(
            prompt
        )

    with st.spinner(
        "Mencari jawaban..."
    ):

        answer, docs = ask_question(
            prompt,
            retriever
        )

    with st.chat_message(
        "assistant"
    ):

        st.markdown(
            answer
        )

        st.divider()

        st.write(
            "📄 Sumber Referensi"
        )

        shown_pages = set()

        for doc in docs:

            page = (
                doc.metadata.get(
                    "page",
                    0
                ) + 1
            )

            if page in shown_pages:
                continue

            shown_pages.add(
                page
            )

            with st.expander(
                f"Halaman {page}"
            ):

                st.write(
                    doc.page_content[:500]
                )

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": answer
        }
    )