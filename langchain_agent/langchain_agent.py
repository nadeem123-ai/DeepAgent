# ============================================================================
# langchain_agent.py  —  Refactored
# I moved all tools into the tools/ folder
# This file now only handles agent setup and running
#
# Structure:
#   tools/calculator.py    → calculator tool
#   tools/weather.py       → get_weather tool
#   tools/word_counter.py  → word_counter tool
#   tools/search.py        → wikipedia + tavily tools
#   tools/__init__.py      → exports all_tools list
#   langchain_agent.py     → agent setup + run (this file)
# ============================================================================

import sys
import os

# I add the project root to Python path so it can find the tools/ folder
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT_DIR)

from dotenv import load_dotenv
load_dotenv(os.path.join(ROOT_DIR, ".env"))

from langchain_ollama import ChatOllama
from langchain.agents import AgentExecutor, create_react_agent
from langchain import hub
from langchain_core.prompts import PromptTemplate

# I import all tools from the tools package
from tools import all_tools


# ── Step 1: Connect to Ollama ─────────────────────────────────────────────────
llm = ChatOllama(model="mistral", temperature=0)


# ── Step 2: Pull ReAct prompt ─────────────────────────────────────────────────
# I add a strong reminder for mistral to stop calling tools once it has the answer
# Mistral tends to keep calling tools even when it already has enough information
prompt = hub.pull("hwchase17/react")
template = prompt.template + """
IMPORTANT RULES I must follow:
- Always end with 'Final Answer:' when I know the answer
- Never leave a Thought without Action or Final Answer
- If I already have enough information from a tool result — STOP calling tools immediately and give Final Answer
- Do NOT try to extract specific fields from tool results — just use what was returned
- One tool call is usually enough — give Final Answer after getting the observation
"""
prompt = PromptTemplate.from_template(template)


# ── Step 3: Create agent ──────────────────────────────────────────────────────
agent = create_react_agent(
    llm=llm,
    tools=all_tools,
    prompt=prompt,
)


# ── Step 4: Wrap in AgentExecutor ─────────────────────────────────────────────
agent_executor = AgentExecutor(
    agent=agent,
    tools=all_tools,
    verbose=True,
    max_iterations=6,
    handle_parsing_errors=True,
)


# ── Step 5: Helper to ask questions ───────────────────────────────────────────
def ask(question: str) -> str:
    print(f"\n{'='*60}")
    print(f"Question: {question}")
    print(f"{'='*60}")
    try:
        result = agent_executor.invoke({"input": question})
        answer = result["output"]
        print(f"\n✅ FINAL ANSWER: {answer}")
        return answer
    except Exception as e:
        print(f"❌ Error: {e}")
        return str(e)


# ── Run ───────────────────────────────────────────────────────────────────────
if __name__ == "__main__":

    print("=" * 60)
    print("MY LANGCHAIN REACT AGENT")
    print("LangChain 0.3.25 + Ollama mistral + Tavily")
    print("=" * 60)

    print("\nINTERACTIVE MODE — type exit to quit")
    print("Try: latest AI news, who won PSL 2025, weather in Lahore")
    print("="*60)

    while True:
        question = input("\nYou: ").strip()
        if question.lower() in {"exit", "quit", "q"}:
            print("Goodbye!")
            break
        if not question:
            continue
        ask(question)