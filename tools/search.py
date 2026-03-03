# ============================================================================
# search.py
# I put all search tools in one file — Wikipedia and Tavily
# Wikipedia = static knowledge base
# Tavily    = real-time web search
#
# I load .env here because Tavily needs the API key at initialization time
# If I don't load it here, Tavily throws an error before agent even starts
# ============================================================================

import os
from dotenv import load_dotenv

# I find the project root (two levels up from this file)
# tools/search.py -> tools/ -> FirstAgent/ (root)
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load_dotenv(os.path.join(ROOT_DIR, ".env"))

from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_community.tools.tavily_search import TavilySearchResults


# Wikipedia — I use this for factual knowledge questions
wikipedia = WikipediaQueryRun(
    api_wrapper=WikipediaAPIWrapper(
        top_k_results=1,
        doc_content_chars_max=500,
    ) # pyright: ignore[reportCallIssue]
)

# Tavily — I use this for real-time web search
# API key is loaded from .env file above
tavily = TavilySearchResults(
    max_results=3,
)