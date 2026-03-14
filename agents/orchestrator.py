
from agents.vision_agent import analyze_image
from agents.retrieval_agent import retrieve_evidence
from agents.diagnosis_agent import generate_diagnosis
from agents.citation_verifier import verify_citations
from agents.safety_agent import safety_check

def run_pipeline(case):

    findings = analyze_image(case["images"])

    evidence = retrieve_evidence(case["patient_context"], findings)

    report = generate_diagnosis(case, findings, evidence)

    report = verify_citations(report, evidence)

    report = safety_check(report)

    return report
