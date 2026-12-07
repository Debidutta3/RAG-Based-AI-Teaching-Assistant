# RAG-Based AI Teaching Assistant

An AI-powered teaching assistant that transforms educational audio and video lectures into a searchable knowledge base and answers student questions using Retrieval-Augmented Generation (RAG).

## Project Overview

This project combines speech recognition, semantic search, vector databases, and locally hosted large language models to help students retrieve information from recorded lectures.

Instead of relying solely on an LLM's pretrained knowledge, the assistant retrieves relevant lecture transcripts and uses them as context to generate answers.

## System Architecture

```text
Audio / Video Lectures
          |
          v
Whisper Transcription
          |
          v
Transcript JSON Files
          |
          v
Text Chunking with Overlap
          |
          v
BGE-M3 Embedding Model
          |
          v
ChromaDB Vector Database
          |
          v
Student Question
          |
          v
Semantic Retrieval (Top 5 Chunks)
          |
          v
Llama 3.1 8B via Ollama
          |
          v
Context-Based Answer
```

## Technologies Used

| Component | Technology |
|---|---|
| Programming language | Python |
| Speech recognition and translation | OpenAI Whisper |
| Text chunking | Python |
| Embedding model | BGE-M3 |
| Vector database | ChromaDB |
| Local LLM | Llama 3.1 8B |
| Model serving | Ollama |
| Development environment | VS Code, Google Colab |

## Features

- Converts educational lectures into text using Whisper.
- Processes transcripts into overlapping text chunks.
- Generates semantic embeddings using BGE-M3.
- Stores and retrieves lecture content through ChromaDB.
- Retrieves the top five relevant chunks for each question.
- Generates context-grounded answers using a locally hosted Llama model.
- Supports a modular architecture for future LLM integrations.

## Project Structure

```text
RAG_based_AI_Teaching_Assistant/
├── STT_and_create_chunks.ipynb
├── create_updated_chunks.ipynb
├── audios_to_text.py
├── process_videos.py
├── embeddings.py
├── updated_embeddings.py
├── store_vectors.py
├── store_updated_vectors.py
├── search.py
├── generate_answer.py
├── .gitignore
└── README.md
```

Generated datasets, embeddings, and local vector databases are excluded from version control.

## Installation

Clone the repository:

```bash
git clone https://github.com/Debidutta3/RAG-Based-AI-Teaching-Assistant.git
cd RAG-Based-AI-Teaching-Assistant
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the core dependencies:

```bash
pip install chromadb requests pandas
```

Install Ollama from https://ollama.com/.

Download the required models:

```bash
ollama pull bge-m3
ollama pull llama3.1:8b
```

**Note:** Before running the application, the processed lecture embeddings must be stored in the `chroma_db_v2` database using the project's ingestion scripts. The database is generated locally and is not included in this repository.

## Running the Application

Once the vector database has been populated, execute:

```bash
python search.py
```

Example:

```text
Ask a question: What is a binary tree?

Generating answer...

Final Answer:

A binary tree is a tree in which every node
has at most two children.
```

## Current Limitations

- The application currently uses a command-line interface.
- Retrieval uses the top five chunks without reranking.
- Answers do not yet include lecture source citations or timestamps.
- Conversation memory and follow-up question handling are not yet implemented.

## Future Improvements

- Add source attribution with lecture titles and timestamps.
- Implement retrieval evaluation and reranking.
- Improve prompt engineering and hallucination prevention.
- Add conversation memory for follow-up questions.
- Build an interactive Streamlit interface.
- Integrate Google Gemini API as an alternative answer-generation backend.
- Compare local and cloud-based LLM performance.

## Author

**Debi Dutta Dash**

GitHub: https://github.com/Debidutta3
