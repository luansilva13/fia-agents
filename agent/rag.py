import os

from dotenv import load_dotenv

from langchain_community.document_loaders import (
    PyPDFLoader
)

from langchain.text_splitter import (
    RecursiveCharacterTextSplitter
)

from langchain_community.vectorstores import (
    FAISS
)

from langchain_ollama import (
    OllamaEmbeddings
)

load_dotenv()


EMBED_MODEL = os.getenv(
    "EMBED_MODEL",
    "nomic-embed-text"
)


VECTORSTORE_DIR = "vectorstore"


def create_vectorstore(pdf_path):

    print("📄 Carregando PDF...")

    loader = PyPDFLoader(pdf_path)

    docs = loader.load()

    print(
        f"✅ {len(docs)} páginas carregadas."
    )

    print("✂️ Dividindo documentos...")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=20
    )

    splits = splitter.split_documents(docs)

    print(
        f"✅ {len(splits)} chunks criados."
    )

    print(
        f"🧠 Carregando embeddings: {EMBED_MODEL}"
    )

    embeddings = OllamaEmbeddings(
        model=EMBED_MODEL
    )

    print("📦 Criando índice FAISS...")

    vectorstore = FAISS.from_documents(
        splits,
        embeddings
    )

    vectorstore.save_local(
        VECTORSTORE_DIR
    )

    print(
        "✅ Vectorstore salva."
    )


def load_vectorstore():

    if not os.path.exists(VECTORSTORE_DIR):

        raise Exception(
            "❌ Vectorstore não encontrada.\n"
            "Execute:\n"
            "python -m scripts.build_vectorstore"
        )

    embeddings = OllamaEmbeddings(
        model=EMBED_MODEL
    )

    vectorstore = FAISS.load_local(
        VECTORSTORE_DIR,
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vectorstore