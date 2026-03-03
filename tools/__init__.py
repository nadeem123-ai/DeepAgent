# ============================================================================
# __init__.py
# I made tools/ a Python package so I can import cleanly
# In langchain_agent.py I just write:
#   from tools import all_tools
# Instead of importing from each file separately
# ============================================================================

from tools.calculator  import calculator
from tools.weather     import get_weather
from tools.word_counter import word_counter
from tools.search      import wikipedia, tavily

# I collect all tools in one list
# AgentExecutor just needs this list — it handles the rest
all_tools = [
    calculator,
    get_weather,
    word_counter,
    wikipedia,
    tavily,
]