
from pydantic import BaseModel, Field
from langchain.tools import StructuredTool
import http.client
import json
from typing import List
from langchain.tools import tool

from dotenv import load_dotenv
import os

load_dotenv()
rapid_key = os.getenv("RAPID_API_KEY")
rapid_host = os.getenv("RAPID_HOST")

class PoiInput(BaseModel):
    location: str = Field(..., description="City or region name for points of interest")



@tool(args_schema=PoiInput)
def get_poi_tool(location: str):

    """ Get details about Poi. """

    conn = http.client.HTTPSConnection("opentripmap-places-v1.p.rapidapi.com")

    headers = {
        'x-rapidapi-key': rapid_key,
        'x-rapidapi-host': rapid_host
    }


    conn.request("GET", f"/en/places/geoname?name={location}", headers=headers)
    res = conn.getresponse()
    geo_data = json.loads(res.read().decode("utf-8"))

    lat = geo_data["lat"]
    lon = geo_data["lon"]

    radius = 25000
    conn.request("GET", f"/en/places/radius?radius={radius}&lon={lon}&lat={lat}&rate=3&format=json", headers=headers)
    res = conn.getresponse()
    poi_data = json.loads(res.read().decode("utf-8"))

    # Step 3: Print names of places
    # places = []

    # for i, place in enumerate(poi_data[:5], start=1):
    #     places.append(place["name"])
    if poi_data:
        return poi_data
    else:
        return [{"message": "No POI found"}]