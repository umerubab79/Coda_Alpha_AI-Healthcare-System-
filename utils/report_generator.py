from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)


def create_report(
    file_name,
    patient_name,
    disease,
    result,
    confidence,
    risk
):
    doc = SimpleDocTemplate(file_name)

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph(
            "AI Healthcare Medical Report",
            styles["Title"]
        )
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            f"Patient Name: {patient_name}",
            styles["Normal"]
        )
    )

    elements.append(
        Paragraph(
            f"Disease: {disease}",
            styles["Normal"]
        )
    )

    elements.append(
        Paragraph(
            f"Result: {result}",
            styles["Normal"]
        )
    )

    elements.append(
        Paragraph(
            f"Confidence: {confidence}%",
            styles["Normal"]
        )
    )

    elements.append(
        Paragraph(
            f"Risk Level: {risk}",
            styles["Normal"]
        )
    )

    doc.build(elements)