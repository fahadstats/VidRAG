# 🎥 VidRAG — AI-Powered Video Search & Question Answering

**Turn hours of video lessons into searchable knowledge.**

VidRAG is an AI-powered video search and question-answering system that transforms video content into searchable text, retrieves relevant information, and generates contextual answers using Large Language Models (LLMs).

Instead of manually searching through lengthy videos, simply ask a question and let VidRAG find the relevant information.

## ✨ How It Works

```text
🎥 Video Upload
      ↓
🔊 Audio Extraction (FFmpeg)
      ↓
📝 Speech-to-Text (OpenAI Whisper)
      ↓
🧩 Text Chunking & Embeddings
      ↓
🗄️ Vector Database
      ↓
🔍 Semantic Retrieval (RAG)
      ↓
🤖 LLM-Generated Answers
```

## 🚀 Key Features

- **Video Processing:** Extract audio from uploaded video files using FFmpeg.
- **Speech Recognition:** Convert spoken content into text using Whisper.
- **Text Embeddings:** Transform transcribed content into numerical vectors.
- **Semantic Search:** Retrieve relevant information based on meaning, not just keywords.
- **RAG Pipeline:** Provide relevant video context to an LLM before generating answers.
- **Contextual Q&A:** Ask questions and get answers grounded in your video content.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| FFmpeg | Audio extraction |
| OpenAI Whisper | Speech-to-text |
| Embeddings | Text vectorization |
| Vector Database | Vector storage and retrieval |
| RAG | Context retrieval |
| LLM | Answer generation |

## 🎯 Project Goal

Build an intelligent video knowledge assistant that makes educational content easier to search, explore, and understand.

## 🚧 Development Status

**Currently in development.** More features and improvements are coming as the project evolves.

---

⭐ If you find this project interesting, consider giving it a star!
