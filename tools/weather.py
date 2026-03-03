# ============================================================================
# weather.py
# I separated the weather tool into its own file
# Later I can replace the fake dictionary with a real weather API
# without touching any other file
# ============================================================================

from langchain_core.tools import tool


@tool
def get_weather(city: str) -> str:
    """
    Use this tool to get the current weather for a city.
    Input must be just the city name — nothing else.
    Available cities: Lahore, Karachi, Islamabad, London, New York
    Example input: Lahore
    Example input: Karachi
    """
    # I use a fake dictionary for now
    # When I connect a real API later I only change this file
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
        f"No weather data for {city}. Available: Lahore, Karachi, Islamabad, London, New York"
    )