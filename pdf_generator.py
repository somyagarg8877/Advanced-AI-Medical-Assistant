from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def create_pdf(question, answer):
    doc = SimpleDocTemplate("medical_report.pdf")
    styles = getSampleStyleSheet()

    story = []
    story.append(Paragraph("<b>Medical AI Report</b>", styles["Title"]))
    story.append(Paragraph(f"<b>Question:</b> {question}", styles["Normal"]))
    story.append(Paragraph(f"<b>Answer:</b> {answer}", styles["Normal"]))

    doc.build(story)

    return "medical_report.pdf"