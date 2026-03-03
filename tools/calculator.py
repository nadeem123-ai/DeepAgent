# ============================================================================
# calculator.py
# I separated this tool into its own file to keep the code clean
# Each tool has one job — single responsibility principle
# ============================================================================

from langchain_core.tools import tool


@tool
def calculator(expression: str) -> str:
    """
    Use this tool to perform math calculations.
    Input must be a valid math expression only — no text, no explanation.
    Example input: 25 * 48 + 150
    Example input: 100 / 4
    """
    try:
        # I filter only safe math characters to prevent code injection
        allowed = set("0123456789+-*/()., ")
        cleaned = "".join(c for c in expression if c in allowed).strip()
        if not cleaned:
            return "Error: no valid math expression found"
        result = eval(cleaned)
        return f"Result: {result}"
    except Exception as e:
        return f"Error: {e}"