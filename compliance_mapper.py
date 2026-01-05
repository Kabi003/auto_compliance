from dpdp_index import DPDP_RULES
from ollama_client import ask_llm

def analyze_compliance(document: str) -> str:
    rules = "\n".join(f"- {v}" for v in DPDP_RULES.values())

    prompt = f"""
You are a compliance expert.

Rules:
{rules}

Document:
{document}

Task:
List compliance violations clearly.
"""
    return ask_llm(prompt)
