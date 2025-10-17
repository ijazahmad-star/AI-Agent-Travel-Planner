
from pydantic import BaseModel, Field
from langchain.tools import StructuredTool
import http.client
import json
from typing import List
from langchain.tools import tool
import requests

class HotelInput(BaseModel):
    location: str = Field(..., description="City or region name for hotel search")



@tool(args_schema=HotelInput)
def get_hotel_tool(location: str):
    """
    Get Hotels for a given city.
    """
    limit = 10
    try:
        # Step 1: Search for tourist attractions in the city
        search_query = f"Hotels available in {location}"
        search_url = "https://en.wikipedia.org/w/api.php"
        search_params = {
            "action": "query",
            "list": "search",
            "srsearch": search_query,
            "format": "json",
            "utf8": 1,
            "srlimit": limit
        }

        search_resp = requests.get(search_url, params=search_params, headers={"User-Agent": "vacation-agent"})
        search_data = search_resp.json()

        if "query" not in search_data or not search_data["query"]["search"]:
            return {"error": f"No Hotels found for {location}"}

        # Extract page IDs to fetch coordinates
        page_ids = [str(p["pageid"]) for p in search_data["query"]["search"]]

        # Step 2: Fetch coordinates for all found pages
        coord_url = "https://en.wikipedia.org/w/api.php"
        coord_params = {
            "action": "query",
            "pageids": "|".join(page_ids),
            "prop": "coordinates",
            "format": "json"
        }

        coord_resp = requests.get(coord_url, params=coord_params, headers={"User-Agent": "vacation-agent"})
        coord_data = coord_resp.json()

        # Step 3: Collect results
        results = []
        pages = coord_data.get("query", {}).get("pages", {})

        for page in pages.values():
            title = page.get("title")
            coords = page.get("coordinates", [])
            if coords:
                lat = coords[0].get("lat")
                lon = coords[0].get("lon")
                results.append({
                    "name": title,
                    "latitude": lat,
                    "longitude": lon
                })

        return {"city": location, "locations": results}

    except Exception as e:
        return {"error": str(e)}
