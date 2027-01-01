#!/usr/bin/env python3
"""Generate public/cv.pdf.

Constraints: pure ASCII output (standard Type1 Helvetica, no compression,
no non-ASCII characters) so the PDF can be pushed as a UTF-8 text file
through the GitHub connector. Requires: pip install reportlab
Usage: python3 cv/generate_cv.py
"""
import os

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    HRFlowable,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

OUT = os.path.join(os.path.dirname(__file__), "..", "public", "cv.pdf")

sName = ParagraphStyle("name", fontName="Helvetica-Bold", fontSize=17, leading=19, alignment=1)
sTitle = ParagraphStyle("title", fontName="Helvetica", fontSize=11, leading=13.5, alignment=1)
sContact = ParagraphStyle("contact", fontName="Helvetica", fontSize=9, leading=12, alignment=1)
sAvail = ParagraphStyle("avail", fontName="Helvetica-Bold", fontSize=9, leading=12, alignment=1)
sH = ParagraphStyle("h", fontName="Helvetica-Bold", fontSize=10.5, leading=12.5, spaceBefore=5, spaceAfter=1)
sBody = ParagraphStyle("body", fontName="Helvetica", fontSize=9.5, leading=11.6, spaceAfter=2)
sBullet = ParagraphStyle("bullet", parent=sBody, leftIndent=11, bulletIndent=2, spaceAfter=1)
sJob = ParagraphStyle("job", fontName="Helvetica", fontSize=9.8, leading=12)
sJobR = ParagraphStyle("jobr", parent=sJob, fontName="Helvetica", alignment=2)
sSub = ParagraphStyle("sub", fontName="Helvetica-Oblique", fontSize=9.3, leading=11.8)
sSubR = ParagraphStyle("subr", parent=sSub, alignment=2)
sTech = ParagraphStyle("tech", fontName="Helvetica", fontSize=8.8, leading=11, spaceAfter=1)

story = []


def heading(text):
    story.append(Paragraph(text, sH))
    story.append(HRFlowable(width="100%", thickness=0.6, spaceAfter=3))


def job(role, period, org, place, bullets):
    left = "<b>%s</b> - %s" % (role, org)
    if place:
        left += ", " + place
    t = Table([[Paragraph(left, sJob), Paragraph(period, sJobR)]], colWidths=[417, 110])
    t.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                           ("TOPPADDING", (0, 0), (-1, -1), 2),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]))
    story.append(t)
    for b in bullets:
        story.append(Paragraph(b, sBullet, bulletText="-"))


story.append(Paragraph("Ahmad Samim Hamza", sName))
story.append(Paragraph("Software Engineer | Applied AI", sTitle))
story.append(Paragraph(
    '<a href="mailto:samim.hamza7@gmail.com">samim.hamza7@gmail.com</a> | <a href="tel:+358449543211">+358 449543211</a> | '
    'Jyvaskyla, Finland | <a href="https://samimhamza.com">samimhamza.com</a>', sContact))
story.append(Paragraph(
    '<a href="https://www.linkedin.com/in/ahmadsamimhamza/">linkedin.com/in/ahmadsamimhamza</a> | '
    '<a href="https://github.com/samimhamza">github.com/samimhamza</a>', sContact))
story.append(Paragraph(
    "Open to full-time roles | Able to relocate within Finland | "
    "No employer sponsorship needed", sAvail))

heading("ABOUT ME")
story.append(Paragraph(
    "Applied AI / software engineer and Master's student in AI at the University of Jyvaskyla (expected "
    "May 2027), with 5 years building web applications, backend APIs, and internal business systems. At "
    "Konecranes I built and evaluated a proof-of-concept RAG assistant (AWS Bedrock, LangGraph, "
    "LangChain), documented and handed over. Previously led an 8-person "
    "team building Dara.af and developed production ERP and logistics systems.", sBody))

heading("SKILLS")
for label, items in [
    ("Applied AI",
     "RAG &amp; Hybrid Search (BM25 + Dense Vectors) | Reciprocal Rank Fusion &amp; Cross-Encoder "
     "Reranking | LangGraph | LangChain | AWS Bedrock | LLM Evaluation | Vector Stores (Qdrant, "
     "ChromaDB, pgvector)"),
    ("Backend &amp; Data",
     "Python (FastAPI) | TypeScript (NestJS, Node.js) | PHP (Laravel) | PostgreSQL | REST APIs"),
    ("Frontend", "React | Next.js | Tailwind CSS"),
    ("Cloud &amp; Delivery",
     "AWS (ECS, RDS, S3, CloudWatch) | Docker | CI/CD (GitHub Actions)"),
]:
    story.append(Paragraph("<b>%s:</b> %s" % (label, items), sBody))

heading("WORK EXPERIENCE")
job("Software Development Specialist (AI/ML) - Fixed-Term Summer Contract", "05/2026 - 08/2026",
    "Konecranes", "Hyvinkaa, Finland", [
        "Built a proof-of-concept knowledge assistant for searching technical documents (PDF, XML, XLSX "
        "indexed in S3) behind a shared Next.js and FastAPI application.",
        "Compared three RAG architectures (AWS Bedrock Agents &amp; AgentCore, LangChain, LangGraph), "
        "including a supervisor/collaborator multi-agent workflow; evaluated retrieval quality and query "
        "latency with a PostgreSQL human-feedback pipeline.",
        "Ran the POC in an AWS evaluation environment (Amplify, ECS, RDS, CloudWatch); documented the "
        "architecture, findings, limitations, and production requirements, and handed over.",
    ])
job("Freelance Software Engineer", "08/2026 - 10/2026",
    "Freight Forwarding &amp; Logistics ERP (<a href=\"https://amirsahra.com\">amirsahra.com</a>)", "", [
        "Built a web-based logistics and billing system for an international freight forwarder: "
        "Master/House Bills of Lading, container manifests, and balance tracking.",
        "Server-side PDF invoice generation with Laravel, Filament, Livewire, and PostgreSQL, covered by "
        "PHPUnit tests.",
    ])
job("Senior Software Engineer", "05/2024 - 07/2025", "Ramaki Group of Companies", "Kabul, Afghanistan", [
    "Led an 8-person engineering team building <a href=\"https://dara.af\">Dara.af</a>, an e-commerce platform supporting hundreds of "
    "product listings and daily customer orders (Laravel, PostgreSQL, React, Next.js).",
    "Designed and optimized PostgreSQL schemas for orders, inventory, and merchant catalogs; developed "
    "RESTful APIs and frontend features.",
    "Wrote automated unit, integration, and feature tests against checkout and stock regressions; "
    "reviewed pull requests, set coding standards, and mentored junior developers.",
])
job("Software Engineer", "09/2022 - 04/2024", "<a href=\"https://pglsystem.com\">Peace Global Logistics</a>", "United States (Remote)", [
    "Built core ERP modules for international logistics, shipment tracking, warehouse inventory, HR, and "
    "finance (NestJS, React, Next.js, PostgreSQL).",
    "Designed schemas around shipment milestones and optimized SQL for operational reporting; created "
    "reusable React/Tailwind components replacing manual spreadsheet workflows.",
])
story.append(Paragraph(
    "<b>Earlier roles:</b> Full-Stack Developer, "
    "Smart Friqi (2021-2022); Web Developer, TwistedBits ICT (2021).", sBody))

heading("SELECTED PROJECTS")
for name, period, tech, bullets in [
    ("<a href=\"https://github.com/samimhamza/crag-hybrid-retriever\">CRAG Hybrid Retriever</a> - Open-Source Python Retrieval Library", "2026",
     "",
     ["Python library combining BM25 keyword search and dense vectors via Reciprocal Rank Fusion, with "
      "ONNX cross-encoder reranking (FlashRank), relevance grading before LLM generation, and IR metrics "
      "(Precision@K, Recall@K, MRR, NDCG@K); CI with Pytest, Ruff, and Mypy."]),
    ("Health Information RAG Chatbot - Academic Project", "2026",
     "",
     ["Scraped public health articles, indexed them in ChromaDB (Python, RAG, LLM evaluation), and "
      "tested how chunk sizes and similarity thresholds affected answer quality."]),
]:
    t = Table([[Paragraph("<b>" + name + "</b>", sJob), Paragraph(period, sJobR)]], colWidths=[417, 110])
    t.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                           ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]))
    story.append(t)
    if tech:
        story.append(Paragraph("Tech: " + tech, sTech))
    for b in bullets:
        story.append(Paragraph(b, sBullet, bulletText="-"))

heading("EDUCATION &amp; LANGUAGES")
story.append(Paragraph(
    "<b>Master's in Artificial Intelligence</b>, University of Jyvaskyla (08/2025 - Present, expected "
    "May 2027). Thesis: LLM-assisted validation for multi-objective optimization in forest planning.<br/>"
    "<b>Bachelor of Computer Science (Software Engineering)</b>, Kabul University (2017 - 2021).<br/>"
    "<b>Languages:</b> English (Fluent) | Finnish (A1, actively learning) | Persian (Native)", sBody))

doc = SimpleDocTemplate(
    OUT, pagesize=A4,
    leftMargin=12 * mm, rightMargin=12 * mm, topMargin=9 * mm, bottomMargin=8 * mm,
    title="Ahmad Samim Hamza Resume", author="Ahmad Samim Hamza",
)
from reportlab.pdfgen.canvas import Canvas


class AsciiCanvas(Canvas):
    def __init__(self, *args, **kwargs):
        kwargs["pageCompression"] = 0
        super().__init__(*args, **kwargs)


doc.build(story, canvasmaker=AsciiCanvas)

# Strip ReportLab's 4-byte binary marker (same length, offsets unchanged)
# so the file is pure ASCII / valid UTF-8 text.
with open(OUT, "r+b") as f:
    data = f.read()
    fixed = bytes(b if b < 128 else 32 for b in data)
    assert len(fixed) == len(data) and all(b < 128 for b in fixed)
    f.seek(0)
    f.write(fixed)
print("wrote", os.path.normpath(OUT))
