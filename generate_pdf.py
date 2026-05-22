"""Generate a professional A4 resume PDF using ReportLab."""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT

OUTPUT = "Nandakishor_Portfolio.pdf"

INDIGO  = colors.HexColor("#3f51b5")
DARK    = colors.HexColor("#1a1a1a")
MUTED   = colors.HexColor("#666666")
LIGHT   = colors.HexColor("#f5f5f5")
BADGE   = colors.HexColor("#f39c12")

def style(name, **kw):
    defaults = dict(fontName="Helvetica", fontSize=9, leading=13,
                    textColor=DARK, spaceAfter=0, spaceBefore=0)
    defaults.update(kw)
    return ParagraphStyle(name, **defaults)

S_NAME      = style("name",    fontName="Helvetica-Bold", fontSize=20, leading=24, textColor=DARK)
S_TAGLINE   = style("tagline", fontSize=9, textColor=MUTED)
S_CONTACT   = style("contact", fontSize=8, textColor=MUTED, alignment=TA_CENTER)
S_H2        = style("h2",      fontName="Helvetica-Bold", fontSize=8, textColor=INDIGO,
                    spaceBefore=8, spaceAfter=3, textTransform="uppercase", tracking=1.2)
S_BODY      = style("body",    fontSize=9, leading=13, textColor=DARK, spaceAfter=2)
S_BOLD      = style("bold",    fontName="Helvetica-Bold", fontSize=9.5, textColor=DARK)
S_DATE      = style("date",    fontSize=8, textColor=MUTED, alignment=TA_RIGHT)
S_COMPANY   = style("co",      fontSize=8.5, textColor=INDIGO, spaceAfter=3)
S_STACK     = style("stack",   fontSize=8, textColor=INDIGO, spaceAfter=2)
S_BULLET    = style("bullet",  fontSize=9, leading=13, leftIndent=12, bulletIndent=0,
                    textColor=DARK, spaceAfter=1)

def bullet(text):
    return Paragraph(f"•&nbsp;&nbsp;{text}", S_BULLET)

def hr():
    return HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#e0e0e0"),
                      spaceAfter=4, spaceBefore=0)

def section(title):
    return [
        Spacer(1, 0.15*cm),
        Paragraph(title, S_H2),
        HRFlowable(width="100%", thickness=1.2, color=INDIGO, spaceAfter=5),
    ]

def job_row(title, date):
    data = [[Paragraph(title, S_BOLD), Paragraph(date, S_DATE)]]
    t = Table(data, colWidths=["75%", "25%"])
    t.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING",  (0,0),(-1,-1), 0),
        ("RIGHTPADDING", (0,0),(-1,-1), 0),
        ("TOPPADDING",   (0,0),(-1,-1), 0),
        ("BOTTOMPADDING",(0,0),(-1,-1), 0),
    ]))
    return t

def badge(text):
    data = [[Paragraph(f"<font color='white'><b>{text}</b></font>", style("b", fontSize=7))]]
    t = Table(data, colWidths=[1.8*cm])
    t.setStyle(TableStyle([
        ("BACKGROUND",   (0,0),(0,0), BADGE),
        ("ROUNDEDCORNERS", [3]),
        ("TOPPADDING",   (0,0),(0,0), 2),
        ("BOTTOMPADDING",(0,0),(0,0), 2),
        ("LEFTPADDING",  (0,0),(0,0), 5),
        ("RIGHTPADDING", (0,0),(0,0), 5),
    ]))
    return t

def skills_table(rows):
    data = [[
        Paragraph(f"<b>{cat}</b>", style("sc", fontSize=8.5, textColor=MUTED)),
        Paragraph(val, S_BODY)
    ] for cat, val in rows]
    t = Table(data, colWidths=[3.5*cm, None])
    t.setStyle(TableStyle([
        ("VALIGN",       (0,0),(-1,-1), "TOP"),
        ("LEFTPADDING",  (0,0),(-1,-1), 0),
        ("RIGHTPADDING", (0,0),(-1,-1), 4),
        ("TOPPADDING",   (0,0),(-1,-1), 3),
        ("BOTTOMPADDING",(0,0),(-1,-1), 3),
        ("LINEBELOW",    (0,0),(-1,-2), 0.5, colors.HexColor("#f0f0f0")),
    ]))
    return t


def build():
    doc = SimpleDocTemplate(
        OUTPUT, pagesize=A4,
        leftMargin=1.8*cm, rightMargin=1.8*cm,
        topMargin=1.6*cm, bottomMargin=1.6*cm,
    )

    story = []

    # ── Header ────────────────────────────────────────────────
    story.append(Paragraph("Nandakishor R Jahagirdar", S_NAME))
    story.append(Spacer(1, 0.1*cm))
    story.append(Paragraph("Software Engineer &nbsp;&middot;&nbsp; Python · LLMs · Cloud-Native &nbsp;&middot;&nbsp; 7 Years", S_TAGLINE))
    story.append(Spacer(1, 0.15*cm))
    story.append(Paragraph(
        "nkishor.jahagirdar@gmail.com &nbsp;&nbsp;|&nbsp;&nbsp; "
        "linkedin.com/in/nandakishor-jahagirdar &nbsp;&nbsp;|&nbsp;&nbsp; "
        "Bengaluru, India &nbsp;&nbsp;|&nbsp;&nbsp; +91-8971852157",
        S_CONTACT
    ))
    story.append(HRFlowable(width="100%", thickness=2, color=INDIGO, spaceAfter=6, spaceBefore=6))

    # ── Summary ───────────────────────────────────────────────
    story += section("Professional Summary")
    story.append(Paragraph(
        "Software Engineer with <b>7 years of experience</b> building AI-powered developer tools and "
        "cloud-native backend systems. At Mavenir, built an AI-powered Code Review Agent using GitHub Copilot — "
        "automated PR analysis and feedback adopted by <b>3,000+ engineers globally</b>. Works at the "
        "intersection of AI and backend engineering, leveraging LLMs and automation to solve real engineering "
        "problems at scale. Strong foundation in Python, OOP, REST APIs, and distributed systems.",
        S_BODY
    ))

    # ── Experience ────────────────────────────────────────────
    story += section("Professional Experience")

    story.append(job_row("Member of Technical Staff – III", "Aug 2022 – Present"))
    story.append(Paragraph("Mavenir Private Limited, Bengaluru", S_COMPANY))
    for b in [
        "Built <b>AI-powered Bitbucket Code Review Agent</b> using GitHub Copilot API — automated deep PR analysis, inline feedback & summary reports, adopted by <b>3,000+ engineers</b> company-wide.",
        "Designed <b>LBS (Location Based Service)</b> for emergency number translation across 2G/3G/4G/5G networks, deployed as a containerized Kubernetes application.",
        "Developed <b>DBDS</b> using Python multithreading to concurrently fetch subscriber data from multiple DB tables, merging into analytics-ready CSVs.",
        "Built Couchbase provisioning pipelines with validation and normalization modules for bulk short-code number ingestion.",
    ]:
        story.append(bullet(b))
    story.append(Spacer(1, 0.2*cm))

    story.append(job_row("Software Development Engineer – II", "Jun 2020 – Aug 2022"))
    story.append(Paragraph("Cloud Collab Technologies Private Limited, Bengaluru", S_COMPANY))
    for b in [
        "Built <b>Migration Controller</b> for enterprise voicemail migrations — batch processing & FTP ingestion pipeline scaled to <b>75,000+ records/hour</b>.",
        "Engineered email parsing engine using MIME and RFC-822 standards for structured data extraction during large-scale cloud migrations.",
        "Worked across AWS, Python, REST APIs, Couchbase & ScyllaDB; handled customer escalations and production incidents.",
    ]:
        story.append(bullet(b))
    story.append(Spacer(1, 0.2*cm))

    story.append(job_row("Research & Development Engineer", "Nov 2018 – Apr 2020"))
    story.append(Paragraph("Ekinops Network India Private Limited, Bengaluru", S_COMPANY))
    for b in [
        "Developed features for <b>One Manage</b>, a network management suite for CPE configuration and health monitoring using SYSLOG and SNMP protocols.",
        "Built automation scripts and REST API integrations for network diagnostics across distributed CPE devices.",
    ]:
        story.append(bullet(b))

    # ── Projects ──────────────────────────────────────────────
    story += section("Key Projects")

    projects = [
        (
            "Smart Document Q&A Assistant",
            "In Progress",
            "Python · LangChain · RAG · ChromaDB · sentence-transformers · FastAPI · Gradio · Docker · HuggingFace Spaces",
            "End-to-end AI application — upload any PDF, ask questions in plain English, get intelligent answers. "
            "Full RAG pipeline: PDF extraction → chunking → vector embeddings → ChromaDB → LLM answer generation → Gradio UI. Deployed on HuggingFace Spaces.",
        ),
        (
            "AI-Powered Bitbucket Code Review Agent",
            None,
            "Python · GitHub Copilot API · REST APIs · Bitbucket",
            "End-to-end automated PR review pipeline using GitHub Copilot. Performs deep code analysis, inline feedback, "
            "and summary reports for every PR. Adopted by <b>3,000+ engineers at Mavenir</b>.",
        ),
        (
            "LBS – Location Based Service",
            None,
            "Python · Couchbase · Kubernetes · 2G/3G/4G/5G",
            "Carrier-grade service for emergency number translation across multi-generation telecom networks. "
            "Modular architecture: validation, normalization, and DB gateway. Deployed as a containerized Kubernetes application.",
        ),
        (
            "Migration Controller",
            None,
            "Python · AWS · Couchbase · ScyllaDB · MIME · RFC-822",
            "Full voicemail migration lifecycle — batch processing, FTP ingestion, MIME/RFC-822 parsing, and error handling. "
            "Scaled to <b>75,000+ records/hour</b> across enterprise clients.",
        ),
    ]

    for name, wip, stack, desc in projects:
        if wip:
            row = [[Paragraph(f"<b>{name}</b>", S_BOLD), badge(wip)]]
            t = Table(row, colWidths=[None, 2*cm])
            t.setStyle(TableStyle([
                ("VALIGN",       (0,0),(-1,-1), "MIDDLE"),
                ("LEFTPADDING",  (0,0),(-1,-1), 0),
                ("RIGHTPADDING", (0,0),(-1,-1), 0),
                ("TOPPADDING",   (0,0),(-1,-1), 0),
                ("BOTTOMPADDING",(0,0),(-1,-1), 0),
            ]))
            story.append(t)
        else:
            story.append(Paragraph(f"<b>{name}</b>", S_BOLD))
        story.append(Paragraph(stack, S_STACK))
        story.append(Paragraph(desc, S_BODY))
        story.append(Spacer(1, 0.15*cm))

    # ── Skills ────────────────────────────────────────────────
    story += section("Technical Skills")
    story.append(skills_table([
        ("Languages",       "Python, Shell Script"),
        ("AI & LLMs",       "LLMs, RAG, LangChain, GitHub Copilot, sentence-transformers, ChromaDB, HuggingFace"),
        ("Backend & Cloud", "REST APIs, FastAPI, Kubernetes, Docker, AWS, Linux"),
        ("Databases",       "Couchbase, ScyllaDB, MySQL, MariaDB"),
        ("Concepts",        "OOP, Multithreading, Microservices, Distributed Systems, System Design, Agile"),
        ("Tools",           "Git, Pandas, Gradio, JSON"),
        ("Familiar With",   "C++"),
    ]))

    # ── Education ─────────────────────────────────────────────
    story += section("Education")
    story.append(job_row("Bachelor of Engineering — Computer Science", "2016"))
    story.append(Paragraph(
        "BLDEA's P.G Halakatti College of Engineering & Technology &nbsp;·&nbsp; Visvesvaraya Technological University",
        S_COMPANY
    ))

    doc.build(story)
    print(f"PDF generated: {OUTPUT}")


if __name__ == "__main__":
    build()
