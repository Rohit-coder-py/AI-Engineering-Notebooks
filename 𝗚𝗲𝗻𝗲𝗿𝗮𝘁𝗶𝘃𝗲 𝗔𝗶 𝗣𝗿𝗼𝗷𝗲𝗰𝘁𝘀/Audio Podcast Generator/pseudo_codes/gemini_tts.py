
import os
import base64

from google import genai
from dotenv import load_dotenv


# ==========================================
# CONFIGURATION
# ==========================================

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found in .env file")

client = genai.Client(
    api_key=API_KEY,
    http_options={"api_version": "v1beta"}
)

MODEL = "gemini-3.8-flash-tts"

VOICES = [
    "Charon",
    "Orus",
    "Algieba",
    "Sadaltager",
    "Schedar"
]

OUTPUT_DIR = "gemini_voice_samples"

os.makedirs(OUTPUT_DIR, exist_ok=True)


# ==========================================
# PODCAST SAMPLE
# ==========================================

text = """
Welcome back to the podcast.

Today, we're exploring an interesting idea
that could completely change how you think
about money.

So, sit back, relax, and let's get started.
"""


# ==========================================
# GENERATE SPEECH
# ==========================================

def generate_speech(voice_name):

    print(f"\nGenerating voice: {voice_name}")

    interaction = client.interactions.create(

        model=MODEL,

        input=[
            {
                "type": "user_input",
                "content": [
                    {
                        "type": "text",
                        "text": text,
                        "annotations": [
                            {
                                "type": "speech_metadata",
                                "style": "Natural, warm, professional male podcast narration. Clear pronunciation, smooth pacing and conversational delivery."
                            }
                        ]
                    }
                ]
            }
        ],

        response_format={
            "type": "audio"
        },

        generation_config={
            "speech_config": [
                {
                    "voice": voice_name
                }
            ]
        }
    )

    # Extract audio
    if not interaction.output_audio or not interaction.output_audio.data:
        raise RuntimeError(f"No audio returned for {voice_name}")

    audio_data = base64.b64decode(
        interaction.output_audio.data
    )

    # Save WAV file
    filename = os.path.join(
        OUTPUT_DIR,
        f"{voice_name.lower()}.wav"
    )

    with open(filename, "wb") as audio_file:
        audio_file.write(audio_data)

    print(f"Saved successfully: {filename}")


# ==========================================
# MAIN
# ==========================================

def main():

    print("=" * 45)
    print("       GEMINI TTS VOICE TESTER")
    print("=" * 45)

    for voice in VOICES:

        try:
            generate_speech(voice)

        except Exception as error:
            print(f"Error with {voice}: {error}")

    print("\n" + "=" * 45)
    print("VOICE TESTING COMPLETED!")
    print(f"Check the '{OUTPUT_DIR}' folder.")
    print("=" * 45)


if __name__ == "__main__":
    main()
