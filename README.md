# Desafio MBA Engenharia de Software com IA - Full Cycle

## Ingestão e Busca Semântica com LangChain e Postgres

Sistema de RAG (Retrieval-Augmented Generation) que ingere um PDF e permite consultas via CLI usando busca semântica com pgVector.

## Pré-requisitos

- Python 3.10+
- Docker & Docker Compose
- API Key da OpenAI

## Configuração

1. Copie o arquivo de variáveis de ambiente e configure sua API Key:

```bash
cp .env.example .env
```

Edite o `.env` e preencha a variável `OPENAI_API_KEY` com sua chave da API da OpenAI.

2. Crie e ative o ambiente virtual:

```bash
python3 -m venv venv
source venv/bin/activate
```

3. Instale as dependências:

```bash
pip install -r requirements.txt
```

## Execução

1. Suba o banco de dados:

```bash
docker compose up -d
```

2. Execute a ingestão do PDF:

```bash
python src/ingest.py
```

3. Rode o chat:

```bash
python src/chat.py
```

## Exemplo de uso

```
Faça sua pergunta:

PERGUNTA: Qual o faturamento da Empresa SuperTechIABrazil?
RESPOSTA: O faturamento foi de R$ 10.000.000,00.

PERGUNTA: Qual é a capital da França?
RESPOSTA: Não tenho informações necessárias para responder sua pergunta.
```

## Tecnologias

- Python
- LangChain
- PostgreSQL + pgVector
- OpenAI (embeddings: text-embedding-3-small / LLM: gpt-5-nano)
- Docker & Docker Compose
