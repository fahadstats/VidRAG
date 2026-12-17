
import whisperx
import json
import torch

audio = whisperx.load_audio("Standard_recording.mp3")

with open("Transcripts/lecture.txt", "r", encoding="utf-8") as file:
    hindi_text = file.read()

device = "cuda" if torch.cuda.is_available() else "cpu"

model, metadata = whisperx.load_align_model(
    language_code="hi",
    device=device
)

result = whisperx.align(
    [{"start": 0, "end": len(audio) / 16000, "text": hindi_text}],
    model,
    metadata,
    audio,
    device
)

segments = []

for i, segment in enumerate(result["segments"]):
    segments.append({
        "id": i,
        "start": round(segment["start"], 2),
        "end": round(segment["end"], 2),
        "text": segment["text"]
    })

with open("Transcripts/lecture_timestamps.json", "w", encoding="utf-8") as file:
    json.dump(segments, file, ensure_ascii=False, indent=4)

print("Timestamps generated successfully!")
