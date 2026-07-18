from typing import TypedDict


class HealthReportState(TypedDict):
    """
    Shared state that travels through the LangGraph workflow.
    """

    pdf_file: object
    extracted_text: str
    analysis: str
    recommendations: str