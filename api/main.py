from fastapi import FastAPI
from pydantic import BaseModel
from src.llm.orchestrator import Orchestrator
from src.agent.agent import Agent
from src.agent.system_prompt import SYSTEMPROMPT
from src.config import  GEMINI_MODEL
from src.tools.registry import tool_list


app = FastAPI(title='ReAct agent',
              description='a Gemini-based agent with manual ReAct orchestration, tool execution, and structured tracing for multi-step reasoning tasks.')


class Input(BaseModel):
    query: str


@app.get('/')
def status():
    return {'status':'ok'}


@app.post('/answer')
def answer(input:Input):

    query = input.query
    ochestrator = Orchestrator(GEMINI_MODEL)
    agent = Agent(SYSTEMPROMPT, ochestrator)
    result = agent.run(query, tools=tool_list)
    return {'query':query,
            'answer':result['answer'],
            'steps':result['steps']}
