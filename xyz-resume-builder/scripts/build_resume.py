#!/usr/bin/env python3
"""Build a resume PDF in the XYZ Resume Builder house format.

Usage:
    python3 build_resume.py resume.json output.pdf

Layout (top to bottom):
    Name (centered, bold)
    Contact line (centered; items separated by " | "; items with a url become links)
    SUMMARY      up to 2 lines, only if the user asked for one
    EXPERIENCE   per job:
                   Company (bold) ............................ Dates (bold, right)
                   Title (italic) ............................ Location (bold, right)
                   Focus line (bold italic, "Area: one-line impact", one per group)
                   • bullets (left-aligned, no end period)
    SKILLS       one line per bold label. Technical builders (engineers, data
                 scientists, researchers): 3-4 category lines, e.g. "Generative AI:",
                 "LLMOps:", "Machine Learning:", "Cloud and Data:". Analysts,
                 strategy, ops, business roles: "Expertise:" and "Tools:".
    EDUCATION    Degree - School (bold) ...................... Date (bold, right)

Font: Liberation Serif if installed, otherwise Times (same metrics).
Prints the page count when done so the caller can trim bullets to fit.

JSON shape:
{
  "name": "First Last",
  "contact": [{"text": "(555) 555-5555"}, {"text": "me@mail.com", "url": "mailto:me@mail.com"},
              {"text": "LinkedIn", "url": "https://linkedin.com/in/me"}, {"text": "City, ST"}],
    "experience": [
    {"company": "Company", "dates": "Mar 2025 – Present", "title": "Job Title", "location": "City, ST",
     "groups": [{"heading": "Area: one-line focus with the headline number", "bullets": ["...", "..."]}]}
  ],
  "skills": [{"label": "Generative AI", "text": "A, B, C"}, {"label": "Cloud and Data", "text": "GCP, SQL"}],
  "education": [{"degree": "Master of Science in X - University", "date": "Dec 2024"}]
}
"""
import json
import os
import sys
from xml.sax.saxutils import escape

from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import BaseDocTemplate, Flowable, Frame, PageTemplate, Paragraph, Spacer

# ---------- fonts ----------
FONT_DIRS = ["/usr/share/fonts/truetype/liberation", "/usr/share/fonts/liberation",
             "/Library/Fonts", os.path.expanduser("~/Library/Fonts"), "C:/Windows/Fonts"]
FILES = {"R": "LiberationSerif-Regular.ttf", "B": "LiberationSerif-Bold.ttf",
         "I": "LiberationSerif-Italic.ttf", "BI": "LiberationSerif-BoldItalic.ttf"}


def load_fonts():
    for d in FONT_DIRS:
        if all(os.path.exists(os.path.join(d, f)) for f in FILES.values()):
            for k, f in FILES.items():
                pdfmetrics.registerFont(TTFont("LS-" + k, os.path.join(d, f)))
            pdfmetrics.registerFontFamily("LS", normal="LS-R", bold="LS-B", italic="LS-I", boldItalic="LS-BI")
            return {"R": "LS-R", "B": "LS-B", "I": "LS-I", "BI": "LS-BI"}
    return {"R": "Times-Roman", "B": "Times-Bold", "I": "Times-Italic", "BI": "Times-BoldItalic"}


F = load_fonts()
BODY = 11          # body and bullet size (pt)
LEAD = 13.2        # line spacing
LINK = "#1155CC"

S_NAME = ParagraphStyle("name", fontName=F["B"], fontSize=20, leading=24, alignment=TA_CENTER)
S_CONTACT = ParagraphStyle("contact", fontName=F["R"], fontSize=BODY, leading=LEAD, alignment=TA_CENTER)
S_BODY = ParagraphStyle("body", fontName=F["R"], fontSize=BODY, leading=LEAD)
S_FOCUS = ParagraphStyle("focus", fontName=F["BI"], fontSize=BODY, leading=LEAD)
S_BULLET = ParagraphStyle("bullet", fontName=F["R"], fontSize=BODY, leading=LEAD, alignment=TA_LEFT,
                          leftIndent=22, bulletIndent=10, bulletFontName=F["R"])


class Heading(Flowable):
    """Bold caps section heading with a thin rule under it."""
    def __init__(self, text):
        super().__init__()
        self.text = text.upper()

    def wrap(self, w, h):
        self.w = w
        return w, BODY + 7

    def draw(self):
        c = self.canv
        c.setFont(F["B"], BODY + 1.5)
        c.drawString(0, 5, self.text)
        c.setLineWidth(0.7)
        c.line(0, 2.5, self.w, 2.5)


class LeftRight(Flowable):
    """One line: text on the left, text right-aligned on the right."""
    def __init__(self, left, right, left_font, right_font):
        super().__init__()
        self.l, self.r, self.lf, self.rf = left, right, left_font, right_font

    def wrap(self, w, h):
        self.w = w
        gap = w - pdfmetrics.stringWidth(self.l, self.lf, BODY) - pdfmetrics.stringWidth(self.r, self.rf, BODY)
        if gap < 12 and not getattr(self, "_warned", False):
            self._warned = True
            print(f"WARNING: text overlaps the right-aligned date/location, shorten it: {self.l} | {self.r}")
        return w, LEAD

    def draw(self):
        c = self.canv
        c.setFont(self.lf, BODY)
        c.drawString(0, 3, self.l)
        c.setFont(self.rf, BODY)
        c.drawRightString(self.w, 3, self.r)


def contact_line(items):
    parts = []
    for it in items:
        t = escape(it["text"])
        if it.get("url"):
            t = f'<a href="{escape(it["url"])}" color="{LINK}"><u>{t}</u></a>'
        parts.append(t)
    return " | ".join(parts)


def build(data, out):
    # Text sits exactly 0.6 in from the left/right edges and starts ~0.4 in from the top,
    # matching the reference resumes (frame padding is zeroed so margins are exact).
    doc = BaseDocTemplate(out, pagesize=letter, leftMargin=0.6 * inch, rightMargin=0.6 * inch,
                          topMargin=0.33 * inch, bottomMargin=0.4 * inch,
                          title=f"{data['name']} Resume", author=data["name"])
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="body",
                  leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
    doc.addPageTemplates([PageTemplate(id="page", frames=[frame])])
    s = [Paragraph(escape(data["name"]), S_NAME), Paragraph(contact_line(data["contact"]), S_CONTACT)]

    if data.get("summary"):
        s += [Spacer(1, 6), Heading("Summary"), Spacer(1, 1), Paragraph(escape(data["summary"]), S_BODY)]

    s += [Spacer(1, 4), Heading("Experience"), Spacer(1, 1)]
    for i, job in enumerate(data["experience"]):
        if i:
            s.append(Spacer(1, 10))
        s.append(LeftRight(job["company"], job["dates"], F["B"], F["B"]))
        s.append(LeftRight(job["title"], job.get("location", ""), F["I"], F["B"]))
        for g, group in enumerate(job["groups"]):
            if g:
                s.append(Spacer(1, 6))
            if group.get("heading"):
                width = pdfmetrics.stringWidth(group["heading"], F["BI"], BODY)
                if width > doc.width:
                    print(f"WARNING: focus line wraps to two lines, shorten it: {group['heading']}")
                s.append(Paragraph(escape(group["heading"]), S_FOCUS))
            for b in group["bullets"]:
                s.append(Paragraph(escape(b), S_BULLET, bulletText="\u2022"))

    if data.get("skills"):
        s += [Spacer(1, 10), Heading("Skills"), Spacer(1, 1)]
        for line in data["skills"]:
            s.append(Paragraph(f"<b>{escape(line['label'])}:</b> {escape(line['text'])}", S_BODY))

    s += [Spacer(1, 10), Heading("Education"), Spacer(1, 1)]
    for ed in data["education"]:
        s.append(LeftRight(ed["degree"], ed["date"], F["B"], F["B"]))

    doc.build(s)
    report(out)


def report(out):
    """Print page count and the empty space left at the bottom of the last page."""
    try:
        import pdfplumber
        with pdfplumber.open(out) as pdf:
            page = pdf.pages[-1]
            bottom = max(ch["bottom"] for ch in page.chars)
            white = (page.height - bottom) / 72   # white space below the last line, page edge included
            print(f"{out}: {len(pdf.pages)} page(s), {white:.2f} in of white space below the last line "
                  f"(target 0.45-0.65 in, like the reference resumes)")
            if len(pdf.pages) > 1:
                print("OVER: cut the weakest bullet from the oldest job and rebuild")
            elif white > 0.65:
                print("GAP: add a true bullet to the most recent job; if none is left, add a 2-line summary")
    except Exception:
        from pypdf import PdfReader
        print(f"{out}: {len(PdfReader(out).pages)} page(s)")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("usage: build_resume.py resume.json output.pdf")
    with open(sys.argv[1], encoding="utf-8") as fh:
        build(json.load(fh), sys.argv[2])
