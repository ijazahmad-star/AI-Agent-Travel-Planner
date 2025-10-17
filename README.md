# 🧭 AI Travel Agent

An intelligent **AI-powered travel assistant** built using **LangChain**, **FastAPI**, and **Gradio**.  
It helps users explore destinations, find flights, book hotels, and interact naturally through a conversational interface.

---

## 🚀 Features

- 💬 **Conversational Agent** – Powered by an LLM (`create_react_agent`) that understands user intent.  
- ✈️ **Flight Search Tool** – Fetches available flights across domestic and international routes.  
- 🏨 **Tools** – Searches for other requirements.  
- ⚙️ **FastAPI Backend** – Easily deployable REST API for backend integration.  
- 🧠 **LangChain Integration** – Uses LangChain tools and structured inputs for modular AI actions.  
- 🎨 **Gradio Frontend** – Simple, interactive UI for chatting with your agent.

```

## 🧩 Project Structure

AI-Agent-Travel-Planner/
│
├── agent/
│     ├── agent.py # Creates and configures the AI agent
├── tools/
│     ├── flight_tool.py # Flight search tool 
│     ├── hotel_tool.py # Hotel search
|     ├── weather_tool.py # search weather
|     ├── POI_tool.py # search POI
│
├── main.py # FastAPI backend for handling user queries
├── app_gradio.py # Gradio frontend interface
│
├── requirements.txt # Project dependencies
└── README.md # Project documentation (this file)


```

## ⚙️ Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/ai-travel-agent.git
cd ai-travel-agent

```
### 2. Create and Activate Virtual Environment

```bash
python -m venv venv
source venv/bin/activate      # For Linux/Mac
venv\Scripts\activate         # For Windows
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt

```
### 4. Add Your API Keys

```bash
export GOOGLE_API_KEY="your_api_key_here"
```

### 🧠 Run the Agent (Backend)

```bash
uvicorn main:app --reload
```
### 💻 Run the Gradio Frontend
```bash
python ui.py
```
