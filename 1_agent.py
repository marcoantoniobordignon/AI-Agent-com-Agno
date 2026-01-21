from agno.agent import Agent
from agno.models.openai import OpenAIChat
from agno.db.sqlite import SqliteDb

from agno.tools.yfinance import YFinanceTools
from tools.mysql_tool import mysql_query

from fastapi import FastAPI
import uvicorn
from fastapi.middleware.cors import CORSMiddleware

from pydantic import BaseModel

import os
from dotenv import load_dotenv

load_dotenv()

# ===================== AGENT =====================

db = SqliteDb(db_file="tmp/data.db")

agent = Agent(
    name="Agente da OpenAI",
    model=OpenAIChat(
        id="gpt-4o-mini",
        api_key=os.getenv("OPENAI_API_KEY")
    ),
    reasoning=False,
    instructions=(
        "Você é um assistente de uma loja de roupas femininas modestas."
        "O usuário que fará uso de ti é o administrador da loja. "
        "Seja o mais direto, assertivo e breve possível nas suas buscas, "
        "especialmente quando você utilizar tools. Sempre retorne apenas dados essenciais, sem verbosidade. "
        "Os nomes das tabelas do banco de dados serao sempre no singular. Ex: produto, cliente, venda, etc."
    ),
    tools=[mysql_query],
    db=db,
    add_history_to_context=True,
    num_history_runs=1,
    debug_mode=True
    )

# ===================== FASTAPI =====================

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class Pergunta(BaseModel):
    pergunta: str

@app.post("/question")
def question(dados: Pergunta):
    return {"message": (agent.run(dados.pergunta)).content}

# ===================== SERVER =====================

if __name__ == "__main__":
    uvicorn.run(
        "1_agent:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )