# RAG-Based Video Search & Q&A Pipeline

An end-to-end Retrieval-Augmented Generation (RAG) system built to parse, embed, and query Data Science and Python video tutorials. This project leverages local vector embeddings and cloud-based LLM inference to provide highly accurate, timestamped answers to technical questions.

## Architecture Overview

1. **Audio Transcription (`mp3_to_jsons.py`)**: Uses OpenAI's Whisper model to transcribe video audio into JSON chunks with precise start/end timestamps.
2. **Context Optimization (`merge_chunks.py`)**: Merges microscopic Whisper text segments into larger, contextually rich blocks (groups of 5) to drastically improve vector search accuracy.
3. **Vector Embeddings (`preprocess_json.py`)**: Uses a local Ollama `bge-m3` model to mathematically vectorize the merged chunks and stores them in a `joblib` database.
4. **Inference Engine (`process_incoming.py`)**: Vectorizes user queries, performs Cosine Similarity math to retrieve the top 5 most relevant blocks, and passes the context to Google's Gemini Flash API to generate conversational, timestamped responses.

## Prerequisites

* [Ollama](https://ollama.com/) running locally with the `bge-m3` model pulled.
* Google AI Studio API Key for Gemini inference.
* Python 3.x

## Installation

```bash
# Install required dependencies
pip install pandas scikit-learn numpy joblib requests google-genai openai-whisper python-dotenv

## Security Note
Do not commit your API keys to version control. Use a `.env` file to securely load credentials before running `process_incoming.py`.