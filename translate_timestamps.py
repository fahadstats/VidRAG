
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
client = OpenAI()

# Load Hindi transcript with timestamps
with open("Transcripts/lecture_timestamps.json", "r", encoding="utf-8") as file:
    segments = json.load(file)

translated_segments = []

# Translate each segment into English
for segment in segments:
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {
                "role": "system",
                "content": (
                    "Translate the given Hindi text into accurate English. "
                    "Preserve the original meaning and technical terms. "
                    "Return only the English translation."
                )
            },
            {
                "role": "user",
                "content": segment["text"]
            }
        ]
    )

    translated_segments.append({
        "id": segment["id"],
        "start": segment["start"],
        "end": segment["end"],
        "text": response.choices[0].message.content.strip()
    })

# Save the English transcript
with open("Transcripts/lecture_translated.json", "w", encoding="utf-8") as file:
    json.dump(translated_segments, file, ensure_ascii=False, indent=4)

print("English translation completed successfully!")
