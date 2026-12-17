
import json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

# STEP 1: Transcribe audio
with open("Standard_recording.mp3", "rb") as audio_file:
    transcription = client.audio.transcriptions.create(
        model="gpt-transcribe",
        file=audio_file,
        response_format="text")

with open("Transcripts/lecture.txt", "w", encoding = "utf-8") as file:
    file.write(transcription)

print("Transcription completed successfully!")
print(transcription)