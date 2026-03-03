# 🤖 DeepAgent

> **I built this to understand how AI agents really work — from the ReAct loop concept to a working LangChain agent with real-time web search.**

Part of my **Deep Series** where I build every AI system from the ground up before using any framework.

---

## 📌 What Is This Project?

Most people jump straight into LangChain and use agents without understanding what is happening underneath. I took a different approach:

1. **First I studied the ReAct loop manually** — understood every piece before touching a framework
2. **Then I built the agent with LangChain** — now I understand every abstraction
3. **Then I added real tools** — Wikipedia + Tavily real-time web search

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
│   └── langchain_agent.py   ← agent setup + run
├── tools/
│   ├── __init__.py          ← exports all_tools list
│   ├── calculator.py        ← math tool
│   ├── weather.py           ← weather tool
│   ├── word_counter.py      ← word count tool
│   └── search.py            ← Wikipedia + Tavily
├── docs/                    ← documents for testing
├── .env                     ← API keys (not committed)
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 🔧 What I Built

### LangChain ReAct Agent

| Component | What It Does |
|---|---|
| `@tool` decorator | Registers functions as agent tools |
| `hub.pull("hwchase17/react")` | Pulls the ReAct prompt automatically |
| `create_react_agent` | Combines LLM + tools + prompt |
| `AgentExecutor` | Runs the full ReAct loop |
| `handle_parsing_errors=True` | Catches format errors automatically |
| `sys.path` fix | Allows clean import from tools/ folder |

### Tools

| Tool | Type | Description |
|---|---|---|
| `calculator` | Custom | Evaluates math expressions |
| `get_weather` | Custom | Returns weather for major cities |
| `word_counter` | Custom | Counts words and characters |
| `wikipedia` | Real API | Searches Wikipedia knowledge base |
| `tavily` | Real API | Real-time web search |

---

## 📊 Test Results

| Test | Result | Notes |
|---|---|---|
| Math calculation | ✅ Correct | One step, clean |
| Single city weather | ✅ Correct | One step |
| Two cities weather | ✅ Both answered | Multi-step tool calling |
| Word count | ✅ Correct | 9 words |
| Unknown city (Kot Adu) | ✅ Honest answer | Did not hallucinate |
| Wikipedia — Allama Iqbal | ✅ Works | Clean answer in 1 step |
| Tavily — Muhammad Nadeem | ✅ Works | Found real website + LinkedIn |

---

## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- [Ollama](https://ollama.ai) installed and running
- `mistral` model: `ollama pull mistral`
- Tavily API key from [app.tavily.com](https://app.tavily.com)

### Installation

```bash
git clone https://github.com/nadeem123-ai/DeepAgent.git
cd DeepAgent
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
pip install -r requirements.txt
```

### Setup `.env` file
```
TAVILY_API_KEY=your_tavily_api_key_here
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
| LangChain Community | 0.3.24 | Wikipedia + Tavily tools |
| LangChain Core | 0.3.59 | Core abstractions |
| Tavily | Latest | Real-time web search |
| Wikipedia API | Latest | Knowledge base search |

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

6. Separate tools into their own files
   → Adding a new tool = create one file + update __init__.py

7. Always load .env before tool initialization
   → Tavily needs the API key at import time, not at call time
```

---

## 🗺️ My Deep Series

| Project | Description | Status |
|---|---|---|
| [DeepRAG](https://github.com/nadeem123-ai/DeepRAG) | RAG from scratch | ✅ Done |
| [MemoryRAG](https://github.com/nadeem123-ai/MemoryRAG) | RAG with memory | ✅ Done |
| [MemoryRAG-LlamaIndex](https://github.com/nadeem123-ai/MemoryRAG-LlamaIndex) | Multi-PDF RAG | ✅ Done |
| [AdvancedRAG-LlamaIndex](https://github.com/nadeem123-ai/AdvancedRAG-LlamaIndex) | Production RAG | ✅ Done |
| **DeepAgent** | AI Agent with LangChain + Tavily | ✅ Done |

---

## 👤 Author

**Muhammad Nadeem**
- GitHub: [@nadeem123-ai](https://github.com/nadeem123-ai)
- LinkedIn: [muhammad-nadeem](https://www.linkedin.com/in/muhammad-nadeem-a6912325b)

---

## ⭐ If this helped you understand how agents work, give it a star!