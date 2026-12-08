
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    HRFlowable
)


def generate_pdf_report(sender, subject, result):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=45,
        leftMargin=45,
        topMargin=45,
        bottomMargin=45
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        textColor=colors.HexColor("#0284c7"),
        fontSize=20,
        spaceAfter=12
    )

    heading_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        textColor=colors.HexColor("#0284c7"),
        spaceBefore=15,
        spaceAfter=8
    )

    normal_style = styles["BodyText"]

    story = []

    final = result.get("final_analysis", {})
    sender_info = result.get("sender_analysis", {})
    rules = result.get("rule_analysis", {})
    ml = result.get("ml_analysis", {})

    story.append(Paragraph(
        "PHISHING EMAIL DETECTOR",
        title_style
    ))

    story.append(Paragraph(
        "Detailed Email Security Analysis Report",
        styles["Heading3"]
    ))

    story.append(Spacer(1, 15))

    story.append(Paragraph(
        "EMAIL INFORMATION",
        heading_style
    ))

    email_data = [
        ["Sender", escape(str(sender))],
        ["Subject", escape(str(subject))],
        ["Risk Score", f"{final.get('risk_score', 0)}%"],
        ["Verdict", escape(str(final.get('verdict', 'Unavailable')))]
    ]

    email_table = Table(
        email_data,
        colWidths=[1.5 * inch, 4.5 * inch]
    )

    email_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#dbeafe")),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8),
        ("VALIGN", (0, 0), (-1, -1), "TOP")
    ]))

    story.append(email_table)

    story.append(Paragraph(
        "DETECTION BREAKDOWN",
        heading_style
    ))

    score_data = [
        ["Detection Method", "Score"],
        ["Rule-Based Detection", f"{final.get('rule_score', 0)}%"],
        ["Machine Learning", f"{final.get('ml_score', 0)}%"],
        ["ML Prediction", escape(str(ml.get('prediction', 'Unavailable')))],
        ["Phishing Probability", f"{ml.get('phishing_probability', 0)}%"]
    ]

    score_table = Table(
        score_data,
        colWidths=[3.5 * inch, 2.5 * inch]
    )

    score_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1e293b")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8)
    ]))

    story.append(score_table)

    story.append(Paragraph(
        "SENDER ANALYSIS",
        heading_style
    ))

    sender_findings = sender_info.get("findings", [])

    if sender_findings:
        for finding in sender_findings:
            story.append(Paragraph(
                "• " + escape(str(finding)),
                normal_style
            ))
    else:
        story.append(Paragraph(
            "No suspicious sender indicators detected.",
            normal_style
        ))

    story.append(Paragraph(
        "RULE-BASED FINDINGS",
        heading_style
    ))

    rule_findings = rules.get("findings", [])

    if rule_findings:
        for finding in rule_findings:
            story.append(Paragraph(
                "• " + escape(str(finding)),
                normal_style
            ))
    else:
        story.append(Paragraph(
            "No suspicious rule-based indicators detected.",
            normal_style
        ))

    story.append(Paragraph(
        "URL ANALYSIS",
        heading_style
    ))

    url_results = rules.get("urls", [])

    if url_results:
        for url_info in url_results:

            story.append(Paragraph(
                "URL: " + escape(str(url_info.get("url", ""))),
                normal_style
            ))

            story.append(Paragraph(
                "Risk Score: "
                + str(url_info.get("risk_score", 0))
                + "%",
                normal_style
            ))

            for finding in url_info.get("findings", []):
                story.append(Paragraph(
                    "• " + escape(str(finding)),
                    normal_style
                ))

            story.append(Spacer(1, 8))

    else:
        story.append(Paragraph(
            "No URLs detected.",
            normal_style
        ))

    story.append(Paragraph(
        "SECURITY RECOMMENDATIONS",
        heading_style
    ))

    recommendations = result.get("recommendations", [])

    if recommendations:
        for recommendation in recommendations:
            story.append(Paragraph(
                "• " + escape(str(recommendation)),
                normal_style
            ))
    else:
        story.append(Paragraph(
            "No recommendations available.",
            normal_style
        ))

    story.append(Spacer(1, 20))

    story.append(HRFlowable(
        width="100%",
        thickness=1,
        color=colors.grey
    ))

    story.append(Spacer(1, 8))

    story.append(Paragraph(
        "This report is an automated educational risk assessment. "
        "It does not guarantee that an email is safe or malicious. "
        "Verify suspicious messages independently.",
        styles["Italic"]
    ))

    document.build(story)

    pdf_data = buffer.getvalue()
    buffer.close()

    return pdf_data
