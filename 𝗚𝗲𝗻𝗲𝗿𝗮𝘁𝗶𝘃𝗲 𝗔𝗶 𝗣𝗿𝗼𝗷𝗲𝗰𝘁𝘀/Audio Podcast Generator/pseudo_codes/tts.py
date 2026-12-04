
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

text = (
    "Welcome back to the podcast. "
    "Today, we're exploring an interesting idea "
    "that could completely change how you think about money."
)

voices = ["daniel", "troy", "austin"]

for voice in voices:
    response = client.audio.speech.create(
        model="canopylabs/orpheus-v1-english",
        voice=voice,
        input=text,
        response_format="wav"
    )

    response.write_to_file(f"{voice}_sample.wav")
    print(f"Generated: {voice}_sample.wav")
