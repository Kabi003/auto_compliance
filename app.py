from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from compliance_mapper import analyze_compliance

app = FastAPI(title="Auto Compliance Mapper")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class Document(BaseModel):
    text: str

@app.post("/analyze")
async def analyze(doc: Document):
    result = analyze_compliance(doc.text)
    return {"result": result}
