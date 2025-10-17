
from pydantic import BaseModel, Field
from langchain.tools import StructuredTool
import http.client
import json
from typing import List
from langchain.tools import tool
import requests

class WeatherInput(BaseModel):
    location: str = Field(..., description="City or region name for weather forecast")

@tool(args_schema=WeatherInput)
def get_weather_tool(location: str):
    """ Get weather forecast for a location. """

    try:
        url = f"https://nominatim.openstreetmap.org/search?format=json&q={location}"
        data = requests.get(url, timeout=10, headers={"User-Agent": "vacation-agent"}).json()
    except Exception as e:
        return {"error": f"failed: {e}"}

    lat, lon = data[0]["lat"], data[0]["lon"]
    try:
        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
        weather_data = requests.get(weather_url, timeout=10).json()

        return weather_data.get("current_weather", {"error": "Weather data missing"})
    except Exception as e:
        return {"error": f"Weather fetch failed: {e}"}