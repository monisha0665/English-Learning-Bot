# English Learning Bot

A Streamlit-based English learning chatbot powered by LangGraph, LangChain, and Groq.

## Features
- Conversational English practice chat interface
- Simple onboarding flow that asks for the learner's name
- Session-based chat history in Streamlit
- Name-aware responses during conversation
- Backend chatbot flow managed through `langgraph_backend_groq.py`

## Project Structure
- `frontend_groq.py` - Streamlit frontend UI and interaction flow
- `langgraph_backend_groq.py` - chatbot backend logic
- `requirements.txt` - Python dependencies

## Requirements
- Python 3.10+
- pip

## Setup
1. Create and activate a virtual environment.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a `.env` file and add required API keys (for Groq/LangChain as needed by your backend).

## Run
```bash
streamlit run frontend_groq.py
```

## Notes
- Keep secrets in `.env` and never commit them.
- This repository includes a `.gitignore` to exclude virtual environments, cache files, and local secrets.
