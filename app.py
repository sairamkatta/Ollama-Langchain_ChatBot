import os
from collections import Counter
from pathlib import Path

from dotenv import load_dotenv

dotenv_path = Path(__file__).with_name(".env")
load_dotenv(dotenv_path=dotenv_path)

import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_ollama import ChatOllama

trace_env_keys = {
    "LANGSMITH_TRACING",
    "LANGSMITH_ENDPOINT",
    "LANGSMITH_API_KEY",
    "LANGSMITH_AGENT_ID",
    "LANGSMITH_AGENT_ENVIRONMENT",
    "LANGSMITH_PROJECT",
    "LANGCHAIN_API_KEY",
    "LANGCHAIN_PROJECT",
    "LANGCHAIN_SESSION",
    "LANGCHAIN_TRACING_V2",
}
defined_trace_keys = []
if dotenv_path.exists():
    for line in dotenv_path.read_text(encoding="utf-8-sig").splitlines():
        if line.strip() and not line.lstrip().startswith("#") and "=" in line:
            key = line.split("=", 1)[0].strip()
            if key in trace_env_keys:
                defined_trace_keys.append(key)
duplicate_trace_keys = sorted(
    key for key, count in Counter(defined_trace_keys).items() if count > 1
)
if duplicate_trace_keys:
    st.error(
        "Duplicate LangSmith settings in .env: "
        + ", ".join(duplicate_trace_keys)
        + ". Keep one definition of each setting."
    )
    st.stop()

conflicting_destinations = [
    key
    for key in ("LANGSMITH_PROJECT", "LANGCHAIN_PROJECT", "LANGCHAIN_SESSION")
    if os.getenv(key)
]
if conflicting_destinations:
    st.error(
        "Remove conflicting LangSmith project settings before routing to an agent: "
        + ", ".join(conflicting_destinations)
    )
    st.stop()

missing_trace_settings = [
    key
    for key in (
        "LANGSMITH_ENDPOINT",
        "LANGSMITH_AGENT_ID",
        "LANGSMITH_AGENT_ENVIRONMENT",
    )
    if not os.getenv(key)
]
if os.getenv("LANGSMITH_TRACING", "").lower() != "true":
    missing_trace_settings.insert(0, "LANGSMITH_TRACING=true")
if not (os.getenv("LANGSMITH_API_KEY") or os.getenv("LANGCHAIN_API_KEY")):
    missing_trace_settings.append("LANGSMITH_API_KEY")
if missing_trace_settings:
    st.error(
        "LangSmith tracing is not fully configured. Set: "
        + ", ".join(missing_trace_settings)
    )
    st.stop()

prompt=ChatPromptTemplate.from_messages([('system', 'You are an Helpful assistant'),
                                  ('human','Question : {Question}')])

def generate_r(llm,temperature,query):
    model=ChatOllama(model=llm,temperature=temperature)
    parser=StrOutputParser()
    chain=prompt|model|parser
    result=chain.invoke({'Question':query})
    return result

st.title("Ollama ChatBot Q & A App")

query_user=st.text_input("Hey What's your Query ?")

st.sidebar.title("Settings")

temperature=st.sidebar.slider("Temperature :",min_value=0.0,max_value=2.0,value=1.0)

model_name=st.sidebar.selectbox("Model is ",['llama3.2:1b','gemma3','llama3.2','gemma3:1b'])

if st.button("Answer"):
    if query_user :
        response=generate_r(model_name,temperature,query_user)
        st.write(response)
    else:
        st.warning("Hey Please write some query")