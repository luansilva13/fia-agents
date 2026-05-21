import os

from dotenv import load_dotenv

from langchain_ollama import ChatOllama

load_dotenv()


def load_llm():

    model_name = os.getenv(
        "MODEL_NAME",
        "mistral"
    )

    base_url = os.getenv(
        "OLLAMA_BASE_URL",
        "http://localhost:11434"
    )

    llm = ChatOllama(
        model=model_name,
        base_url=base_url,
        temperature=0.1,
        num_predict=128
    )

    return llm