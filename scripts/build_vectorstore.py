import sys
import os
import shutil

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".."
        )
    )
)

from agent.rag import create_vectorstore


PDF_PATH = "data/documento.pdf"

VECTORSTORE_DIR = "vectorstore"


def main():

    print("\n🧠 Criando vectorstore...\n")

    if not os.path.exists(PDF_PATH):

        raise FileNotFoundError(
            f"PDF não encontrado: {PDF_PATH}"
        )

    if os.path.exists(VECTORSTORE_DIR):

        print(
            "⚠️ Vectorstore antiga encontrada."
        )

        print(
            "🗑️ Removendo índice antigo..."
        )

        shutil.rmtree(VECTORSTORE_DIR)

    create_vectorstore(PDF_PATH)

    print(
        "\n✅ Vectorstore criada com sucesso.\n"
    )


if __name__ == "__main__":

    main()