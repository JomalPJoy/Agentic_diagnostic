
# Agentic Diagnostic Decision Support (Prototype)

High‑level prototype for an **Agentic Diagnostic Decision Support System** for chest X‑ray analysis.

## Architecture
Agents:
- Orchestrator Agent
- Vision Agent
- Retrieval Agent (PubMed + local index)
- Diagnosis Agent (LLM reasoning)
- Citation Verifier Agent
- Safety/Compliance Agent

Pipeline:
Upload Image + Case → Vision → Retrieval (RAG) → Diagnosis → Citation Verification → Safety → Report

## Tech Stack
Backend: FastAPI  
Agents: CrewAI style orchestration (simple Python version here)  
Vector DB: FAISS (placeholder)  
LLM: Gemma / any local model (stub)  
Vision: TorchXRayVision placeholder

## Run

```bash
docker compose up --build
```

Open:

http://localhost:8000/docs

## Disclaimer
Research / education only. Not for medical use.
