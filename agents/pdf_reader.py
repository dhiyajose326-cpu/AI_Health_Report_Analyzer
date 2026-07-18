import fitz
from state import HealthReportState


def extract_pdf(state: HealthReportState) -> HealthReportState:
    """
    Reads the uploaded PDF and stores the extracted text
    in the shared LangGraph state.
    """

    state["pdf_file"].seek(0)

    pdf = fitz.open(stream=state["pdf_file"].read(), filetype="pdf")

    text = ""

    for page in pdf:
        text += page.get_text()

    pdf.close()

    state["extracted_text"] = text

    return state