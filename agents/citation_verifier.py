
def verify_citations(report, evidence):

    if not report.get("citations"):
        report["groundedness"] = "Missing citations"

    return report
