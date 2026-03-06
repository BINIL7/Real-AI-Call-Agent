import openai
import os
from dotenv import load_dotenv
from io import BytesIO

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")


async def speech_to_text(audio_bytes):
    try:
        audio_file = BytesIO(audio_bytes)

        transcript = openai.audio.transcriptions.create(
            model="whisper-1",
            file=audio_file
        )

        return transcript.text

    except Exception as e:
        print("STT Error:", e)
        return "Hello this is a demo transcript"


async def generate_response(text):
    try:
        response = openai.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful AI call assistant."},
                {"role": "user", "content": text}
            ]
        )

        return response.choices[0].message.content

    except Exception as e:
        print("LLM Error:", e)
        return "This is a demo AI response."


async def text_to_speech(text):
    try:
        speech = openai.audio.speech.create(
            model="gpt-4o-mini-tts",
            voice="alloy",
            input=text
        )

        return speech.read()

    except Exception as e:
        print("TTS Error:", e)
        return b""