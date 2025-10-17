
from pydantic import BaseModel, Field
from langchain.tools import tool
from datetime import datetime
from typing import List

flights_data = [
    # --- Domestic Flights (Pakistan) ---
    {"flight_no": "PK301", "origin": "LHE", "destination": "KHI", "date": "2025-10-20", "price": 15000, "airline": "PIA"},
    {"flight_no": "PK306", "origin": "ISB", "destination": "LHE", "date": "2025-10-21", "price": 12000, "airline": "PIA"},
    {"flight_no": "PK372", "origin": "KHI", "destination": "PEW", "date": "2025-10-22", "price": 16500, "airline": "AirSial"},
    {"flight_no": "ER542", "origin": "MUX", "destination": "KHI", "date": "2025-10-23", "price": 14500, "airline": "Serene Air"},
    {"flight_no": "PA201", "origin": "ISB", "destination": "SKZ", "date": "2025-10-24", "price": 13000, "airline": "Airblue"},
    {"flight_no": "NL122", "origin": "KHI", "destination": "LHE", "date": "2025-10-25", "price": 15500, "airline": "AirSial"},
    {"flight_no": "PK607", "origin": "LHE", "destination": "PEW", "date": "2025-10-26", "price": 14000, "airline": "PIA"},
    {"flight_no": "PK350", "origin": "PEW", "destination": "KHI", "date": "2025-10-27", "price": 16000, "airline": "PIA"},
    {"flight_no": "PA214", "origin": "SKZ", "destination": "ISB", "date": "2025-10-28", "price": 12500, "airline": "Airblue"},
    {"flight_no": "ER543", "origin": "KHI", "destination": "MUX", "date": "2025-10-29", "price": 14800, "airline": "Serene Air"},
    {"flight_no": "NL123", "origin": "LHE", "destination": "ISB", "date": "2025-10-30", "price": 11000, "airline": "AirSial"},
    {"flight_no": "PK303", "origin": "KHI", "destination": "LHE", "date": "2025-10-31", "price": 15200, "airline": "PIA"},

    # --- International Flights (From Pakistan) ---
    {"flight_no": "EK622", "origin": "LHE", "destination": "DXB", "date": "2025-10-20", "price": 95000, "airline": "Emirates"},
    {"flight_no": "QR621", "origin": "LHE", "destination": "DOH", "date": "2025-10-21", "price": 78000, "airline": "Qatar Airways"},
    {"flight_no": "SV705", "origin": "KHI", "destination": "JED", "date": "2025-10-22", "price": 82000, "airline": "Saudia"},
    {"flight_no": "EY242", "origin": "ISB", "destination": "AUH", "date": "2025-10-23", "price": 85000, "airline": "Etihad"},
    {"flight_no": "TK715", "origin": "LHE", "destination": "IST", "date": "2025-10-24", "price": 99000, "airline": "Turkish Airlines"},
    {"flight_no": "BA260", "origin": "ISB", "destination": "LHR", "date": "2025-10-25", "price": 210000, "airline": "British Airways"},
    {"flight_no": "EK601", "origin": "KHI", "destination": "DXB", "date": "2025-10-26", "price": 88000, "airline": "Emirates"},
    {"flight_no": "QR610", "origin": "ISB", "destination": "DOH", "date": "2025-10-27", "price": 76000, "airline": "Qatar Airways"},
    {"flight_no": "SV723", "origin": "MUX", "destination": "JED", "date": "2025-10-28", "price": 87000, "airline": "Saudia"},
    {"flight_no": "WY324", "origin": "LHE", "destination": "MCT", "date": "2025-10-29", "price": 74000, "airline": "Oman Air"},
    {"flight_no": "GF765", "origin": "KHI", "destination": "BAH", "date": "2025-10-30", "price": 70000, "airline": "Gulf Air"},
    {"flight_no": "EK625", "origin": "ISB", "destination": "DXB", "date": "2025-10-31", "price": 94000, "airline": "Emirates"},
    {"flight_no": "QR633", "origin": "PEW", "destination": "DOH", "date": "2025-11-01", "price": 77000, "airline": "Qatar Airways"},

    # --- Return Flights (To Pakistan) ---
    {"flight_no": "EK623", "origin": "DXB", "destination": "LHE", "date": "2025-11-05", "price": 97000, "airline": "Emirates"},
    {"flight_no": "QR622", "origin": "DOH", "destination": "LHE", "date": "2025-11-06", "price": 80000, "airline": "Qatar Airways"},
    {"flight_no": "SV706", "origin": "JED", "destination": "KHI", "date": "2025-11-07", "price": 83000, "airline": "Saudia"},
    {"flight_no": "EY243", "origin": "AUH", "destination": "ISB", "date": "2025-11-08", "price": 86000, "airline": "Etihad"},
    {"flight_no": "TK716", "origin": "IST", "destination": "LHE", "date": "2025-11-09", "price": 97000, "airline": "Turkish Airlines"},
    {"flight_no": "BA261", "origin": "LHR", "destination": "ISB", "date": "2025-11-10", "price": 205000, "airline": "British Airways"},
    {"flight_no": "EK602", "origin": "DXB", "destination": "KHI", "date": "2025-11-11", "price": 89000, "airline": "Emirates"},
    {"flight_no": "QR611", "origin": "DOH", "destination": "ISB", "date": "2025-11-12", "price": 75000, "airline": "Qatar Airways"},
    {"flight_no": "SV724", "origin": "JED", "destination": "MUX", "date": "2025-11-13", "price": 88000, "airline": "Saudia"},
    {"flight_no": "WY325", "origin": "MCT", "destination": "LHE", "date": "2025-11-14", "price": 76000, "airline": "Oman Air"},
    {"flight_no": "GF766", "origin": "BAH", "destination": "KHI", "date": "2025-11-15", "price": 72000, "airline": "Gulf Air"},

    # --- International Flights (Abroad to Abroad) ---
    {"flight_no": "EK212", "origin": "IAH", "destination": "DXB", "date": "2025-11-16", "price": 320000, "airline": "Emirates"},
    {"flight_no": "QR706", "origin": "JFK", "destination": "DOH", "date": "2025-11-17", "price": 295000, "airline": "Qatar Airways"},
    {"flight_no": "BA150", "origin": "LHR", "destination": "CDG", "date": "2025-11-18", "price": 55000, "airline": "British Airways"},
    {"flight_no": "LH457", "origin": "LAX", "destination": "FRA", "date": "2025-11-19", "price": 310000, "airline": "Lufthansa"},
    {"flight_no": "AF218", "origin": "CDG", "destination": "DEL", "date": "2025-11-20", "price": 180000, "airline": "Air France"},
    {"flight_no": "SQ323", "origin": "AMS", "destination": "SIN", "date": "2025-11-21", "price": 250000, "airline": "Singapore Airlines"},
    {"flight_no": "CX251", "origin": "HKG", "destination": "LHR", "date": "2025-11-22", "price": 270000, "airline": "Cathay Pacific"},
    {"flight_no": "QR912", "origin": "SYD", "destination": "DOH", "date": "2025-11-23", "price": 315000, "airline": "Qatar Airways"},
    {"flight_no": "EK416", "origin": "DXB", "destination": "SYD", "date": "2025-11-24", "price": 330000, "airline": "Emirates"},
    {"flight_no": "LH779", "origin": "SIN", "destination": "FRA", "date": "2025-11-25", "price": 295000, "airline": "Lufthansa"},
    {"flight_no": "TK1976", "origin": "LHR", "destination": "IST", "date": "2025-11-26", "price": 65000, "airline": "Turkish Airlines"},
    {"flight_no": "AF565", "origin": "NBO", "destination": "CDG", "date": "2025-11-27", "price": 210000, "airline": "Air France"},
    {"flight_no": "BA284", "origin": "SFO", "destination": "LHR", "date": "2025-11-28", "price": 290000, "airline": "British Airways"},
    {"flight_no": "QR728", "origin": "ORD", "destination": "DOH", "date": "2025-11-29", "price": 305000, "airline": "Qatar Airways"},
]


class FlightSearchInput(BaseModel):
    origin: str = Field(..., description="Origin airport code, e.g. LHE or ISB")
    destination: str = Field(..., description="Destination airport code, e.g. KHI or DXB")
    start_date: str = Field(..., description="Start date in YYYY-MM-DD format")
    end_date: str = Field(None, description="End date in YYYY-MM-DD format (optional)")


@tool(args_schema=FlightSearchInput)
def get_flights_tool(origin: str, destination: str, start_date: str, end_date: str = None):
    """
    Search flights from predefined data. Supports single date or date range.
    """
    
    try:
        start_dt = datetime.strptime(start_date, "%Y-%m-%d").date()
        end_dt = datetime.strptime(end_date, "%Y-%m-%d").date() if end_date else start_dt
    except ValueError:
        return [{"error": "Invalid date format. Use YYYY-MM-DD."}]

    matches = []
    for f in flights_data:
        try:
            flight_date = datetime.strptime(f["date"], "%Y-%m-%d").date()
            if (
                f["origin"].lower() == origin.lower()
                and f["destination"].lower() == destination.lower()
                and start_dt <= flight_date <= end_dt
            ):
                matches.append(f)
        except Exception:
            continue

    if not matches:
        return [{"message": f"No flights found from {origin} to {destination} between {start_date} and {end_date or start_date}"}]

    matches.sort(key=lambda x: x["date"])
    return matches


# class FlightSearchInput(BaseModel):
#     origin: str = Field(..., description="Origin airport code")
#     destination: str = Field(..., description="Destination airport code")
#     date: str = Field(..., description="Flight date in YYYY-MM-DD format")


# @tool(args_schema=FlightSearchInput)
# def get_flights_tool(origin: str, destination: str, date: str):
#     """ Search flights manually from predefined data. """
#     matches = [
#         f for f in flights_data
#         if f["origin"].lower() == origin.lower()
#         and f["destination"].lower() == destination.lower()
#         and f["date"] == date.lower()
#     ]
#     if matches:
#         return matches
#     else:
#         return [{"message": "No flights found"}]
