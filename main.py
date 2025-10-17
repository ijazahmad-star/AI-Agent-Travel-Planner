from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from agent.agent import create_agent

app = FastAPI()
agent_executor = create_agent()

@app.get("/")
async def home():
    return {"message": "Travel Agent API is running!"}

@app.post("/chat")
async def handle_query(request: Request):
    data = await request.json()
    user_message = data.get("message", "")
    config = {"configurable": {"thread_id": "api-thread"}}
    input_message = {"role": "user", "content": user_message}

    response = None
    for step in agent_executor.stream(
        {"messages": [input_message]}, config, stream_mode="values"
    ):
        response = step

    return JSONResponse({"response": response["messages"][-1].content})