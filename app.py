import streamlit as st

from agent.llm import load_llm

from agent.tools import (
    web_search,
    calculadora
)

from agent.rag import (
    load_vectorstore
)


llm = load_llm()

vectorstore = load_vectorstore()

retriever = vectorstore.as_retriever(search_kwargs={"k": 2})

SYSTEM_PROMPT = open(
    "prompts/system_prompt.txt",
    encoding="utf-8"
).read()


st.set_page_config(
    page_title="Assistente Especializado",
    page_icon="🤖",
    layout="wide"
)

st.title(
    "🤖 Assistente Especializado"
)

st.markdown(
    """
    Laboratório experimental com:
    - LLM open source
    - memória conversacional
    - ferramentas externas
    - RAG
    """
)

if "messages" not in st.session_state:

    st.session_state.messages = []


for msg in st.session_state.messages:

    with st.chat_message(
        msg["role"]
    ):

        st.markdown(
            msg["content"]
        )


user_input = st.chat_input(
    "Digite sua pergunta"
)

if user_input:

    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):

        st.markdown(user_input)

    with st.spinner(
        "Pensando..."
    ):

        docs = retriever.invoke(
            user_input
        )

        contexto_rag = "\n".join(
            [
                d.page_content
                for d in docs
            ]
        )

        contexto_web = web_search(
            user_input
        )

        historico = "\n".join([
            f"{m['role']}: {m['content']}"
            for m in st.session_state.messages[-4:]
        ])

        prompt = f"""
        {SYSTEM_PROMPT}

        Histórico:
        {historico}

        Contexto RAG:
        {contexto_rag}

        Busca Web:
        {contexto_web}

        Pergunta:
        {user_input}
        """

        response = llm.invoke(
            prompt
        )

        resposta = response.content

    st.session_state.messages.append({
        "role": "assistant",
        "content": resposta
    })

    with st.chat_message(
        "assistant"
    ):

        st.markdown(
            resposta
        )