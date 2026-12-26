from pathlib import Path
from xml.sax.saxutils import escape
import pandas as pd

from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer,
    PageBreak, Table, TableStyle, Preformatted, KeepTogether
)
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4

ROOT = Path.cwd()
REPORTS = ROOT / "reports"
OUTPUTS = ROOT / "outputs"

styles = getSampleStyleSheet()

navy = colors.HexColor("#0F172A")
teal = colors.HexColor("#0891B2")
grey = colors.HexColor("#475569")

styles["Title"].textColor = navy
styles["Heading1"].textColor = navy
styles["Heading2"].textColor = teal
styles["BodyText"].fontSize = 10
styles["BodyText"].leading = 12

styles.add(ParagraphStyle(
    name="CoverTitle",
    fontName="Helvetica-Bold",
    fontSize=32,
    leading=39,
    textColor=navy,
    alignment=TA_CENTER
))

styles.add(ParagraphStyle(
    name="CoverSubtitle",
    fontSize=15,
    leading=22,
    textColor=teal,
    alignment=TA_CENTER
))

styles.add(ParagraphStyle(
    name="SmallCell",
    fontSize=8,
    leading=11,
    textColor=navy
))

styles.add(ParagraphStyle(
    name="QueryCode",
    fontName="Courier",
    fontSize=7.5,
    leading=10,
    backColor=colors.HexColor("#F1F5F9"),
    borderPadding=7
))

styles.add(ParagraphStyle(
    name="MemoBody",
    fontSize=9,
    leading=12,
    spaceAfter=5
))

story = []

def para(text, style="BodyText"):
    story.append(Paragraph(escape(str(text)), styles[style]))
    story.append(Spacer(1, 3))

def heading(text):
    para(text, "Heading1")

def make_table(rows, widths):
    formatted = [
        [
            Paragraph(escape(str(value)), styles["SmallCell"])
            for value in row
        ]
        for row in rows
    ]

    table = Table(
        formatted,
        colWidths=widths,
        repeatRows=1
    )

    table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,0),
         colors.HexColor("#CFFAFE")),
        ("ROWBACKGROUNDS", (0,1), (-1,-1),
         [colors.white, colors.HexColor("#F8FAFC")]),
        ("VALIGN", (0,0), (-1,-1), "TOP"),
        ("BOTTOMPADDING", (0,0), (-1,-1), 7),
        ("TOPPADDING", (0,0), (-1,-1), 7),
        ("LINEBELOW", (0,0), (-1,0), 1, teal)
    ]))

    story.append(table)
    story.append(Spacer(1, 12))

def render_markdown(text):
    lines = text.splitlines()
    i = 0

    while i < len(lines):
        line = lines[i].strip()

        if line.startswith("|"):
            rows = []

            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [
                    x.strip()
                    for x in lines[i].strip().strip("|").split("|")
                ]

                if not all(
                    set(x) <= set("-: ") for x in cells
                ):
                    rows.append(cells)

                i += 1

            if rows:
                make_table(rows, [475 / len(rows[0])] * len(rows[0]))

            continue

        if line.startswith("### "):
            para(line[4:], "Heading2")
        elif line.startswith("## "):
            heading(line[3:])
        elif line.startswith("# "):
            para(line[2:], "Title")
        elif line.startswith("- "):
            para("- " + line[2:])
        elif line:
            para(line.replace("**", ""))

        i += 1

# Cover page

story.append(Spacer(1, 120))

para("ZIP PTO".replace(" ", "").title(), "CoverTitle")
para("Night Owl Intelligence", "CoverTitle")

story.append(Spacer(1, 18))

para(
    "Beyond Midnight. Driven by Data.",
    "CoverSubtitle"
)

story.append(Spacer(1, 45))

para("India AI Open | Round 2", "CoverSubtitle")
para("Data Analyst (Gen AI) - Build", "CoverSubtitle")

story.append(Spacer(1, 35))

para("Prepared by Rohit Dandge", "CoverSubtitle")
para("December 2026", "CoverSubtitle")

story.append(PageBreak())

# Main business report

report = (REPORTS / "business_report.md").read_text(
    encoding="utf-8-sig"
)

render_markdown(report)


story.append(PageBreak())

heading("Extended Experiment Statistical Evidence")

para("Randomization and Baseline Balance", "Heading2")

para(
    "The experiment assigned 20,902 customers to control "
    "and 21,098 to free delivery. The allocation chi-square "
    "test returned p = 0.3389, showing no significant "
    "departure from the intended 50:50 allocation."
)

para(
    "All customers were assigned on 28 September 2026. "
    "Pre-launch standardized mean differences were small "
    "for order frequency, GMV and purchase rate."
)

make_table([
    ["Baseline metric", "SMD", "P-value"],
    ["Order frequency", "-0.0021", "0.8257"],
    ["GMV per customer", "-0.0061", "0.5337"],
    ["Purchase rate", "0.0306", "0.0017"]
], [235, 120, 120])

para(
    "Baseline purchase rate differed statistically, but "
    "the standardized difference was small. Allocation "
    "and balance checks support, but do not prove, "
    "successful randomization."
)

para("Treatment Effects and Confidence Intervals", "Heading2")

make_table([
    ["Metric", "Absolute effect", "95% CI", "P-value"],
    ["Orders per assigned user", "+0.0966",
     "[0.0670, 0.1262]", "1.66e-10"],
    ["Purchase conversion", "+0.35 pp",
     "[-0.43, 1.14] pp", "0.3773"],
    ["Gross AOV", "+INR 0.99",
     "[-4.21, 6.19]", "0.7081"],
    ["Contribution per assigned user", "-INR 12.48",
     "[-14.16, -10.80]", "5.50e-48"]
], [155, 105, 130, 85])

para(
    "Order frequency and contribution margin were evaluated "
    "at the assigned-customer level, including customers "
    "with zero night orders. Conversion used a chi-square "
    "test. AOV uncertainty used a customer-level delta "
    "method to account for clustered orders."
)

para(
    "Contribution margin excludes shared fixed store costs. "
    "The treatment increased demand but reduced commercial "
    "value per assigned customer."
)

para("Novelty Effect", "Heading2")

para(
    "Weekly frequency lift declined from 36.57% in week one "
    "to -0.03% in week eight. The early-versus-late "
    "difference in weekly frequency change was -0.0222 "
    "orders per assigned user, with a 95% confidence "
    "interval of [-0.0279, -0.0165] and p = 2.35e-14."
)

para(
    "The early and late windows were selected after "
    "inspecting the results. This finding is exploratory "
    "and requires independent confirmation."
)


# Data cleaning audit

story.append(PageBreak())

heading("Data Quality and Cleaning Audit")

audit = pd.read_csv(
    OUTPUTS / "data_cleaning_audit.csv"
)

rows = [
    ["Issue", "Affected", "Before", "After", "Resolution"]
]

for _, r in audit.iterrows():
    rows.append([
        r["issue"],
        f'{r["rows_affected"]:,}',
        f'{r["rows_before"]:,}',
        f'{r["rows_after"]:,}',
        r["fix"]
    ])

make_table(rows, [100, 48, 48, 48, 231])

para(
    "Raw UTC records and timestamp-cleaning counts refer "
    "to different processing stages. Missing promotional "
    "codes were retained as optional values."
)

# Mandatory answer table

story.append(PageBreak())

heading("Mandatory Business Questions")

para(
    "All answers below are taken directly from the "
    "exported analytical answer table."
)

answers = pd.read_csv(
    OUTPUTS / "business_answers.csv"
)

assert len(answers) == 12
assert answers["question_number"].nunique() == 12

for _, r in answers.iterrows():
    question_start = len(story)

    para(
        f'Question {r["question_number"]}',
        "Heading2"
    )

    para(r["business_question"])

    story.append(Paragraph(
        "<b>Answer:</b> " + escape(str(r["answer"])),
        styles["BodyText"]
    ))

    story.append(Spacer(1, 8))

    para("Python query:")

    story.append(Preformatted(
        str(r["query"]).strip(),
        styles["QueryCode"],
        maxLineLength=90
    ))

    story.append(Spacer(1, 10))
    question_block = story[question_start:]
    del story[question_start:]
    story.append(KeepTogether(question_block))

# AI judgment

story.append(PageBreak())

heading("AI Judgment and Verification")

para("Where AI helped", "Heading2")

para(
    "ChatGPT provided substantial assistance with project "
    "planning, Python code generation, data cleaning logic, "
    "statistical analysis, dashboard development, debugging "
    "and report drafting."
)

para("How the work was checked", "Heading2")

para(
    "The generated code was executed locally. Notebook "
    "outputs, row counts, exported summaries and dashboard "
    "results were reviewed during development. Financial "
    "definitions were compared against the supplied cost sheet."
)

para("A specific AI mistake", "Heading2")

para(
    "During development, AI introduced unnecessary uncertainty about the refund "
    "treatment in contribution margin despite the explicit "
    "accounting definition. The supplied cost sheet explicitly "
    "defines net revenue as 22 percent of (GMV minus discount), "
    "plus delivery fee. Applying an additional refund "
    "deduction would depart from the prescribed definition."
)

para(
    "The formula was retained after checking the original "
    "cost sheet. Refunds were accounted for separately in "
    "net GMV and refund-rate calculations."
)

para("Human accountability", "Heading2")

para(
    "AI-generated code and interpretations require human "
    "review. Statistical significance does not establish "
    "commercial viability, and exploratory findings should "
    "not be presented as confirmatory evidence."
)

# One-page CFO memo

story.append(PageBreak())

heading("CFO Decision Memo")

para("To: Chief Financial Officer, Zippto", "MemoBody")
para("From: Rohit Dandge", "MemoBody")
para("Subject: Night Owl investment decision", "MemoBody")

para("Decision", "Heading2")

para(
    "Continue selectively and optimize operations. "
    "Do not approve unconditional expansion or permanent "
    "blanket free delivery.",
    "MemoBody"
)

para("Three pieces of evidence", "Heading2")

para(
    "1. Customer demand: Night orders represent 16.89% "
    "of post-launch demand, with an 85.72% repeat rate.",
    "MemoBody"
)

para(
    "2. Financial performance: Night contribution margin "
    "is INR -21.52 per order, producing an approximate "
    "INR 6.32 lakh contribution loss over 56 nights.",
    "MemoBody"
)

para(
    "3. Experiment: Free delivery increased order frequency "
    "by 14.85%, but contribution per assigned customer "
    "declined by 30.96% before shared fixed costs.",
    "MemoBody"
)

para("City-level decisions", "Heading2")

make_table([
    ["City", "Decision"],
    ["Bengaluru", "Optimize and continue"],
    ["Mumbai", "Continue conditionally"],
    ["Hyderabad", "Reassess operating viability"],
    ["Gurugram", "Reassess operating viability"]
], [150, 325])

para("Risks", "Heading2")

para(
    "Promotional novelty may fade. Demand may remain below "
    "break-even. Lower basket values and elevated refund "
    "rates may constrain profitability. Eight weeks of "
    "post-launch evidence may not represent long-term demand.",
    "MemoBody"
)

para("Management action", "Heading2")

para(
    "Monitor weekly contribution margin, optimize rider "
    "utilization, test minimum-basket incentives and "
    "reassess city-level performance over the next 90 days. "
    "Expand only after sustainable economics are demonstrated.",
    "MemoBody"
)

# Page design

def decorate(canvas, doc):
    width, height = A4

    canvas.setFillColor(navy)
    canvas.rect(0, height - 12, width, 12, fill=1, stroke=0)

    canvas.setStrokeColor(teal)
    canvas.line(55, 42, width - 55, 42)

    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(grey)

    canvas.drawString(
        55, 28,
        "Zippto | Night Owl Intelligence"
    )

    canvas.drawRightString(
        width - 55, 28,
        f"Page {doc.page}"
    )

pdf_path = REPORTS / "Zippto_Night_Owl_Final_Report.pdf"

doc = SimpleDocTemplate(
    str(pdf_path),
    pagesize=A4,
    rightMargin=60,
    leftMargin=60,
    topMargin=48,
    bottomMargin=55,
    title="Zippto Night Owl Intelligence",
    author="Rohit Dandge"
)

doc.build(
    story,
    onFirstPage=decorate,
    onLaterPages=decorate
)

print("Final PDF report created successfully.")
print("Location:", pdf_path)
print("Size (KB):", round(pdf_path.stat().st_size / 1024, 2))
