from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.colors import darkblue

def generate_pdf(ai_analysis, filename="AI_Health_Report.pdf"):
    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    title_style = styles["Title"]
    title_style.alignment = TA_CENTER
    title_style.textColor = darkblue

    heading_style = styles["Heading2"]
    body_style = styles["BodyText"]

    story = []

    # Title
    story.append(Paragraph("AI Health Report Analyzer", title_style))
    story.append(Spacer(1, 20))

    # Sections
    for line in ai_analysis.split("\n"):

        line = line.strip()

        if not line:
            continue

        if line.startswith("###"):
            heading = line.replace("#", "").strip()
            story.append(Paragraph(heading, heading_style))
            story.append(Spacer(1, 8))

        else:
            story.append(Paragraph(line, body_style))

    doc.build(story)

    return filename