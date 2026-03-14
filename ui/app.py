
from fastapi import FastAPI
from pydantic import BaseModel
from agents.orchestrator import run_pipeline

app = FastAPI()

class CaseRequest(BaseModel):
    case_id: str
    patient_context: dict
    images: list

@app.post("/analyze-case")
def analyze_case(case: CaseRequest):

    report = run_pipeline(case.dict())

    return report
