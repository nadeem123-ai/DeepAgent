# ============================================================================
# langchain_agent.py
# I am building my first LangChain ReAct agent
# I already built the same agent from scratch so I understand what
# every LangChain abstraction is doing underneath
#
# What LangChain replaces from my scratch version:
#   TOOLS = {}              -> @tool decorator + tools list
#   TOOL_DESCRIPTIONS       -> LangChain reads docstrings automatically
#   SYSTEM_PROMPT           -> hub.pull("hwchase17/react")
#   parse_llm_output()      -> AgentExecutor parses automatically
#   run_agent() loop        -> AgentExecutor runs the loop automatically
#   messages history        -> AgentExecutor manages history automatically
# ============================================================================

from langchain_ollama import ChatOllama
from langchain.agents import AgentExecutor, create_react_agent
from langchain_core.tools import tool
from langchain import hub
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper


# ── Step 1: I connect to Ollama ───────────────────────────────────────────────
# temperature=0 means consistent output — important for structured agent format
llm = ChatOllama(model="mistral", temperature=0)


# ── Step 2: I define my tools with @tool decorator ───────────────────────────
# In scratch I wrote plain functions and registered them in TOOLS = {}
# Here I just add @tool — LangChain reads the docstring automatically
# and builds the tool description that gets sent to the LLM

@tool
def calculator(expression: str) -> str:
    """
    Use this tool to perform math calculations.
    Input must be a valid math expression only — no text, no explanation.
    Example input: 25 * 48 + 150
    Example input: 100 / 4
    """
    try:
        allowed = set("0123456789+-*/()., ")
        cleaned = "".join(c for c in expression if c in allowed).strip()
        if not cleaned:
            return "Error: no valid math expression found"
        result = eval(cleaned)
        return f"Result: {result}"
    except Exception as e:
        return f"Error: {e}"


@tool
def get_weather(city: str) -> str:
    """
    Use this tool to get the current weather for a city.
    Input must be just the city name — nothing else.
    Available cities: Lahore, Karachi, Islamabad, London, New York
    Example input: Lahore
    Example input: Karachi
    """
    weather_db = {
        "lahore":    "Sunny, 32 degrees C, humidity 45 percent",
        "karachi":   "Partly cloudy, 28 degrees C, humidity 70 percent",
        "islamabad": "Cloudy, 22 degrees C, humidity 60 percent",
        "london":    "Rainy, 12 degrees C, humidity 85 percent",
        "new york":  "Clear, 18 degrees C, humidity 50 percent",
    }
    city_clean = city.strip().strip('"').strip("'").lower()
    return weather_db.get(
        city_clean,
        f"No weather data for {city}. I only have data for: Lahore, Karachi, Islamabad, London, New York"
    )


@tool
def word_counter(text: str) -> str:
    """
    Use this tool to count the number of words and characters in a text.
    Input must be the full text you want to analyze.
    Example input: The quick brown fox jumps over the lazy dog
    """
    words = len(text.split())
    chars = len(text)
    return f"Words: {words}, Characters: {chars}"


# ── Step 3: I add Wikipedia as a real search tool ────────────────────────────
# In my scratch version all tools were fake dictionaries
# This is my first REAL tool — it actually searches Wikipedia
wikipedia = WikipediaQueryRun(
    api_wrapper=WikipediaAPIWrapper(
        top_k_results=1,
        doc_content_chars_max=500,
    ) # pyright: ignore[reportCallIssue]
)


# ── Step 4: I collect all tools in a list ────────────────────────────────────
# In scratch I did: TOOLS = {"calculator": calculator, ...}
# Here I just make a list — AgentExecutor builds the registry automatically
tools = [
    calculator,
    get_weather,
    word_counter,
    wikipedia,
]


# ── Step 5: I pull the ReAct prompt from LangChain Hub ───────────────────────
# In scratch I wrote SYSTEM_PROMPT manually — 40+ lines of careful formatting
# Here I pull a battle-tested prompt in one line
from langchain_core.prompts import PromptTemplate

prompt = hub.pull("hwchase17/react")

# I add a reminder for mistral to always write Final Answer
template = prompt.template + "\nIMPORTANT: Always end with 'Final Answer:' when you know the answer. Never leave a Thought without Action or Final Answer."
prompt = PromptTemplate.from_template(template)

# ── Step 6: I create the ReAct agent ─────────────────────────────────────────
# create_react_agent combines llm + tools + prompt into one agent object
agent = create_react_agent(
    llm=llm,
    tools=tools,
    prompt=prompt,
)


# ── Step 7: I wrap agent in AgentExecutor ────────────────────────────────────
# AgentExecutor IS the loop I wrote manually in scratch
# It handles: call LLM -> parse -> run tool -> add to history -> repeat
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    max_iterations=8,
    handle_parsing_errors=True,
)


# ── Step 8: Helper to ask questions ──────────────────────────────────────────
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


# ── Testing ───────────────────────────────────────────────────────────────────
if __name__ == "__main__":

    print("=" * 60)
    print("MY LANGCHAIN REACT AGENT")
    print("LangChain 0.3.25 + Ollama mistral")
    print("=" * 60)

    # Test 1: math
    ask("What is 25 multiplied by 48, then add 150 to the result?")
    input("\nPress Enter for next test...")

    # Test 2: single city
    ask("What is the weather like in Lahore right now?")
    input("\nPress Enter for next test...")

    # Test 3: two cities
    ask("What is the weather in Lahore and Karachi? Tell me both.")
    input("\nPress Enter for next test...")

    # Test 4: word count
    ask("How many words are in this sentence: The quick brown fox jumps over the lazy dog?")
    input("\nPress Enter for next test...")

    # Test 5: unknown city
    ask("What is the temperature in Kot Adu?")
    input("\nPress Enter for next test...")

    # Test 6: Wikipedia — real search
    ask("Who is Alan Turing and what is he known for?")
    input("\nPress Enter for interactive mode...")

    # Interactive mode
    print("\n" + "="*60)
    print("INTERACTIVE MODE — type exit to quit")
    print("="*60)

    while True:
        question = input("\nYou: ").strip()
        if question.lower() in {"exit", "quit", "q"}:
            print("Goodbye!")
            break
        if not question:
            continue
        ask(question)