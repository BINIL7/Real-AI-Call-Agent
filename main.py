from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from services import speech_to_text, generate_response, text_to_speech
from latency import LatencyTracker

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    print("Client connected")

    try:
        while True:
            audio_bytes = await websocket.receive_bytes()

            tracker = LatencyTracker()
            tracker.start()

            transcript = await speech_to_text(audio_bytes)
            await websocket.send_text(f"Transcript: {transcript}")

            response_text = await generate_response(transcript)
            audio_response = await text_to_speech(response_text)

            latency = tracker.stop()
            print(f"Total Latency: {latency} ms")

            await websocket.send_bytes(audio_response)

    except WebSocketDisconnect:
        print("Client disconnected")