from crewai import LLM
from config import GOOGLE_API_KEY


def get_llm():
    return LLM(
        model="gemini/gemini-3.5-flash",
        api_key=GOOGLE_API_KEY,
        temperature=0.3,
    )