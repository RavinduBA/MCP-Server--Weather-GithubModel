from typing import Any
import httpx
from mcp.server.fastmcp import FastMCP

# Initialize FastMCP server
mcp = FastMCP("weather")

# Constants
OPENMETEO_API_BASE = "https://api.open-meteo.com/v1"
USER_AGENT = "weather-app/1.0"

# Helper function to make a request to the Open-Meteo API
async def make_openmeteo_request(url: str) -> dict[str, Any] | None:
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "application/json"
    }

    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(url, headers=headers, timeout=30.0)
            response.raise_for_status()
            return response.json()
        except Exception:
            return None

# Tools
@mcp.tool()
async def get_current_weather(latitude: float, longitude: float) -> dict[str, Any]:
    """
    Get current weather for a location.
     Args:
        latitude: Latitude of the location
        longitude: Longitude of the location
    """

    url = (
        f"{OPENMETEO_API_BASE}/forecast"
        f"?latitude={latitude}"
        f"&longitude={longitude}"
        f"&current=temperature_2m,is_day,showers,cloud_cover,"
        f"wind_speed_10m,wind_direction_10m,pressure_msl,"
        f"snowfall,precipitation,relative_humidity_2m,"
        f"apparent_temperature,rain,weather_code,"
        f"surface_pressure,wind_gusts_10m"
    )

    data = await make_openmeteo_request(url)

    if not data:
        return {"error": "Unable to fetch weather data"}

    return data

# -------------------------
# Run Server
# -------------------------

if __name__ == "__main__":
    mcp.run(transport="stdio")
