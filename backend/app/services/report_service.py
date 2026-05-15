from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from app.models.prediction import Prediction


def generate_prediction_pdf(prediction: Prediction) -> bytes:
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, rightMargin=36, leftMargin=36, topMargin=36, bottomMargin=36)
    styles = getSampleStyleSheet()
    story = [
        Paragraph("DiaCare AI Diabetes Risk Report", styles["Title"]),
        Spacer(1, 14),
        Paragraph(f"Patient: {prediction.patient_name}", styles["Normal"]),
        Paragraph(f"Generated: {prediction.created_at}", styles["Normal"]),
        Spacer(1, 12),
    ]
    result_data = [
        ["Result", "Diabetic" if prediction.is_diabetic else "Non-Diabetic"],
        ["Risk Category", prediction.risk_category],
        ["Confidence", f"{prediction.confidence * 100:.1f}%"],
        ["Diabetes Probability", f"{prediction.probability * 100:.1f}%"],
    ]
    table = Table(result_data, hAlign="LEFT")
    table.setStyle(TableStyle([("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#E8F3F1")), ("GRID", (0, 0), (-1, -1), 0.5, colors.grey), ("PADDING", (0, 0), (-1, -1), 8)]))
    story.extend([table, Spacer(1, 16), Paragraph("Recommendations", styles["Heading2"])])
    for item in prediction.recommendations:
        story.append(Paragraph(f"- {item}", styles["Normal"]))
    story.extend([Spacer(1, 16), Paragraph("Clinical Inputs", styles["Heading2"])])
    inputs = [[key.replace("_", " ").title(), value] for key, value in prediction.inputs.items()]
    input_table = Table(inputs, hAlign="LEFT")
    input_table.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.5, colors.grey), ("PADDING", (0, 0), (-1, -1), 6)]))
    story.append(input_table)
    doc.build(story)
    return buffer.getvalue()

