"""Mock report generation."""
from pathlib import Path


def generate_pdf(
    session_id: str,
    transcript: str,
    objects: list[str],
    graphs: list[dict],
    output_dir: Path,
) -> str:
    """Generate a simple PDF report."""

    from reportlab.lib.pagesizes import letter
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak

    pdf_path = output_dir / f"report_{session_id}.pdf"

    doc = SimpleDocTemplate(str(pdf_path), pagesize=letter)
    elements = []
    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "CustomTitle", parent=styles["Heading1"], fontSize=20, textColor="#153a4b"
    )
    heading_style = ParagraphStyle(
        "CustomHeading", parent=styles["Heading2"], fontSize=14, textColor="#265b6e"
    )

    elements.append(Paragraph("Video Analysis Report", title_style))
    elements.append(Spacer(1, 0.3 * inch))

    elements.append(Paragraph("Transcription", heading_style))
    elements.append(
        Paragraph(transcript, styles["BodyText"])
    )
    elements.append(Spacer(1, 0.2 * inch))

    elements.append(Paragraph("Objects Detected", heading_style))
    objects_text = ", ".join(objects) if objects else "None detected."
    elements.append(Paragraph(objects_text, styles["BodyText"]))
    elements.append(Spacer(1, 0.2 * inch))

    if graphs:
        elements.append(Paragraph("Graphs and Charts", heading_style))
        for graph in graphs:
            elements.append(
                Paragraph(
                    f"<b>{graph.get('title', 'Unknown')}</b>: {graph.get('description', '')}",
                    styles["BodyText"],
                )
            )
        elements.append(Spacer(1, 0.2 * inch))

    doc.build(elements)
    return str(pdf_path)


def generate_pptx(
    session_id: str,
    transcript: str,
    objects: list[str],
    graphs: list[dict],
    output_dir: Path,
) -> str:
    """Generate a simple PPTX presentation."""

    from pptx import Presentation
    from pptx.util import Inches, Pt

    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    # Title slide
    title_slide_layout = prs.slide_layouts[0]
    slide = prs.slides.add_slide(title_slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "Video Analysis Report"
    subtitle.text = f"Session: {session_id}"

    # Transcript slide
    bullet_slide_layout = prs.slide_layouts[1]
    slide = prs.slides.add_slide(bullet_slide_layout)
    title = slide.shapes.title
    body_shape = slide.placeholders[1]
    title.text = "Transcription"
    text_frame = body_shape.text_frame
    text_frame.clear()
    text_frame.word_wrap = True
    p = text_frame.paragraphs[0]
    p.text = transcript[:200] + "..."
    p.level = 0

    # Objects slide
    slide = prs.slides.add_slide(bullet_slide_layout)
    title = slide.shapes.title
    body_shape = slide.placeholders[1]
    title.text = "Objects Detected"
    text_frame = body_shape.text_frame
    text_frame.clear()
    for obj in objects[:5]:
        p = text_frame.add_paragraph()
        p.text = obj
        p.level = 0

    # Graphs slide
    if graphs:
        slide = prs.slides.add_slide(bullet_slide_layout)
        title = slide.shapes.title
        body_shape = slide.placeholders[1]
        title.text = "Graphs and Charts"
        text_frame = body_shape.text_frame
        text_frame.clear()
        for graph in graphs[:3]:
            p = text_frame.add_paragraph()
            p.text = f"{graph.get('title', 'Unknown')}"
            p.level = 0

    pptx_path = output_dir / f"presentation_{session_id}.pptx"
    prs.save(str(pptx_path))
    return str(pptx_path)
