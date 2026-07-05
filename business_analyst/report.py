from datetime import datetime
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer


def generate_report(summary: dict, insights: str):

    report_path = "reports/InsightFlow_Report.pdf"

    doc = SimpleDocTemplate(report_path)

    styles = getSampleStyleSheet()

    elements = []

    elements.append(
        Paragraph("<b>InsightFlow AI</b>", styles["Title"])
    )

    elements.append(
        Paragraph("Business Intelligence Report", styles["Heading2"])
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            f"Generated: {datetime.now()}",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph("<b>Dataset Summary</b>", styles["Heading2"])
    )

    for key, value in summary.items():

        elements.append(
            Paragraph(
                f"<b>{key}</b>: {value}",
                styles["Normal"]
            )
        )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph("<b>AI Business Insights</b>", styles["Heading2"])
    )

    elements.append(
        Paragraph(
            insights.replace("\n", "<br/>"),
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 20))

    elements.append(
        Paragraph(
            "Generated using InsightFlow AI • Google ADK • Gemini 2.5 Flash",
            styles["Italic"]
        )
    )

    doc.build(elements)

    return report_path