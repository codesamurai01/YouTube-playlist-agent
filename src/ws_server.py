import asyncio
import websockets
from ai_agent_standard.communication import AgentCommunicationServer
from ai_agent_standard.session import Session
from ai_agent_standard.utils.formats import complete_response_format, error_format

from dotenv import load_dotenv
from main import create_playlist, PromptInput
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, StreamingResponse
from pydantic import BaseModel
import uuid
import time
import json


load_dotenv()

# WebSocket Server Setup
server = AgentCommunicationServer(host="0.0.0.0", port=8765)

# FastAPI App Setup
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class PlaylistPrompt(BaseModel):
    prompt: str

# In-memory job store
jobs = {}


# ==============================================================================
# --- API ENDPOINTS ---
# ==============================================================================

@app.post("/job")
async def create_job(body: PlaylistPrompt):
    job_id = str(uuid.uuid4())
    jobs[job_id] = {
        "status": "processing",
        "result": None,
        "start_time": time.time(),
    }
    prompt = body.prompt

    async def run_job():
        try:
            result = create_playlist(PromptInput(prompt=prompt))
            jobs[job_id]["status"] = "completed"
            jobs[job_id]["result"] = result
        except Exception as e:
            jobs[job_id]["status"] = "failed"
            jobs[job_id]["result"] = {"error": str(e)}

    asyncio.create_task(run_job())
    return {"job_id": job_id}

@app.get("/event")
async def event_stream(request: Request):
    async def event_generator():
        while True:
            if await request.is_disconnected():
                break
            yield f"data: heartbeat\n\n"
            await asyncio.sleep(2)

    return StreamingResponse(event_generator(), media_type="text/event-stream")

@app.get("/status")
async def get_status(job_id: str):
    job = jobs.get(job_id)
    if not job:
        return JSONResponse(status_code=404, content={"error": "Job ID not found."})
    return {"status": job["status"]}

@app.get("/results")
async def get_results(job_id: str):
    job = jobs.get(job_id)
    if not job:
        return JSONResponse(status_code=404, content={"error": "Job ID not found."})
    if job["status"] != "completed":
        return JSONResponse(status_code=202, content={"message": "Job is not completed yet."})
    return job["result"]


# ==============================================================================
# --- Web Socket Handler ---
# ==============================================================================

async def handle_create_playlist(session: Session, data: dict):
    try:
        prompt = data.get("prompt")
        if not prompt:
            await session.send_message(error_format("Missing 'prompt' field."))
            return

        print("[WS] Received prompt:", prompt)

        # Send typing indicator (manually as dict if send_typing isn't available)
        await session.send_message({"type": "typing"})

        response = create_playlist(PromptInput(prompt=prompt))

        # Compose a readable result string
        response_text = json.dumps({
            "playlist_link": response["playlist_link"],
            "total_videos": response["total_videos"],
            "query_tokens": response["query_tokens"],
            "validation_tokens": response["validation_tokens"],
            "total_tokens": response["total_tokens"],
            "videos": response["videos"]
        }, indent=2)

        await session.send_message(
            complete_response_format(response_text)
        )

    except Exception as e:
        await session.send_message(error_format(f"Server error: {str(e)}"))


# Register WebSocket handlers
server.register_handler("create_playlist", handle_create_playlist)

# Greeting route
async def handle_greeting(session: Session, data):
    await session.send_message(complete_response_format("Hello from Playlist AI Agent!"))

server.register_handler("greeting", handle_greeting)

# Start the WebSocket server
async def websocket_main():
    print("[WS] Starting Playlist Agent WebSocket Server on ws://0.0.0.0:8765")
    
    # Create a wrapped handler that matches websockets.serve's expected signature
    async def wrapped_handler(websocket, path = None):
        await server.connection_handler(websocket, path)
    
    # Start the WebSocket server
    ws_server = await websockets.serve(
        wrapped_handler,
        "0.0.0.0",
        8765,
    )
    
    print(f"WebSocket server running on ws://0.0.0.0:8765")
    await ws_server.wait_closed()

    ws_server = await websockets.serve(
        wrapped_handler,
        "0.0.0.0",
        8765
    )
    
    print(f"WebSocket server running on ws://0.0.0.0:8765")
    await ws_server.wait_closed()

if __name__ == "__main__":
    import threading
    from uvicorn import run

    threading.Thread(target=lambda: run("__main__:app", host="0.0.0.0", port=8000, reload=False)).start()
    asyncio.run(websocket_main())
