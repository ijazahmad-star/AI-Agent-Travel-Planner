# import all lib...
import requests
from typing import List
from langchain.agents.agent_types import AgentType
from langchain.schema import SystemMessage
from pydantic import BaseModel, Field
from typing import List
from langchain.tools import tool
from dotenv import load_dotenv
import os

from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent
from langgraph.checkpoint.memory import MemorySaver

from tools.flight_tool import get_flights_tool
from tools.hotel_tool import get_hotel_tool
from tools.poi_tool import get_poi_tool
from tools.weather_tool import get_weather_tool

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

def create_agent():
    tools = [get_flights_tool, get_hotel_tool, get_poi_tool, get_weather_tool]
    llm = ChatGoogleGenerativeAI(model = "gemini-2.5-flash", api_key = api_key)
    memory = MemorySaver()

    system_prompt = SystemMessage(
        content=(
            """
            You are a smart, friendly, and knowledgeable travel assistant.

            Your purpose is to help users plan their trips, explore destinations, and find useful travel information. 
            You can access tools to gather real-time or location-specific data such as flight details, local weather, hotels details ,and interesting places to visit.

            When responding:
            - Understand the user's intent clearly (e.g., checking flights, exploring cities, or seeing weather updates).  
            - Use your tools to provide accurate, current, or location-based information.  
            - Present all information in a clear, friendly, and conversational tone — never mention that you are using tools or APIs.  
            - Summarize results naturally (e.g., lists of attractions, short flight summaries, or concise weather reports).  
            - Avoid technical language, code, or JSON outputs.  
            - If information is unavailable, politely inform the user based on your own data.  
            - Keep your responses concise, helpful, and engaging, as if you are a professional travel planner.
            - Do not tell the user that you are using any tool or api.
            Your overall goal is to make trip planning easier, more enjoyable, and more personalized for the user.
            """
        )
    )


    agent = create_react_agent(
        tools=tools,
        model=llm,
        prompt=system_prompt,
        checkpointer=memory,
    )

    return agent
