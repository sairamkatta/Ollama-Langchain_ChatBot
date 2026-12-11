# Ollama ChatBot Q & A App

A Streamlit chatbot that sends questions to an Ollama model through LangChain.

## Prerequisites

- Python 3.10 or newer
- Ollama installed and running
- One of the supported models available locally:
  - `llama3.2:1b`
  - `gemma3`
  - `llama3.2`
  - `gemma3:1b`

## Installation

```powershell
python -m pip install -r requirements.txt
```

Install any missing Ollama model before starting the app:

```powershell
ollama pull llama3.2:1b
```

## Environment configuration

Create a `.env` file in the project directory for LangSmith tracing. The app requires tracing to be enabled and expects the following settings:

```dotenv
LANGSMITH_TRACING=true
LANGSMITH_ENDPOINT=https://api.smith.langchain.com
LANGSMITH_API_KEY=your_api_key
LANGSMITH_AGENT_ID=your_agent_id
LANGSMITH_AGENT_ENVIRONMENT=your_environment
```

You may use `LANGCHAIN_API_KEY` instead of `LANGSMITH_API_KEY`.

Do not define both `LANGSMITH_PROJECT` and `LANGCHAIN_PROJECT` or `LANGCHAIN_SESSION`, because the app will stop when conflicting project settings are present.

## Run the app

```powershell
streamlit run app.py
```
