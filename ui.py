import gradio as gr
import requests

API_URL = "http://127.0.0.1:8000/chat"  # FastAPI backend endpoint


# --- Function to call backend ---
def chat_with_agent(message, history):
    payload = {"message": message}
    try:
        res = requests.post(API_URL, json=payload)
        if res.status_code == 200:
            data = res.json()
            return data.get("response", "No response from agent.")
        else:
            return f"Server error ({res.status_code})"
    except Exception as e:
        return f"⚠️ Connection failed: {e}"


# --- Custom CSS for better look ---
custom_css = """
body {
    background: linear-gradient(135deg, #eef3ff 0%, #d8e3f0 100%);
    font-family: 'Poppins', sans-serif;
}

.gradio-container {
    max-width: 750px !important;
    margin: auto;
    border-radius: 20px !important;
    box-shadow: 0px 4px 18px rgba(0,0,0,0.1);
    overflow: hidden;
}

h1.title {
    font-size: 2.2em;
    text-align: center;
    color: #2b4f81;
    margin-top: 10px;
}

h3.subtitle {
    text-align: center;
    color: #3d5a80;
    margin-bottom: 20px;
}

footer {
    text-align: center;
    padding: 15px;
    color: #777;
    font-size: 0.9em;
}

footer a {
    color: #2b4f81;
    text-decoration: none;
}
"""

# --- UI Layout ---
with gr.Blocks(css=custom_css, theme=gr.themes.Soft()) as demo:
    gr.HTML("<h1 class='title'> AI Travel Assistant</h1>")
    gr.HTML("<h3 class='subtitle'>Plan trips, find flights ✈️, explore hotels 🏨</h3>")

    chatbot = gr.ChatInterface(
        fn=chat_with_agent,
        chatbot=gr.Chatbot(
            height=500, 
            label="Your Travel Agent",
            type="messages"
        ),
        textbox=gr.Textbox(
            placeholder="Ask me about flights, hotels, or destinations...",
            show_label=False,
            container=False,
        ),
        theme="soft",
        title="AI Travel Assistant",
        description="Powered by LangChain & Gemini 🌐",
        examples=[
            ["Find flights from Lahore to Dubai next week"],
            ["Show top hotels in Karachi"],
            ["What are the best places to visit in Istanbul?"],
        ],
    )

    gr.HTML("<footer>✨ Powered by AI Travel Planner | Built with ❤️ using LangChain + Gradio ✨</footer>")

# Run the UI
if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=7860)



# import gradio as gr
# import requests

# API_URL = "http://127.0.0.1:8000/chat"

# def chat_with_agent(message, history):
#     """Send user message to FastAPI backend and return response"""
#     try:
#         response = requests.post(API_URL, json={"message": message})
#         if response.status_code == 200:
#             reply = response.json().get("response", "No response from agent.")
#         else:
#             reply = f"Error {response.status_code}: {response.text}"
#     except Exception as e:
#         reply = f"Error connecting to API: {e}"
#     return reply

# # Build the chat UI
# chat_ui = gr.ChatInterface(
#     fn=chat_with_agent,
#     title="🌍 AI Travel Planner",
#     description="Ask me about flights, hotels, or travel recommendations!",
# )

# # Launch Gradio app (default port 7860)
# if __name__ == "__main__":
#     chat_ui.launch()
