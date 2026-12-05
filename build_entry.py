#!/usr/bin/env python3
"""Render the 5 December 2026 world-news front page as one PNG.

The text is the confirmed front page for Saturday, 5 December 2026:
one lead story, six grid stories and three bottom briefs, drawn with
Pillow in a fixed layout so every run produces identical bytes.
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "entry.png"
W = H = 1024
MARGIN = 38
CONTENT_W = W - 2 * MARGIN

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

BG = (247, 243, 232)
INK = (17, 17, 17)
MUTED = (84, 78, 66)
ACCENT = (154, 32, 24)
RULE = (17, 17, 17)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(draw, x, y, text, fnt, width, leading, fill=INK):
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


LEAD_HEAD = "Hezbollah\u2019s Call Brings Protesters to Lebanon\u2019s Mosques"
LEAD_DECK = ("A cabinet decision on weapons transfers draws protests as "
             "President Joseph Aoun backs wider talks with Israel.")
LEAD_BODY = [
    "Protesters gathered outside mosques across Lebanon on Friday after Hezbollah called for nationwide sit-ins to oppose a cabinet decision on the group\u2019s weapons transfers (Reuters). The Iran-backed armed group had called for a \u201cday of rage\u201d over the decision, intensifying its confrontation with the Lebanese government.",
    "The handling of weapons transfers was not the only point of dispute. President Joseph Aoun declared that expanding negotiations with Israel to end the violence was irreversible. Hezbollah publicly criticized the move, calling it a political mistake (Reuters).",
    "In southern Lebanon, the United Nations Interim Force in Lebanon said Friday that Israeli airstrikes and a separate attack on peacekeepers constituted serious violations of a UN resolution. The attackers in the latter incident were unidentified (Xinhua).",
]

GRID = [
    ("Fighting Resumes Hours After Congo\u2013Rwanda Treaty",
     "Congo and Rwanda signed a U.S.-brokered peace treaty in Washington with President Trump mediating. Within hours of the signing, fighting on the ground had resumed in force. Each side blamed the other for the renewed hostilities (Reuters)."),
    ("Somalia Records Year\u2019s Highest Weekly Caseload",
     "Somalia recorded more than 2,500 cases of cholera and acute watery diarrhoea last week, the World Health Organization said Friday. The weekly count rose more than 60% in three weeks as flooding linked to El Ni\u00f1o fueled outbreaks (Reuters)."),
    ("EU Fines X \u20ac120 Million",
     "The European Commission on Friday imposed fines totaling 120 million euros ($139.8 million) on Elon Musk\u2019s social media platform X for breaching transparency obligations. It was the Commission\u2019s first non-compliance decision under the Digital Services Act (Xinhua)."),
    ("Washington Sets NATO Allies a 2027 Deadline",
     "The United States wants Europe to take on a greater share of NATO\u2019s conventional defense capabilities by 2027. The U.S. demand covers intelligence as well as missiles, and some European officials say the deadline is unrealistic (Reuters)."),
    ("U.S. Loses Jobs in November",
     "The U.S. economy lost 6,000 jobs in November, according to the Bureau of Labor Statistics. Economists had predicted a gain of 90,000 jobs for the month, leaving the reported figure 96,000 jobs short of their forecast (CBS News)."),
    ("Hostages Taken at Balochistan Mining Project",
     "An attack on a vast mining project in Pakistan\u2019s Balochistan province has prompted a rescue operation by the country\u2019s security services. Pakistani authorities said the attackers were insurgents and that they had taken hostages at the project (The New York Times)."),
]

BRIEFS = [
    "Sri Lanka\u2019s Disaster Management Center said Friday that the death toll from weather caused by Cyclone Ditwah had risen to 607 (Xinhua).",
    "U.S. officials said an F-16 pilot was rescued after a crash near the Strait of Hormuz; the cause was unknown (BBC / The Guardian).",
    "Sweden will end aid to Zimbabwe, Tanzania, Mozambique, Liberia and Bolivia to raise support for Ukraine to 10 billion kronor by 2026 (Reuters).",
]
SOURCES = "Sources: Reuters; Xinhua; CBS News; The New York Times; BBC / The Guardian."


def render():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    y = 18
    # Masthead
    mast = font(SERIF_BOLD, 44)
    title = "THE WORLD IN A DAY"
    tw = d.textlength(title, font=mast)
    d.text(((W - tw) / 2, y), title, font=mast, fill=INK)
    y += 52
    dateline = font(SANS_BOLD, 17)
    dt = "SATURDAY, DECEMBER 5, 2026"
    dw = d.textlength(dt, font=dateline)
    d.text(((W - dw) / 2, y), dt, font=dateline, fill=ACCENT)
    y += 28
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=4)
    y += 6
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=1)
    y += 14
    # Lead
    d.text((MARGIN, y), "LEAD  \u00b7  LEBANON", font=font(SANS_BOLD, 14), fill=ACCENT)
    y += 22
    y = block(d, MARGIN, y, LEAD_HEAD, font(SERIF_BOLD, 38), CONTENT_W, 43)
    y += 3
    y = block(d, MARGIN, y, LEAD_DECK, font(SERIF, 19), CONTENT_W, 23, fill=MUTED)
    y += 5
    col_w = (CONTENT_W - 24) // 2
    # Lead body in two columns: first two paragraphs left, third right
    left_end = y
    for para in LEAD_BODY[:2]:
        left_end = block(d, MARGIN, left_end, para, font(SANS, 14), col_w, 18)
        left_end += 7
    right_end = block(d, MARGIN + col_w + 24, y, LEAD_BODY[2], font(SANS, 14), col_w, 18)
    y = max(left_end, right_end) + 6
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=2)
    y += 12
    # Grid: two columns, three rows
    gap = 24
    cell_w = (CONTENT_W - gap) // 2
    row_top = y
    for i, (head, body) in enumerate(GRID):
        cx = MARGIN + (i % 2) * (cell_w + gap)
        if i % 2 == 0 and i > 0:
            row_top = y + 7
            d.line([(MARGIN, row_top - 5), (W - MARGIN, row_top - 5)], fill=(190, 182, 160), width=1)
        cy = block(d, cx, row_top, head, font(SERIF_BOLD, 19), cell_w, 22)
        cy += 2
        cy = block(d, cx, cy, body, font(SANS, 13), cell_w, 16)
        y = max(y, cy) if i % 2 == 1 else max(row_top, cy)
        if i % 2 == 1:
            y = cy
    y += 9
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=2)
    y += 8
    d.text((MARGIN, y), "BOTTOM BRIEFS", font=font(SANS_BOLD, 14), fill=ACCENT)
    y += 20
    for brief in BRIEFS:
        d.text((MARGIN, y), "\u2022", font=font(SANS_BOLD, 14), fill=ACCENT)
        y = block(d, MARGIN + 20, y, brief, font(SANS, 13), CONTENT_W - 20, 16)
        y += 2
    y += 4
    d.line([(MARGIN, y), (W - MARGIN, y)], fill=RULE, width=1)
    y += 7
    d.text((MARGIN, y), SOURCES, font=font(SANS, 12), fill=MUTED)
    img.save(OUT, format="PNG", optimize=False)
    print(f"wrote {OUT} bottom={y}")


if __name__ == "__main__":
    render()
