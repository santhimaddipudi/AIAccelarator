from fastapi import FastAPI, WebSocket
import asyncio

app = FastAPI()

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()

    # Receive message from client
    user_message = await websocket.receive_text()

    # Mock LLM response (streamed word by word)
    mock_response = f"Mock LLM response to: {user_message}"
    
    for word in mock_response.split():
        await websocket.send_text(word + " ")
        await asyncio.sleep(0.3)  # simulate streaming delay

    await websocket.close()