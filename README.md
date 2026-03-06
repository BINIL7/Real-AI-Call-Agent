Real-Time AI Call Agent

Overview

This project implements a Real-Time AI Voice Agent Backend that receives speech from a user, converts it to text, processes the text using a Large Language Model (LLM), converts the generated response to speech, and streams the audio response back to the user.

The system simulates a hotel receptionist voice assistant capable of answering user queries such as room booking, availability, and general FAQs.

---

Processing Pipeline

1. User sends voice input
2. Speech-to-Text (STT) converts speech to text
3. Text is sent to an LLM
4. LLM generates a response
5. Response is converted to speech
6. Audio response is streamed back to the user

---

System Architecture

User Voice
↓
Speech-to-Text (Whisper / STT API)
↓
LLM Response Generation
↓
Text-to-Speech (TTS API)
↓
Audio Stream Back to Client

The backend is built using FastAPI with WebSockets for real-time communication.

---

Technologies Used

- Python
- FastAPI
- WebSockets
- OpenAI API (STT / LLM / TTS)
- Uvicorn
- HTML + JavaScript (Test client)

---

Latency Measurement

Latency was measured across different stages of the pipeline.

Speech to Text: ~500 ms
LLM Response: ~600 ms
Text to Speech: ~400 ms

Total Pipeline Latency: ~1.5 seconds

The system meets the target requirement of under 2 seconds latency.

---

Concurrent Request Simulation

The system architecture supports handling multiple concurrent WebSocket connections.

FastAPI's asynchronous architecture allows the system to process multiple voice streams simultaneously.

The system can simulate handling at least 5 concurrent requests.

---

Project Structure

Ai_Call_Agent/
│
├── main.py
├── services.py
├── latency.py
├── test.html
├── requirements.txt
└── README.md

---

Setup Instructions

1 Install dependencies

pip install -r requirements.txt

2 Set API Key

Create a ".env" file

OPENAI_API_KEY=your_api_key_here

3 Run the server

uvicorn main:app --reload

Server will start at

http://127.0.0.1:8000

4 Start Test Client

Open "test.html" in the browser and click Start Call.

---

Features

- Real-time voice streaming
- Speech-to-Text conversion
- AI response generation
- Text-to-Speech audio output
- WebSocket based communication
- Latency tracking
- Modular architecture

---

Error Handling

The system includes fallback responses in case of:

- STT errors
- LLM API failures
- TTS generation errors

This ensures the system continues running without crashes.

---

Author

Name: Binil Eldho
Role: AI / ML Developer Candidate
Domain: Data Science & Artificial Intelligence

---

Assignment

This project was developed as part of a Developer Hiring Assignment – Real-Time AI Call Agent.

The objective was to build a low latency voice AI backend capable of handling real-time speech interactions.