# 🤖 Agent Lab — Assistente Especializado com LLMs Open Source

Laboratório experimental para ensino de agentes inteligentes utilizando modelos open source, memória conversacional, ferramentas externas e RAG (Retrieval-Augmented Generation).

Este projeto foi desenvolvido para aulas práticas sobre:

- Inteligência Artificial Generativa
- Large Language Models (LLMs)
- Agentes Inteligentes
- Engenharia de Prompt
- Sistemas Conversacionais
- RAG
- Ferramentas externas para agentes

---

# 🎯 Objetivos do Laboratório

Ao final da prática, os alunos deverão ser capazes de:

- Criar um assistente especializado
- Utilizar LLMs open source localmente
- Implementar memória conversacional
- Integrar ferramentas externas
- Criar um pipeline RAG
- Utilizar embeddings e busca vetorial
- Desenvolver interfaces conversacionais
- Avaliar comportamento de agentes

---

# 🧠 Conceitos Explorados

## O que os alunos irão aprender

### Fundamentos

- O que é um agente inteligente
- Diferença entre chatbot e agente
- LLMs open source
- Engenharia de prompt

### Memória

- Histórico conversacional
- Contexto persistente
- Janela de contexto

### Ferramentas

- Busca web
- Calculadora
- Integração externa

### RAG

- Embeddings
- Chunking
- Vetorização
- Similaridade semântica

### Avaliação

- Hallucination
- Precisão
- Robustez
- Especialização

---

# 🏗️ Arquitetura do Sistema

```text
                    ┌─────────────────────┐
                    │      Usuário        │
                    └─────────┬───────────┘
                              │
                              ▼
                    ┌─────────────────────┐
                    │     Streamlit UI    │
                    └─────────┬───────────┘
                              │
                              ▼
                    ┌─────────────────────┐
                    │        Agente       │
                    └─────────┬───────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        ▼                     ▼                     ▼
┌───────────────┐   ┌─────────────────┐   ┌────────────────┐
│   Memória     │   │ Ferramentas     │   │ Base Vetorial  │
│ Conversacional│   │ Externas        │   │ (RAG)          │
└───────────────┘   └─────────────────┘   └────────────────┘
```

---

# 🧰 Stack Tecnológica

| Componente | Tecnologia |
|---|---|
| Interface | Streamlit |
| Framework de Agentes | LangChain |
| LLM Local | Ollama |
| Modelos | Llama 3 / Mistral / Qwen |
| Vetorização | Sentence Transformers |
| Banco Vetorial | FAISS |
| Busca Web | DuckDuckGo |
| PDFs | PyPDF |
| Containerização | Docker |

---

# 📁 Estrutura do Projeto

```text
agent_lab/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .env.example
├── README.md
│
├── prompts/
│   └── system_prompt.txt
│
├── data/
│   └── documentos.pdf
│
├── vectorstore/
│
├── agent/
│   ├── __init__.py
│   ├── llm.py
│   ├── memory.py
│   ├── tools.py
│   └── rag.py
│
└── scripts/
    └── build_vectorstore.py
```

---

# ⚙️ Pré-requisitos

Antes de iniciar, certifique-se de possuir:

- Python 3.11+
- Docker (opcional)
- Ollama instalado
- Git

---

# 🚀 Instalação

## 1. Clonar Repositório

```bash
git clone https://github.com/luansilva13/fia-agents.git

cd agent_lab
```

---

## 2. Criar Ambiente Virtual

### Linux / Mac

```bash
python -m venv venv

source venv/bin/activate
```

### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

---

## 3. Instalar Dependências

```bash
pip install -r requirements.txt
```

---

# 🦙 Instalação do Ollama

## Linux / Mac

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

## Windows

Download:

https://ollama.com

---

# 📦 Download dos Modelos

## Llama 3


```bash
ollama pull llama3
```

# INSTALE O MODELO OPEN SOURCE PARA GERAÇÃO DOS EMBEDDINGS

```bash
ollama pull nomic-embed-text
```

## Mistral

```bash
ollama pull mistral
```
## Phi

```bash
ollama pull phi3
```


## Qwen

```bash
ollama pull qwen
```

---

# 🔥 Configuração do Ambiente

## Criar arquivo `.env`

```bash
cp .env.example .env
```

---

# 📄 Arquivo `.env`

```env
OLLAMA_BASE_URL=http://localhost:11434
EMBED_MODEL=nomic-embed-text
MODEL_NAME=llama3
```

---

# 📚 Inserindo PDFs

Coloque os documentos utilizados no RAG em:

```text
data/
```

Exemplo:

```text
data/documentos.pdf
```

---

# 🧠 Criando a Base Vetorial

Execute:

```bash
python scripts/build_vectorstore.py
```

O sistema irá:

- Ler o PDF
- Dividir em chunks
- Gerar embeddings
- Criar índice vetorial FAISS

---

# ▶️ Executando o Projeto

```bash
streamlit run app.py
```

Acesse:

```text
http://localhost:8501
```

---

# 🐳 Execução com Docker

## Build

```bash
docker compose build
```

## Inicializar

```bash
docker compose up
```

---

# 🧪 Experimentos Sugeridos

## Experimento 1 — Engenharia de Prompt

Modificar:

```text
prompts/system_prompt.txt
```

Testar:

- tutor acadêmico
- advogado
- médico
- pesquisador
- RH

---

## Experimento 2 — Comparação de Modelos

Trocar no `.env`:

```env
MODEL_NAME=mistral
```

Comparar:

| Modelo | Característica |
|---|---|
| Llama3 | Equilibrado |
| Mistral | Mais rápido |
| Qwen | Melhor raciocínio |
| Phi | Leve |

---

## Experimento 3 — Hallucination

Perguntas fora do domínio:

```text
Quem venceu a Copa de 1958?
```

Analisar:

- segurança
- robustez
- comportamento

---

## Experimento 4 — RAG vs Sem RAG

Comparar respostas:

- sem documentos
- com documentos

---

## Experimento 5 — Ferramentas

Adicionar novas tools:

- SQL
- APIs
- OCR
- calculadora
- busca web

---

# 🛠️ Explicação dos Arquivos

## app.py

Interface principal do sistema.

Responsável por:

- interface Streamlit
- chat
- chamadas ao agente
- exibição das respostas

---

## agent/llm.py

Inicializa o modelo LLM.

Responsável por:

- conexão com Ollama
- configuração do modelo
- temperatura

---

## agent/memory.py

Gerencia memória conversacional.

Responsável por:

- histórico
- contexto
- persistência temporária

---

## agent/tools.py

Ferramentas externas do agente.

Exemplos:

- busca web
- calculadora

---

## agent/rag.py

Pipeline RAG.

Responsável por:

- leitura de PDFs
- chunking
- embeddings
- vetorização
- recuperação semântica

---

# 📌 Fluxo Completo do Sistema

```text
Usuário faz pergunta
        ↓
Sistema consulta RAG
        ↓
Sistema utiliza ferramentas
        ↓
Prompt é montado
        ↓
LLM gera resposta
        ↓
Resposta é exibida
```

---

# 🧪 Avaliação do Laboratório

| Critério | Peso |
|---|---|
| Funcionamento | 30% |
| Uso de RAG | 20% |
| Ferramentas | 15% |
| Especialização | 15% |
| Interface | 10% |
| Relatório | 10% |

---

# 📊 Sugestão de Relatório

Cada grupo deve entregar:

## 1. Tema do agente

Exemplo:

```text
Tutor de Machine Learning
```

---

## 2. Arquitetura utilizada

Descrever:

- modelo
- memória
- ferramentas
- RAG

---

## 3. Experimentos realizados

Exemplos:

- troca de prompts
- troca de modelos
- hallucination
- comparação RAG

---

## 4. Resultados

- pontos fortes
- limitações
- dificuldades

---

# 🔒 Limitações do Projeto

Este laboratório possui limitações intencionais para fins educacionais:

- memória não persistente
- sem autenticação
- sem banco de dados
- sem observabilidade
- sem controle avançado de agentes

---

# 🚀 Possíveis Extensões

## Agentes Avançados

Adicionar:

- Tool Calling
- ReAct
- Planejamento
- Multiagentes

---

## Multimodalidade

Adicionar:

- imagens
- OCR
- áudio
- vídeo

---

## Persistência

Adicionar:

- PostgreSQL
- Redis
- ChromaDB

---

## Observabilidade

Adicionar:

- LangSmith
- OpenTelemetry
- logs estruturados

---

# 🧠 Discussões Acadêmicas

Este laboratório permite explorar:

- Engenharia de Prompt
- IA Generativa
- Agentes Inteligentes
- RAG
- Segurança de LLMs
- Hallucination
- Ferramentas externas
- Memória conversacional
- Sistemas autônomos

---

# 🎓 Sugestões de Temas

| Tema | Especialização |
|---|---|
| Medicina | Hipóteses clínicas |
| Educação | Tutor inteligente |
| Jurídico | Contratos |
| RH | Currículos |
| Pesquisa | Revisão bibliográfica |
| Segurança | Logs e SIEM |
| Finanças | Explicações financeiras |

---

# 📖 Referências Recomendadas

## Frameworks

- LangChain
- LlamaIndex
- Haystack

---

## Modelos

- Llama 3
- Mistral
- Qwen
- Phi

---

## Bancos Vetoriais

- FAISS
- ChromaDB
- Milvus

---

# 👨‍🏫 Sugestão de Aula

| Tempo | Atividade |
|---|---|
| 20 min | Introdução teórica |
| 20 min | Demonstração |
| 60 min | Implementação |
| 20 min | Experimentos |
| 20 min | Apresentação |

---

# ✅ Resultado Esperado

Ao final do laboratório os alunos terão construído:

- um agente funcional
- um pipeline RAG
- integração com ferramentas
- interface conversacional
- execução local com LLM open source

Além disso, terão compreendido os fundamentos arquiteturais utilizados em sistemas modernos de IA generativa e agentes inteligentes.

---

# 📜 Licença

Projeto educacional para fins acadêmicos.