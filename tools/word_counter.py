# ============================================================================
# word_counter.py
# I separated the word counter tool into its own file
# ============================================================================

from langchain_core.tools import tool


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