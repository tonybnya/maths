"""
Script Name : utils
Description : PDF generation utilities
Author      : @tonybnya
"""

from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib import colors
from datetime import datetime
import io
from typing import Tuple
from mathematics.models import Calculation


def generate_pdf(calculation: Calculation) -> Tuple[bytes, str]:
    """
    Generate PDF for a calculation.

    Args:
        calculation: Calculation object to export

    Returns:
        Tuple of (PDF content as bytes, filename)
    """
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=72,
        leftMargin=72,
        topMargin=72,
        bottomMargin=18,
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "CustomTitle",
        parent=styles["Heading1"],
        fontSize=24,
        spaceAfter=30,
        textColor=colors.black,
        alignment=1,  # Center alignment
    )

    heading_style = ParagraphStyle(
        "CustomHeading",
        parent=styles["Heading2"],
        fontSize=16,
        spaceAfter=12,
        textColor=colors.black,
    )

    normal_style = styles["Normal"]

    story = []

    # Title
    story.append(Paragraph("Mathematical Calculation Report", title_style))
    story.append(Spacer(1, 20))

    # Calculation details table
    data = [
        ["Calculation ID:", f"#{calculation.id}"],
        ["Operation:", calculation.get_operation_display()],
        ["Date:", calculation.created_at.strftime("%B %d, %Y at %I:%M %p")],
        ["User:", calculation.user.username],
    ]

    table = Table(data, colWidths=[2 * inch, 4 * inch])
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (0, -1), colors.lightgrey),
                ("TEXTCOLOR", (0, 0), (-1, -1), colors.black),
                ("ALIGN", (0, 0), (-1, -1), "LEFT"),
                ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
                ("FONTSIZE", (0, 0), (-1, -1), 12),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
                ("GRID", (0, 0), (-1, -1), 1, colors.black),
            ]
        )
    )

    story.append(table)
    story.append(Spacer(1, 20))

    # Calculation expression
    story.append(Paragraph("Calculation Expression:", heading_style))

    expression = get_calculation_expression(calculation)
    story.append(Paragraph(f"<b>{expression}</b>", normal_style))
    story.append(Spacer(1, 20))

    # Result
    story.append(Paragraph("Result:", heading_style))
    story.append(
        Paragraph(f"<font size=14><b>{calculation.result}</b></font>", normal_style)
    )
    story.append(Spacer(1, 20))

    # Description (if exists)
    if calculation.description:
        story.append(Paragraph("Description:", heading_style))
        story.append(Paragraph(calculation.description, normal_style))
        story.append(Spacer(1, 20))

    # Footer
    story.append(Spacer(1, 30))
    footer_text = (
        f"Generated on {datetime.now().strftime('%B %d, %Y at %I:%M %p')} by Maths App"
    )
    story.append(
        Paragraph(
            footer_text,
            ParagraphStyle(
                "Footer", parent=normal_style, fontSize=10, textColor=colors.grey
            ),
        )
    )

    doc.build(story)

    pdf_content = buffer.getvalue()
    buffer.close()

    filename = (
        f"calculation_{calculation.id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
    )

    return pdf_content, filename


def get_calculation_expression(calculation: Calculation) -> str:
    """
    Get formatted calculation expression.

    Args:
        calculation: Calculation object

    Returns:
        Formatted expression string
    """
    if calculation.operation == "add":
        return f"{calculation.operand1} + {calculation.operand2 or 0} = {calculation.result}"
    elif calculation.operation == "subtract":
        return f"{calculation.operand1} - {calculation.operand2 or 0} = {calculation.result}"
    elif calculation.operation == "multiply":
        return f"{calculation.operand1} × {calculation.operand2 or 1} = {calculation.result}"
    elif calculation.operation == "divide":
        return f"{calculation.operand1} ÷ {calculation.operand2} = {calculation.result}"
    elif calculation.operation == "power":
        return (
            f"{calculation.operand1}^{calculation.operand2 or 2} = {calculation.result}"
        )
    elif calculation.operation == "sqrt":
        return f"√{calculation.operand1} = {calculation.result}"
    elif calculation.operation == "lcm":
        return f"LCM({calculation.operand1}, {calculation.operand2}) = {calculation.result}"
    elif calculation.operation == "gcd":
        return f"GCD({calculation.operand1}, {calculation.operand2}) = {calculation.result}"
    elif calculation.operation == "prime_factors":
        from mathematics.utils import get_prime_factors_string

        factors_str = get_prime_factors_string(int(calculation.operand1))
        return f"Prime factors of {calculation.operand1}: {factors_str}"
    elif calculation.operation == "is_prime":
        prime_status = "Prime" if calculation.result == 1 else "Not Prime"
        return f"{calculation.operand1} is {prime_status}"
    elif calculation.operation == "factorial":
        return f"{int(calculation.operand1)}! = {int(calculation.result)}"
    elif calculation.operation == "fibonacci":
        return f"Fibonacci({int(calculation.operand1)}) = {int(calculation.result)}"
    elif calculation.operation == "fibonacci_sequence":
        from mathematics.utils import get_fibonacci_sequence

        seq = get_fibonacci_sequence(int(calculation.operand1))
        return f"Fibonacci sequence ({int(calculation.operand1)} terms): {seq}"
    else:
        return f"{calculation.operation}({calculation.operand1}, {calculation.operand2}) = {calculation.result}"
