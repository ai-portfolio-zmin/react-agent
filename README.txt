Agentic AI System (Gemini, Manual ReAct)

Overview

This project implements an agentic AI system using Google Gemini with manual function calling and orchestration.

Instead of relying on frameworks like LangChain or LangGraph, the agent explicitly implements the ReAct loop (Reason → Act → Observe → Repeat), exposing the core mechanics of agent systems:

Tool selection and execution

Multi-step reasoning

Backend-controlled routing

Structured execution tracing

Full conversation history retention

The goal is to understand and build agent systems from first principles.


Key Capabilities

Manual tool orchestration (no auto function execution)

Multi-step reasoning loop

Tool-augmented responses

RAG + hybrid search integration

External API calls

Structured agent output

Full execution trace (steps + history)


Architecture
agent/
│
├── api/
│   └── main.py              # (Optional) FastAPI entrypoint
│
├── src/
│   ├── agent/
│   │   ├── agent.py         # Core agent loop (ReAct)
│   │   ├── orchestrator.py  # Gemini client wrapper
│   │   ├── prompt_builder.py
│   │   └── system_prompt.py
│   │
│   ├── tools/
│   │   ├── calculator.py
│   │   ├── hybrid_search.py
│   │   ├── rag_query.py
│   │   ├── external_info.py
│   │   ├── http_request.py
│   │   ├── registry.py
│   │   ├── schema_builder.py
│   │   └── util.py
│   │
│   └── config.py            # Model names, URLs, constants
│
├── .env
├── requirements.txt
└── README.md


Agent Execution Model (ReAct)

The agent operates using a manual ReAct-style loop:

User query is sent to Gemini.

Gemini may respond with:

A function call (tool request), or

A final text answer.

If a function call is detected:

The corresponding Python tool is executed.

The result is injected back into the conversation.

Gemini is called again with updated context.

Loop continues until no function call is produced.

This gives the model autonomy over what to do next, while execution remains controlled and observable.


Tools

The agent supports the following tools:

Calculator

Basic arithmetic operations.

RAG (rag_answer)

Queries a backend RAG service.

Corpus selection handled outside the LLM via keyword routing.

Hybrid Search

Calls a hybrid (keyword + vector) search service.

External API

Fetches Bitcoin price from CoinGecko.

Registry

Maps tool names → Python callables.

Used to safely dispatch tool calls.

Routing Strategy

Routing is intentionally simple and deterministic.

Corpus selection is handled by keyword matching:

Amazon-related terms → amzn

FastAPI / backend terms → fastapi

Default → fastapi

This avoids brittle LLM-driven routing and keeps control in Python.

Structured Output

The agent returns a structured result:

{
  "answer": "...",
  "steps": [
    {
    }
  ],
  "history": [
    {
    }
  ]
}

answer

Final natural language response from Gemini.

steps

A concise trace of each tool call (function name, arguments, result).

history

Full conversation history (model + tool responses), serialized for logging or APIs.

Design Principles

Manual function execution only

LLM decides actions, system executes

Minimal abstractions

Observability > magic

Framework-free by design


What This Is (and Isn’t)

This is:

A real agentic system (single-agent, tool-augmented)

A correct ReAct implementation

Production-style orchestration logic

This is not:

A long-horizon autonomous agent

AutoGPT-style self-planning system

Multi-agent coordinator

