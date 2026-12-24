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

sName = ParagraphStyle("name", fontName="Helvetica-Bold", fontSize=18, leading=21, alignment=1)
sTitle = ParagraphStyle("title", fontName="Helvetica", fontSize=10.5, leading=13, alignment=1)
sContact = ParagraphStyle("contact", fontName="Helvetica", fontSize=8.8, leading=12, alignment=1)
sAvail = ParagraphStyle("avail", fontName="Helvetica-Bold", fontSize=8.8, leading=12, alignment=1)
sH = ParagraphStyle("h", fontName="Helvetica-Bold", fontSize=10, leading=12, spaceBefore=7, spaceAfter=3)
sBody = ParagraphStyle("body", fontName="Helvetica", fontSize=8.8, leading=11.5, spaceAfter=4)
sBullet = ParagraphStyle("bullet", parent=sBody, leftIndent=11, bulletIndent=2, spaceAfter=2)
sJob = ParagraphStyle("job", fontName="Helvetica-Bold", fontSize=9.2, leading=11.6)
sJobR = ParagraphStyle("jobr", parent=sJob, fontName="Helvetica", alignment=2)
sSub = ParagraphStyle("sub", fontName="Helvetica-Oblique", fontSize=8.8, leading=11.2)
sSubR = ParagraphStyle("subr", parent=sSub, alignment=2)
sTech = ParagraphStyle("tech", fontName="Helvetica", fontSize=8.3, leading=10.6, spaceAfter=2)

story = []


def heading(text):
    story.append(Paragraph(text, sH))
    story.append(HRFlowable(width="100%", thickness=0.6, spaceAfter=4))


def job(role, period, org, place, bullets):
    t = Table(
        [[Paragraph(role, sJob), Paragraph(period, sJobR)],
         [Paragraph(org, sSub), Paragraph(place, sSubR)]],
        colWidths=[412, 110],
    )
    t.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                           ("TOPPADDING", (0, 0), (-1, -1), 0),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]))
    story.append(Spacer(1, 3))
    story.append(t)
    for b in bullets:
        story.append(Paragraph(b, sBullet, bulletText="-"))


story.append(Paragraph("Ahmad Samim Hamza", sName))
story.append(Paragraph("Software Engineer | Applied AI", sTitle))
story.append(Spacer(1, 3))
story.append(Paragraph(
    '<a href="mailto:samim.hamza7@gmail.com">samim.hamza7@gmail.com</a> | +358 449543211 | '
    'Jyvaskyla, Finland | <a href="https://samimhamza.com">samimhamza.com</a>', sContact))
story.append(Paragraph(
    '<a href="https://www.linkedin.com/in/ahmadsamimhamza/">linkedin.com/in/ahmadsamimhamza</a> | '
    '<a href="https://github.com/samimhamza">github.com/samimhamza</a>', sContact))
story.append(Spacer(1, 4))
story.append(Paragraph(
    "Open to full-time, trainee, and part-time roles. Based in Jyvaskyla and able to relocate "
    "within Finland; no employer sponsorship needed.", sAvail))

heading("ABOUT ME")
story.append(Paragraph(
    "Software Engineer specializing in Applied AI and Master's student in Artificial Intelligence at the "
    "University of Jyvaskyla (expected May 2027), with 5 years of experience building web applications, "
    "backend APIs, and internal business systems. At Konecranes, I built and evaluated a proof-of-concept "
    "RAG and multi-agent knowledge assistant on AWS (Bedrock, LangGraph, LangChain) behind a Next.js and "
    "FastAPI application with PostgreSQL feedback storage and CloudWatch monitoring; the POC was documented "
    "and handed over, and was not taken into production use. Earlier in my career, I led an 8-person "
    "engineering team building Dara.af and developed production ERP and logistics systems. My core stack "
    "includes Python, TypeScript, React, Next.js, FastAPI, NestJS, Laravel, PostgreSQL, and AWS.", sBody))

heading("SKILLS")
for label, items in [
    ("Applied AI, RAG &amp; Multi-Agent Systems",
     "RAG | Corrective RAG (CRAG) | Multi-Agent Systems | Agentic Workflows | LangGraph | LangChain | "
     "AWS Bedrock (Agents &amp; AgentCore) | Hybrid Search (BM25 + Dense Vectors) | Reciprocal Rank Fusion "
     "(RRF) | Cross-Encoder Reranking | Vector Stores (Qdrant, ChromaDB, S3) | LLM Evaluation"),
    ("Backend &amp; Data Engineering",
     "Python (FastAPI, AsyncIO) | TypeScript/JavaScript (NestJS, Node.js, Express) | PostgreSQL (Schema "
     "Design, Query Optimization, pgvector) | PHP (Laravel, Filament, Livewire) | REST APIs | MySQL | "
     "SQLite | Redis"),
    ("Frontend Engineering",
     "Next.js | React | TypeScript | Tailwind CSS | Material UI | Mantine | WebSockets | Vue.js | Nuxt.js"),
    ("Cloud &amp; DevOps",
     "AWS (Bedrock, ECS, Amplify, RDS, S3, CloudWatch) | Docker | CI/CD Pipelines (GitHub Actions) | Linux"),
    ("AI-Assisted Development", "Claude Code | Cursor | Antigravity"),
    ("Academic Coursework &amp; Research",
     "Semantic Web (Ontologies, RDF, OWL, SPARQL) | PyTorch | scikit-learn | Multi-Objective Optimization | "
     "Kubernetes"),
]:
    story.append(Paragraph("<b>%s:</b> %s" % (label, items), sBody))

heading("WORK EXPERIENCE")
job("Software Development Specialist (AI/ML) - Fixed-Term Summer Contract", "05/2026 - 08/2026",
    "Konecranes", "Hyvinkaa, Finland", [
        "Built a proof-of-concept knowledge assistant for searching technical documents in PDF, XML, and "
        "XLSX formats indexed in S3.",
        "Tested and compared three RAG architectures using AWS Bedrock (Agents &amp; AgentCore), LangChain, "
        "and LangGraph, connecting them to a shared Next.js and FastAPI web application, and evaluated "
        "retrieval quality and query latency.",
        "Implemented a supervisor/collaborator multi-agent workflow to break down multi-step technical "
        "queries across internal knowledge sources.",
        "Used PostgreSQL (AWS RDS) for accounts, chat sessions, and a human feedback pipeline for "
        "comparing answers across the three RAG setups during evaluation.",
        "Ran the POC in an AWS evaluation environment (Amplify, ECS, RDS) and used CloudWatch logs and "
        "error tracking to troubleshoot retrieval quality and latency bottlenecks.",
        "Documented the architecture, evaluation findings, limitations, and what production use would "
        "require, and handed everything over at the end of the contract. The POC was not taken into "
        "production use.",
    ])
job("Senior Software Engineer", "05/2024 - 07/2025", "Ramaki Group of Companies", "Kabul, Afghanistan", [
    "Led an 8-person engineering team building Dara.af, an e-commerce platform supporting hundreds of "
    "product listings and daily customer orders using Laravel, PostgreSQL, React, and Next.js.",
    "Designed and optimized normalized PostgreSQL database schemas for orders, inventory, and merchant "
    "catalogs.",
    "Developed RESTful APIs and frontend features, and wrote automated unit, integration, and feature "
    "tests to prevent checkout and stock regressions.",
    "Reviewed pull requests, set team coding standards, and mentored junior developers.",
])
job("Software Engineer", "09/2022 - 04/2024", "Peace Global Logistics", "Kabul, Afghanistan", [
    "Built core ERP modules for international logistics, shipment tracking, warehouse inventory, HR, and "
    "finance using NestJS, React, Next.js, and PostgreSQL.",
    "Designed relational database schemas around real-world shipment milestones and optimized SQL queries "
    "for operational reporting across high-volume shipment tables.",
    "Created reusable React and Tailwind CSS components, working closely with logistics and finance staff "
    "to replace manual spreadsheets with tested web workflows.",
])
job("Instructor (Python &amp; Machine Learning)", "04/2022 - 10/2022", "Kabul University",
    "Kabul, Afghanistan", [
        "Taught introductory Python programming and machine learning basics (data preprocessing, model "
        "training, and evaluation) to first- and second-year undergraduate students.",
    ])
job("Full-Stack Developer", "07/2021 - 09/2022", "Smart Friqi", "Kabul, Afghanistan", [
    "Built ERP modules and administration dashboards using Laravel, Nuxt.js, and PostgreSQL, and added "
    "real-time status updates using WebSockets.",
])
job("Web Developer", "05/2021 - 07/2021", "TwistedBits ICT", "Kabul, Afghanistan", [
    "Built two internal management information systems using PHP, JavaScript, Laravel, and Vue.js as part "
    "of a small development team.",
])

heading("PROJECTS")
for name, period, tech, bullets in [
    ("Konecranes RAG Knowledge Assistant (Proof of Concept)", "05/2026 - 08/2026",
     "Python, FastAPI, Next.js, PostgreSQL, AWS Bedrock, LangChain, LangGraph, RAG, AWS (Amplify, ECS, "
     "RDS, CloudWatch)",
     ["Proof-of-concept knowledge assistant for searching technical documents (XML, PDF, XLSX). Built a "
      "switchable backend to compare three RAG pipelines behind a shared Next.js and FastAPI interface, "
      "with multi-agent task routing and PostgreSQL feedback storage, evaluated in an AWS environment and "
      "documented for handover. Not taken into production use."]),
    ("CRAG Hybrid Retriever - Open-Source Python Retrieval Library", "2026",
     "Python, RAG, Corrective RAG (CRAG), BM25, Dense Vector Search, Reciprocal Rank Fusion (RRF), "
     "FlashRank (ONNX), Pydantic, Pytest, GitHub Actions",
     ["Open-source Python library combining BM25 keyword search and dense vector search via Reciprocal "
      "Rank Fusion (RRF) so queries match both exact technical codes and semantic meaning without manual "
      "weight tuning.",
      "Added lightweight ONNX cross-encoder reranking (FlashRank), relevance grading to filter out "
      "low-confidence passages before LLM generation, IR evaluation metrics (Precision@K, Recall@K, MRR, "
      "NDCG@K), and automated GitHub Actions CI (Pytest, Ruff, Mypy)."]),
    ("Freight Forwarding &amp; Logistics ERP System (amirsahra.com)", "08/2026 - 10/2026",
     "PHP, Laravel, Filament, Livewire, PostgreSQL, Tailwind CSS, Spatie PDF, PHPUnit",
     ["Web-based logistics and billing system built for an international freight forwarder, handling "
      "Master/House Bills of Lading, container manifests, server-side PDF invoice generation, and balance "
      "tracking with PHPUnit test coverage."]),
    ("Dara.af E-Commerce Platform (dara.af)", "05/2024 - 07/2025",
     "Laravel, PostgreSQL, React, Next.js, REST APIs",
     ["Led an 8-engineer team building a production e-commerce marketplace with product catalogs, order "
      "tracking, merchant administration, PostgreSQL schema design, and automated checkout tests."]),
    ("PGL ERP System (pglsystem.com)", "09/2022 - 04/2024",
     "NestJS, React, Next.js, PostgreSQL, Tailwind CSS, REST APIs",
     ["Internal ERP system managing international shipments, customs clearance, warehouse stock, HR, and "
      "finance workflows across company departments."]),
]:
    t = Table([[Paragraph(name, sJob), Paragraph(period, sJobR)]], colWidths=[412, 110])
    t.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                           ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]))
    story.append(t)
    story.append(Paragraph("Tech: " + tech, sTech))
    for b in bullets:
        story.append(Paragraph(b, sBullet, bulletText="-"))

heading("EDUCATION")
job("Master's Degree in Artificial Intelligence", "08/2025 - Present", "University of Jyvaskyla",
    "Jyvaskyla, Finland",
    ["Currently in progress (Expected May 2027). Master's Thesis: Exploring LLM-assisted validation for "
     "multi-objective optimization in Finnish forest planning."])
job("Bachelor of Computer Science (Software Engineering)", "2017 - 2021", "Kabul University",
    "Kabul, Afghanistan", [])

heading("LANGUAGE SKILLS")
story.append(Paragraph("English (Fluent) &nbsp;&nbsp;|&nbsp;&nbsp; Finnish (A1, actively learning) "
                       "&nbsp;&nbsp;|&nbsp;&nbsp; Persian (Native)", sBody))

doc = SimpleDocTemplate(
    OUT, pagesize=A4,
    leftMargin=13 * mm, rightMargin=13 * mm, topMargin=11 * mm, bottomMargin=10 * mm,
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
