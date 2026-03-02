# 🤖 DeepAgent

> **I built this to understand how AI agents really work — from the ReAct loop concept to a working LangChain agent.**

Part of my **Deep Series** where I build every AI system from the ground up before using any framework.

---

## 📌 What Is This Project?

Most people jump straight into LangChain and use agents without understanding what is happening underneath. I took a different approach:

1. **First I studied the ReAct loop manually** — understood every piece before touching a framework
2. **Then I built the agent with LangChain** — now I understand every abstraction

---

## 🧠 What Is a ReAct Agent?

ReAct = **Reason + Act**

Every AI agent follows this loop:

```
Thought     → LLM thinks about what to do next
Action      → LLM picks a tool and provides input
Observation → Tool runs and returns result to LLM
... repeat until LLM has the final answer ...
Final Answer → LLM responds to the user
```

Example:
```
Question: What is 25 * 48 + 150?

Thought: I need to calculate this
Action: calculator
Action Input: 25 * 48 + 150
Observation: 1350

Thought: I have the answer
Final Answer: The result is 1350
```

---

## 📁 Project Structure

```
DeepAgent/
├── langchain_agent/
│   └── langchain_agent.py   ← ReAct agent built with LangChain
├── tools/                   ← Custom tools (coming soon)
├── docs/                    ← Documents for testing
├── requirements.txt
└── README.md
```

---

## 🔧 What I Built

### LangChain ReAct Agent (`langchain_agent/langchain_agent.py`)

| Component | What It Does |
|---|---|
| `@tool` decorator | Registers functions as agent tools |
| `hub.pull("hwchase17/react")` | Pulls the ReAct prompt automatically |
| `create_react_agent` | Combines LLM + tools + prompt |
| `AgentExecutor` | Runs the full ReAct loop |
| `handle_parsing_errors=True` | Catches format errors automatically |

**Tools:**
- `calculator` — evaluates math expressions
- `get_weather` — returns weather for major cities
- `word_counter` — counts words and characters in text
- `wikipedia` — real Wikipedia search

---

## 📊 Test Results

| Test | Result | Notes |
|---|---|---|
| Math calculation | ✅ Correct | One step, clean |
| Single city weather | ✅ Correct | One step |
| Two cities weather | ✅ Both answered | Multi-step tool calling |
| Word count | ✅ Correct | 9 words |
| Unknown city (Kot Adu) | ✅ Honest answer | Did not hallucinate |
| Wikipedia search | ✅ Works | Real search result |

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- [Ollama](https://ollama.ai) installed and running
- `mistral` model: `ollama pull mistral`

### Installation

```bash
git clone https://github.com/nadeem123-ai/DeepAgent.git
cd DeepAgent
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
pip install -r requirements.txt
```

### Run the Agent
```bash
python langchain_agent/langchain_agent.py
```

---

## 🛠️ Tech Stack

| Tool | Version | Purpose |
|---|---|---|
| Python | 3.10+ | Core language |
| Ollama + Mistral | Latest | Local LLM |
| LangChain | 0.3.25 | Agent framework |
| LangChain Community | 0.3.24 | Wikipedia tool |
| LangChain Core | 0.3.59 | Core abstractions |

---

## 💡 Key Lessons Learned

```
1. The system prompt format is everything
   → Agents need strict output format to be parsed correctly

2. Tool docstrings are the tool descriptions
   → LangChain reads them automatically — write them clearly

3. handle_parsing_errors=True is important for local LLMs
   → Mistral sometimes skips Final Answer — this catches it

4. Local LLMs need more guidance than GPT-4
   → More explicit instructions = more reliable output

5. AgentExecutor handles what would take 60+ lines manually
   → Now I understand why every abstraction exists
```

---

## 🗺️ My Deep Series

| Project | Description | Status |
|---|---|---|
| [DeepRAG](https://github.com/nadeem123-ai/DeepRAG) | RAG from scratch | ✅ Done |
| [MemoryRAG](https://github.com/nadeem123-ai/MemoryRAG) | RAG with memory | ✅ Done |
| [MemoryRAG-LlamaIndex](https://github.com/nadeem123-ai/MemoryRAG-LlamaIndex) | Multi-PDF RAG | ✅ Done |
| [AdvancedRAG-LlamaIndex](https://github.com/nadeem123-ai/AdvancedRAG-LlamaIndex) | Production RAG | ✅ Done |
| **DeepAgent** | AI Agent with LangChain | 🔨 Building |
| LangGraph Agent | Graph-based agents | 📋 Next |
| Agentic RAG | RAG + Agents | 📋 Planned |
| Multi-Agent System | CrewAI + LangGraph | 📋 Planned |
| Production API | FastAPI + Docker | 📋 Planned |

---

## 👤 Author

**Muhammad Nadeem**
- GitHub: [@nadeem123-ai](https://github.com/nadeem123-ai)
- LinkedIn: [linkedin.com/in/muhammad-nadeem](https://linkedin.com/in/muhammad-nadeem)

---

## ⭐ If this helped you understand how agents work, give it a star!