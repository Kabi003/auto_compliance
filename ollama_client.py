from ollama import Client

client = Client(host="http://localhost:11434")

def ask_llm(prompt: str) -> str:
    response = client.chat(
        model="phi",
        messages=[{"role": "user", "content": prompt}]
    )
    return response["message"]["content"]
