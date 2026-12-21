#!/usr/bin/env python3
"""Build a subject-neutral Sahha slide design library: editable PPTX + SVG/HTML.

No application/VM access, mock UI, external fonts, or network calls are used.
The same scene model drives the native PowerPoint shapes and visual previews.
"""

from datetime import datetime, timezone
from html import escape
import json
from pathlib import Path
import xml.etree.ElementTree as ET
from zipfile import ZipFile, ZIP_DEFLATED

from PIL import ImageFont


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs/internship/presentation/design"
BASENAME = "Sahha_Visual_Theme_v2"
W, H, EMU = 1280, 720, 9525
C = {"ink": "0A0E11", "teal": "142F35", "ivory": "F5F3EB",
     "mint": "9CC6A7", "sand": "C9B98B", "copper": "C8886D",
     "text": "19343A", "muted": "586D68", "line": "DADFD8", "white": "FFFFFF"}
P = "http://schemas.openxmlformats.org/presentationml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
PKG = "http://schemas.openxmlformats.org/package/2006/relationships"
NS = f'xmlns:p="{P}" xmlns:a="{A}" xmlns:r="{R}"'


def font(size, serif=False, bold=False):
    name = "georgia.ttf" if serif else ("arialbd.ttf" if bold else "arial.ttf")
    return ImageFont.truetype(str(Path("C:/Windows/Fonts") / name), round(size))


def wrap(value, width, size, serif=False, bold=False):
    face, result = font(size, serif, bold), []
    for paragraph in value.split("\n"):
        line = ""
        for word in paragraph.split():
            candidate = (line + " " + word).strip()
            if line and face.getlength(candidate) > width:
                result.append(line)
                line = word
            else:
                line = candidate
        result.append(line)
    return result


class Slide:
    def __init__(self, name, dark=False):
        self.name, self.dark, self.nodes = name, dark, []
        self.bg = C["ink"] if dark else C["ivory"]
        # Quiet, editable background ornament; always underneath the content.
        self.ellipse(942, 22, 290, 290, C["mint"], opacity=.035 if dark else .065)
        for inset in (0, 24):
            self.ellipse(1022+inset, 38+inset, 174-inset*2, 174-inset*2,
                         stroke=C["mint"], opacity=.13 if dark else .22)
        self.line(1085, 101, 1152, 165, C["mint"], 1, .14)
        self.ellipse(1148, 161, 8, 8, C["copper"], opacity=.30)
        for row in range(3):
            for column in range(4):
                self.ellipse(24+column*13, 594+row*13, 3, 3,
                             C["mint"], opacity=.17 if dark else .28)

    def rect(self, x, y, w, h, fill=None, stroke=None, radius=0, opacity=1):
        self.nodes.append(dict(kind="rect", x=x, y=y, w=w, h=h, fill=fill,
                               stroke=stroke, radius=radius, opacity=opacity))

    def ellipse(self, x, y, w, h, fill=None, stroke=None, opacity=1):
        self.nodes.append(dict(kind="ellipse", x=x, y=y, w=w, h=h,
                               fill=fill, stroke=stroke, opacity=opacity))

    def line(self, x, y, x2, y2, color=None, width=1, opacity=1):
        self.nodes.append(dict(kind="line", x=x, y=y, x2=x2, y2=y2,
                               stroke=color or C["line"], width=width, opacity=opacity))

    def text(self, x, y, w, value, size=28, color=None, serif=False, bold=False, leading=1.22):
        lines = wrap(value, w - 4, size, serif, bold)
        self.nodes.append(dict(kind="text", x=x, y=y, w=w, h=len(lines)*size*leading + 8,
                               lines=lines, size=size, color=color or (C["ivory"] if self.dark else C["text"]),
                               serif=serif, bold=bold, leading=leading))

    def label(self, x, y, value, color=None):
        self.text(x, y, W-x-64, value.upper(), 15, color or (C["mint"] if self.dark else C["muted"]), bold=True)

    def footer(self, number, total):
        line = C["teal"] if self.dark else C["line"]
        color = C["mint"] if self.dark else C["muted"]
        self.line(64, 665, 1216, 665, line)
        self.text(64, 681, 1050, "SAHHA  /  PRESENTATION DESIGN SYSTEM", 12, color)
        self.text(1152, 678, 64, f"{number:02d} / {total:02d}", 14, color)

    def placeholder(self, x, y, w, h, label="Application capture"):
        self.rect(x, y+7, w, h, C["teal"], radius=16, opacity=.045)
        self.rect(x, y, w, h, C["white"], C["line"], 16)
        self.rect(x+1, y+1, w-2, 31, "EBEEE8", radius=15)
        self.rect(x+1, y+17, w-2, 15, "EBEEE8")
        for index, color in enumerate((C["copper"], C["sand"], C["mint"])):
            self.ellipse(x+16+index*16, y+12, 7, 7, color)
        self.line(x+w/2-28, y+h/2-32, x+w/2+28, y+h/2-32, C["mint"], 2)
        self.text(x+28, y+h/2-2, w-56, label, 30, C["muted"], serif=True)
        self.text(x+28, y+h/2+50, w-56, "Reserved for a genuine application screenshot", 16, C["muted"])


def constellation(slide, cx=1000, cy=350, scale=1):
    for radius, opacity in ((175, .30), (135, .45), (95, .24)):
        slide.ellipse(cx-radius*scale, cy-radius*scale, radius*2*scale, radius*2*scale,
                      stroke=C["mint"], opacity=opacity)
    points = [(cx-165*scale, cy-55*scale), (cx+90*scale, cy-145*scale),
              (cx+150*scale, cy+90*scale), (cx-55*scale, cy+130*scale)]
    for index, (x, y) in enumerate(points):
        x2, y2 = points[(index+1) % len(points)]
        slide.line(x, y, x2, y2, C["mint"], 1, .25)
        slide.ellipse(x-7, y-7, 14, 14, C["copper"] if index == 1 else C["mint"])
    slide.ellipse(cx-31, cy-31, 62, 62, C["mint"])
    slide.text(cx-14, cy-22, 36, "+", 34, C["ink"])


def make_slides():
    slides = []
    s = Slide("Cover", True)
    s.rect(64, 52, 25, 25, C["mint"])
    s.text(103, 54, 400, "SAHHA", 17, C["ivory"], bold=True)
    s.label(64, 156, "Engineering internship presentation")
    s.text(60, 224, 760, "Sahha", 116, serif=True)
    s.text(68, 382, 700, "Your story.\nA clear, confident presentation.", 34, leading=1.25)
    s.line(68, 510, 157, 510, C["copper"], 3)
    s.text(68, 548, 700, "Mohamed Fares Jebali  ·  Peregrine IT  ·  ESPRIT", 17, C["mint"])
    constellation(s, 1004, 342, .95)
    slides.append(s)

    s = Slide("Palette and typography")
    s.label(64, 50, "Visual foundation")
    s.text(64, 100, 1120, "Quiet color. Strong contrast.", 58, serif=True)
    swatches = [("Ink", "ink"), ("Deep teal", "teal"), ("Ivory", "ivory"),
                ("Mint", "mint"), ("Sand", "sand"), ("Copper", "copper")]
    for index, (name, key) in enumerate(swatches):
        x = 64 + index*195
        s.rect(x, 228, 174, 174, C[key], C["line"] if key == "ivory" else None, 18)
        s.text(x, 420, 180, name, 20, bold=True)
        s.text(x, 453, 180, "#"+C[key], 17, C["muted"])
    s.text(64, 525, 410, "Georgia", 44, serif=True)
    s.text(485, 537, 700, "Arial  /  body, labels and diagrams", 26)
    s.text(64, 605, 1150, "Ivory content slides. Dark covers and dividers. Restrained accents.", 21, C["muted"])
    slides.append(s)

    s = Slide("Section divider", True)
    s.label(64, 64, "Section divider")
    s.text(832, 136, 390, "01", 280, C["teal"], serif=True)
    s.text(64, 222, 850, "Your next\nsubject.", 88, serif=True, leading=1.12)
    s.line(69, 481, 157, 481, C["copper"], 3)
    s.text(69, 523, 740, "One sentence to introduce the section.", 27, C["mint"])
    slides.append(s)

    s = Slide("Key message")
    s.label(64, 50, "Content layout")
    s.text(64, 103, 1120, "One message. A clear hierarchy.", 56, serif=True)
    rows = [("01", "State the context briefly."), ("02", "Support it with one clear argument."),
            ("03", "Finish with the audience takeaway.")]
    for index, (number, label) in enumerate(rows):
        y = 272 + index*110
        s.ellipse(64, y, 44, 44, C["mint"])
        s.text(73, y+11, 38, number, 16, C["text"], bold=True)
        s.text(132, y+1, 500, label, 29)
    s.rect(730, 253, 486, 316, C["teal"], radius=20)
    s.label(762, 285, "Key idea", C["mint"])
    s.text(762, 345, 410, "Your most\nimportant point\ngoes here.", 43, C["ivory"], serif=True)
    slides.append(s)

    s = Slide("Diagram canvas")
    s.label(64, 50, "Diagram layout")
    s.text(64, 100, 1120, "Make the structure understandable.", 55, serif=True)
    for a, b in (((310, 354), (430, 354)), ((720, 354), (842, 354)), ((575, 418), (575, 485))):
        s.line(*a, *b, C["mint"], 3)
    for x, y, w, label, dark in ((80, 290, 230, "Input", False), (430, 290, 290, "Main component", True),
                                  (842, 290, 350, "Result", False), (430, 485, 290, "Supporting component", False)):
        s.rect(x, y, w, 128, C["teal"] if dark else C["white"], None if dark else C["line"], 18)
        s.text(x+25, y+43, w-50, label, 27, C["ivory"] if dark else C["text"], serif=True)
    s.text(65, 626, 1150, "Diagram placeholder — replace labels and relationships with the selected subject.", 17, C["muted"])
    slides.append(s)

    s = Slide("Large screenshot")
    s.label(64, 50, "Screenshot layout")
    s.text(64, 171, 290, "Let the\ninterface\nspeak.", 57, serif=True, leading=1.13)
    s.rect(64, 411, 60, 3, C["copper"])
    s.text(64, 450, 270, "A focused screen.\nA short caption.\nAn observable result.", 24, C["muted"], leading=1.45)
    s.placeholder(390, 150, 826, 464, "Your application screenshot")
    s.text(394, 628, 800, "Actor · action · result  /  capture pending", 16, C["muted"])
    slides.append(s)

    s = Slide("Use case walkthrough")
    s.label(64, 50, "Use-case layout")
    s.text(64, 99, 1120, "Show the action and its outcome.", 55, serif=True)
    for index, (title, detail) in enumerate((("Actor", "Who performs this step?"), ("Action", "What do they do?"), ("Result", "What changes on screen?"))):
        y = 251 + index*118
        s.ellipse(64, y, 40, 40, C["mint"])
        s.text(77, y+10, 25, str(index+1), 17, C["text"], bold=True)
        s.text(128, y-1, 290, title, 26, bold=True)
        s.text(128, y+39, 290, detail, 20, C["muted"])
    s.placeholder(455, 230, 761, 389, "Use-case capture")
    slides.append(s)

    s = Slide("Video chapter", True)
    s.label(64, 50, "Video layout")
    s.text(64, 99, 1120, "Show the journey in motion.", 57, serif=True)
    s.rect(64, 211, 1152, 389, C["teal"], "305052", 20)
    s.label(91, 237, "Video placeholder", C["mint"])
    s.ellipse(593, 333, 94, 94, C["mint"])
    s.text(622, 358, 60, "▶", 40, C["ink"])
    s.rect(65, 527, 1150, 72, C["ink"])
    s.text(91, 551, 950, "Use-case title  ·  actor  ·  observed result", 22, C["ivory"])
    s.text(1103, 552, 90, "00:00", 20, C["mint"])
    s.text(66, 623, 1140, "Real recording · concise captions · clear chapter changes", 18, C["mint"])
    slides.append(s)

    s = Slide("Evidence table")
    s.label(64, 50, "Results layout")
    s.text(64, 100, 1120, "Let the evidence carry the conclusion.", 53, serif=True)
    s.rect(64, 239, 1152, 62, C["teal"])
    for x, width, label in ((87, 320, "Evidence"), (467, 450, "Observed result"), (1012, 180, "Status")):
        s.text(x, 259, width, label, 21, C["ivory"], bold=True)
    for index in range(3):
        y = 301 + index*91
        s.rect(64, y, 1152, 91, C["white"] if index % 2 == 0 else "ECEFE8")
        s.text(87, y+29, 340, "Your test or demonstration", 21)
        s.text(467, y+29, 500, "Add the actual observation", 21, C["muted"])
        s.rect(1012, y+23, 157, 42, "E9DEC7", radius=5)
        s.text(1030, y+33, 135, "Pending", 18, C["text"], bold=True)
    s.text(66, 618, 1140, "Use measured results and dated evidence. No invented counts or percentages.", 18, C["muted"])
    slides.append(s)

    slides.extend(additional_layouts())

    s = Slide("Closing", True)
    s.label(64, 68, "Sahha · engineering internship")
    s.text(64, 230, 900, "Thank you.", 105, serif=True)
    s.text(68, 391, 740, "Questions & discussion", 34, C["mint"])
    s.line(69, 490, 158, 490, C["copper"], 3)
    s.text(69, 535, 760, "Mohamed Fares Jebali  ·  Peregrine IT  ·  ESPRIT", 18, C["ivory"])
    constellation(s, 1060, 356, .72)
    slides.append(s)

    for index, slide in enumerate(slides, 1):
        slide.footer(index, len(slides))
    return slides


def additional_layouts():
    """Extra compositions, not an assumed agenda or implementation claims."""
    slides = []

    s = Slide("Outline")
    s.label(64, 50, "Outline layout")
    s.text(64, 101, 1120, "Give the story a clear rhythm.", 56, serif=True)
    for index in range(6):
        x, y = 64+(index % 3)*392, 240+(index//3)*181
        s.rect(x, y, 368, 154, C["white"], C["line"], 18)
        s.text(x+24, y+20, 60, f"0{index+1}", 24, C["muted"], serif=True)
        s.text(x+24, y+70, 315, "Your section title", 27, serif=True)
        s.line(x+24, y+125, x+72, y+125, C["mint"], 3)
    slides.append(s)

    s = Slide("Two-column comparison")
    s.label(64, 50, "Comparison layout")
    s.text(64, 101, 1120, "Two perspectives. One clear decision.", 53, serif=True)
    for index, (title, subtitle) in enumerate((("First perspective", "Describe the starting point."),
                                              ("Second perspective", "Explain the proposed approach."))):
        x = 64+index*588
        s.rect(x, 236, 564, 365, C["white"] if index == 0 else C["teal"],
               C["line"] if index == 0 else None, 20)
        fg, muted = (C["text"], C["muted"]) if index == 0 else (C["ivory"], C["mint"])
        s.text(x+32, 270, 500, title, 34, fg, serif=True)
        s.text(x+32, 340, 500, subtitle, 25, muted)
        for row, detail in enumerate(("One concise observation", "One relevant consequence", "One supporting example")):
            s.ellipse(x+33, 417+row*48, 6, 6, C["mint"])
            s.text(x+53, 405+row*48, 470, detail, 22, fg)
    slides.append(s)

    s = Slide("Three priorities")
    s.label(64, 50, "Three-point layout")
    s.text(64, 101, 1120, "Make room for what matters most.", 55, serif=True)
    for index, title in enumerate(("First priority", "Second priority", "Third priority")):
        x = 64+index*392
        s.rect(x, 242, 368, 351, C["white"], C["line"], 20)
        s.ellipse(x+28, 272, 54, 54, C["mint"])
        s.text(x+43, 283, 42, str(index+1), 23, C["text"], serif=True)
        s.text(x+28, 362, 312, title, 32, serif=True)
        s.text(x+28, 427, 305, "A short explanation of the intention and its value.", 25, C["muted"], leading=1.35)
    slides.append(s)

    s = Slide("Four-step timeline")
    s.label(64, 50, "Process layout")
    s.text(64, 101, 1120, "A sequence the audience can follow.", 54, serif=True)
    s.line(106, 318, 1090, 318, C["mint"], 3)
    for index in range(4):
        x = 64+index*294
        s.ellipse(x+12, 292, 52, 52, C["teal"])
        s.text(x+28, 303, 40, str(index+1), 23, C["ivory"], serif=True)
        s.text(x+4, 382, 250, f"Step {index+1}", 34, serif=True)
        s.text(x+4, 447, 242, "Name the action, then explain its outcome.", 25, C["muted"], leading=1.35)
    s.text(68, 612, 1140, "Replace the step labels with the selected process or methodology.", 18, C["muted"])
    slides.append(s)

    s = Slide("Component overview")
    s.label(64, 50, "Component layout")
    s.text(64, 101, 1120, "A small set of well-defined parts.", 55, serif=True)
    for index in range(6):
        x, y = 64+(index % 3)*392, 240+(index//3)*184
        s.rect(x, y, 368, 157, C["white"], C["line"], 18)
        s.rect(x+24, y+25, 32, 32, C["mint"], radius=10)
        s.text(x+76, y+24, 266, f"Component {index+1}", 27, serif=True)
        s.text(x+24, y+88, 315, "Its purpose in one sentence.", 22, C["muted"])
    slides.append(s)

    s = Slide("Paired screenshots")
    s.label(64, 50, "Paired-capture layout")
    s.text(64, 101, 1120, "Show two moments side by side.", 55, serif=True)
    for index, label in enumerate(("First screen", "Second screen")):
        x = 64+index*588
        s.placeholder(x, 240, 564, 315, label)
        s.text(x+4, 586, 550, "A short caption describing the visible state.", 21, C["muted"])
    slides.append(s)

    s = Slide("Focused detail")
    s.label(64, 50, "Detail layout")
    s.text(64, 101, 1120, "Bring one important detail into focus.", 53, serif=True)
    s.placeholder(64, 239, 755, 377, "Focused application capture")
    s.rect(854, 239, 362, 377, C["teal"], radius=20)
    s.text(882, 271, 300, "What to notice", 32, C["ivory"], serif=True)
    for index, detail in enumerate(("Point to the action.", "Explain the visible change.", "State why it matters.")):
        y = 352+index*78
        s.text(882, y, 38, f"0{index+1}", 18, C["mint"], bold=True)
        s.text(925, y-3, 258, detail, 23, C["ivory"])
    slides.append(s)

    s = Slide("Quote and takeaway", True)
    s.label(64, 50, "Statement layout")
    s.text(68, 151, 120, "“", 110, C["mint"], serif=True)
    s.text(157, 224, 960, "One idea worth\nremembering.", 80, serif=True, leading=1.14)
    s.line(163, 465, 251, 465, C["copper"], 3)
    s.text(163, 510, 896, "Your takeaway, or a brief attributed quotation.", 28, C["mint"])
    s.text(163, 581, 896, "Add the source when quoting someone.", 18, C["ivory"])
    slides.append(s)

    s = Slide("Full-width diagram")
    s.label(64, 50, "Wide diagram layout")
    s.text(64, 101, 1120, "Keep the big picture readable.", 56, serif=True)
    s.rect(64, 230, 1152, 359, C["white"], C["line"], 20)
    for index, label in enumerate(("Starting point", "Main process", "Result")):
        x = 100+index*384
        if index < 2:
            s.line(x+300, 399, x+384, 399, C["mint"], 3)
        s.rect(x, 331, 300, 136, C["teal"] if index == 1 else "EBF0E8", radius=18)
        s.text(x+24, 374, 252, label, 29, C["ivory"] if index == 1 else C["text"], serif=True)
    s.text(101, 263, 1060, "A clear relationship between a few essential elements", 20, C["muted"])
    s.text(100, 526, 1060, "Use this canvas for an architecture, a flow, or a conceptual model.", 22, C["muted"])
    s.text(68, 618, 1140, "All diagram labels are placeholders until the subject is confirmed.", 18, C["muted"])
    slides.append(s)

    s = Slide("Measurement cards")
    s.label(64, 50, "Measurement layout")
    s.text(64, 101, 1120, "Make measured results easy to read.", 54, serif=True)
    for index in range(3):
        x = 64+index*392
        s.rect(x, 249, 368, 310, C["white"], C["line"], 20)
        s.text(x+27, 278, 310, f"Measurement {index+1}", 24, serif=True)
        s.text(x+27, 339, 310, "—", 78, C["muted"], serif=True)
        s.text(x+27, 453, 309, "Pending measurement\nAdd method and date.", 23, C["muted"], leading=1.4)
    s.text(68, 612, 1130, "Populate only with verified values, units and a comparable baseline.", 19, C["muted"])
    slides.append(s)

    s = Slide("Next steps")
    s.label(64, 50, "Next-step layout")
    s.text(64, 101, 1120, "A clear direction for what comes next.", 53, serif=True)
    for index, title in enumerate(("Near term", "Following stage", "Longer term")):
        x = 64+index*392
        s.rect(x, 243, 368, 348, C["teal"] if index == 0 else C["white"],
               None if index == 0 else C["line"], 20)
        fg, muted = (C["ivory"], C["mint"]) if index == 0 else (C["text"], C["muted"])
        s.text(x+28, 276, 310, f"0{index+1}", 21, muted, bold=True)
        s.text(x+28, 344, 310, title, 32, fg, serif=True)
        s.text(x+28, 421, 305, "The intended outcome and the condition for moving forward.", 25, muted, leading=1.35)
    slides.append(s)

    s = Slide("Appendix")
    s.label(64, 50, "Appendix layout")
    s.text(64, 101, 1120, "Keep supporting material within reach.", 52, serif=True)
    for index, title in enumerate(("Reference or source", "Additional diagram", "Demonstration material")):
        y = 242+index*118
        s.rect(64, y, 1152, 94, C["white"], C["line"], 16)
        s.text(89, y+29, 60, f"0{index+1}", 23, C["muted"], serif=True)
        s.text(171, y+19, 480, title, 27, serif=True)
        s.text(171, y+55, 980, "Add a precise title, source link or local artifact reference.", 18, C["muted"])
    slides.append(s)

    return slides


def svg(slide):
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
           f'<title>{escape(slide.name)}</title><rect width="{W}" height="{H}" fill="#{slide.bg}"/>']
    for n in slide.nodes:
        if n["kind"] == "text":
            family = "Georgia" if n["serif"] else "Arial"
            weight = "700" if n["bold"] else "400"
            for i, line in enumerate(n["lines"]):
                y = n["y"] + n["size"] + i*n["size"]*n["leading"]
                out.append(f'<text x="{n["x"]}" y="{y}" fill="#{n["color"]}" font-family="{family}" font-size="{n["size"]}" font-weight="{weight}">{escape(line)}</text>')
            continue
        opacity = n.get("opacity", 1)
        fill = "none" if not n.get("fill") else "#"+n["fill"]
        stroke = "none" if not n.get("stroke") else "#"+n["stroke"]
        if n["kind"] == "line":
            out.append(f'<line x1="{n["x"]}" y1="{n["y"]}" x2="{n["x2"]}" y2="{n["y2"]}" stroke="{stroke}" stroke-width="{n["width"]}" opacity="{opacity}"/>')
        elif n["kind"] == "ellipse":
            out.append(f'<ellipse cx="{n["x"]+n["w"]/2}" cy="{n["y"]+n["h"]/2}" rx="{n["w"]/2}" ry="{n["h"]/2}" fill="{fill}" stroke="{stroke}" stroke-width="1.5" opacity="{opacity}"/>')
        else:
            out.append(f'<rect x="{n["x"]}" y="{n["y"]}" width="{n["w"]}" height="{n["h"]}" rx="{n["radius"]}" fill="{fill}" stroke="{stroke}" opacity="{opacity}"/>')
    return "".join(out) + "</svg>"


def color_xml(value, opacity=1):
    alpha = f'<a:alpha val="{round(opacity*100000)}"/>' if opacity != 1 else ""
    return f'<a:srgbClr val="{value}">{alpha}</a:srgbClr>'


def fill_xml(value, opacity=1):
    return '<a:solidFill>'+color_xml(value, opacity)+'</a:solidFill>' if value else '<a:noFill/>'


def group_xml():
    return '<p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr><p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>'


def shape_xml(n, identifier):
    name = escape(f'{n["kind"]} {identifier}', quote=True)
    if n["kind"] == "line":
        x, y = min(n["x"], n["x2"]), min(n["y"], n["y2"])
        w, h = abs(n["x2"]-n["x"]), abs(n["y2"]-n["y"])
        flips = (' flipH="1"' if n["x2"] < n["x"] else '') + (' flipV="1"' if n["y2"] < n["y"] else '')
        return f'<p:cxnSp><p:nvCxnSpPr><p:cNvPr id="{identifier}" name="{name}"/><p:cNvCxnSpPr/><p:nvPr/></p:nvCxnSpPr><p:spPr><a:xfrm{flips}><a:off x="{round(x*EMU)}" y="{round(y*EMU)}"/><a:ext cx="{round(w*EMU)}" cy="{round(h*EMU)}"/></a:xfrm><a:prstGeom prst="line"><a:avLst/></a:prstGeom><a:ln w="{round(n["width"]*EMU)}">{fill_xml(n["stroke"],n["opacity"])}</a:ln></p:spPr></p:cxnSp>'
    text = n["kind"] == "text"
    geom = "rect" if text else ("ellipse" if n["kind"] == "ellipse" else ("roundRect" if n.get("radius") else "rect"))
    fill = '<a:noFill/>' if text else fill_xml(n.get("fill"), n.get("opacity", 1))
    line = '<a:ln><a:noFill/></a:ln>' if text or not n.get("stroke") else '<a:ln w="14288">'+fill_xml(n["stroke"], n.get("opacity", 1))+'</a:ln>'
    textbox = ' txBox="1"' if text else ''
    adjustment = ''
    if geom == 'roundRect':
        radius = min(50000, round(n['radius']/min(n['w'], n['h'])*100000))
        adjustment = f'<a:gd name="adj" fmla="val {radius}"/>'
    out = f'<p:sp><p:nvSpPr><p:cNvPr id="{identifier}" name="{name}"/><p:cNvSpPr{textbox}/><p:nvPr/></p:nvSpPr><p:spPr><a:xfrm><a:off x="{round(n["x"]*EMU)}" y="{round(n["y"]*EMU)}"/><a:ext cx="{round(n["w"]*EMU)}" cy="{round(n["h"]*EMU)}"/></a:xfrm><a:prstGeom prst="{geom}"><a:avLst>{adjustment}</a:avLst></a:prstGeom>{fill}{line}</p:spPr>'
    if text:
        face = "Georgia" if n["serif"] else "Arial"
        language = n.get('language', 'en-US')
        paragraphs = []
        for value in n["lines"]:
            properties = f'<a:rPr lang="{language}" sz="{round(n["size"]*75)}" b="{int(n["bold"])}">{fill_xml(n["color"])}<a:latin typeface="{face}"/></a:rPr>'
            paragraphs.append(f'<a:p><a:pPr><a:lnSpc><a:spcPts val="{round(n["size"]*75*n["leading"])}"/></a:lnSpc><a:spcBef><a:spcPts val="0"/></a:spcBef><a:spcAft><a:spcPts val="0"/></a:spcAft><a:buNone/></a:pPr><a:r>{properties}<a:t xml:space="preserve">{escape(value)}</a:t></a:r><a:endParaRPr lang="{language}"/></a:p>')
        out += '<p:txBody><a:bodyPr wrap="none" lIns="0" tIns="0" rIns="0" bIns="0" anchor="t"/><a:lstStyle/>'+''.join(paragraphs)+'</p:txBody>'
    return out + '</p:sp>'


def write_pptx(slides, target, image_paths=None):
    from presentation_package import write_presentation
    return write_presentation(slides, target, shape_xml, fill_xml, group_xml,
                              W, H, EMU, image_paths=image_paths)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT/'slides').mkdir(exist_ok=True)
    slides = make_slides()
    for slide in slides:
        for n in slide.nodes:
            if n['kind'] == 'line':
                assert min(n['x'],n['x2']) >= 0 and max(n['x'],n['x2']) <= W
                assert min(n['y'],n['y2']) >= 0 and max(n['y'],n['y2']) <= H
            else:
                assert n['x'] >= 0 and n['y'] >= 0 and n['x']+n['w'] <= W and n['y']+n['h'] <= H, (slide.name,n)
    for i, slide in enumerate(slides,1):
        (OUT/'slides'/f'{i:02d}.svg').write_text(svg(slide),encoding='utf-8')
    pages = ''.join(f'<section class="slide" aria-label="{escape(slide.name,quote=True)}">{svg(slide)}</section>' for slide in slides)
    html = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Sahha — Visual Theme</title><style>
*{box-sizing:border-box}body{margin:0;background:#142f35}
.slide{width:1280px;height:720px;margin:24px auto;overflow:hidden;box-shadow:0 14px 54px #0004;border-radius:8px}
.slide svg{display:block;width:100%;height:100%}
.controls{position:fixed;z-index:9;right:18px;bottom:16px;display:flex;gap:8px}
.controls button{border:1px solid #9cc6a7;background:#142f35;color:#f5f3eb;padding:10px 15px;border-radius:20px;font:14px Arial;cursor:pointer}
.controls button:focus-visible{outline:3px solid #f5f3eb;outline-offset:3px}
.presenting{overflow:hidden;height:100vh}
.presenting .slide{position:absolute;left:50%;top:50%;margin:0;transform:translate(-50%,-50%) scale(var(--scale,1));opacity:0;visibility:hidden;pointer-events:none;transition:opacity .42s ease,visibility .42s}
.presenting .slide.active{opacity:1;visibility:visible;pointer-events:auto;z-index:1}
@media(prefers-reduced-motion:reduce){.presenting .slide{transition:none}}
@page{size:1280px 720px;margin:0}
@media print{body{background:white;display:block!important;overflow:visible!important;height:auto!important}.slide,.presenting .slide{display:block!important;position:static!important;opacity:1!important;visibility:visible!important;transform:none!important;transition:none!important;border-radius:0;box-shadow:none;margin:0;break-after:page;page-break-inside:avoid}.slide:last-of-type{break-after:auto}.controls{display:none}}
</style></head><body>'''+pages+'''<nav class="controls" aria-label="Presentation navigation"><button onclick="move(-1)" aria-label="Previous slide">←</button><button onclick="toggle()">Present / overview</button><button onclick="move(1)" aria-label="Next slide">→</button></nav><script>
const pages=[...document.querySelectorAll('.slide')];let index=0;
function fit(){document.body.style.setProperty('--scale',Math.min(innerWidth/1280,innerHeight/720)*.96)}
function show(){const presenting=document.body.classList.contains('presenting');pages.forEach((p,i)=>{p.classList.toggle('active',i===index);p.setAttribute('aria-hidden',String(presenting&&i!==index))});fit()}
function move(step){index=Math.max(0,Math.min(pages.length-1,index+step));document.body.classList.add('presenting');show()}
function toggle(){document.body.classList.toggle('presenting');show()}
addEventListener('resize',fit);addEventListener('keydown',e=>{if(['ArrowRight','PageDown',' '].includes(e.key)){e.preventDefault();move(1)}if(['ArrowLeft','PageUp'].includes(e.key)){e.preventDefault();move(-1)}if(e.key==='Escape'){document.body.classList.remove('presenting');show()}});show()
</script></body></html>'''
    (OUT/f'{BASENAME}.html').write_text(html,encoding='utf-8')
    parts = write_pptx(slides,OUT/f'{BASENAME}.pptx')
    text_runs = 0
    with ZipFile(OUT/f'{BASENAME}.pptx') as package:
        assert package.testzip() is None, 'Corrupt PPTX archive'
        document = ET.fromstring(package.read('ppt/presentation.xml'))
        assert len(document.findall(f'.//{{{P}}}sldId')) == len(slides)
        for index, slide in enumerate(slides, 1):
            native = ET.fromstring(package.read(f'ppt/slides/slide{index}.xml'))
            actual = [node.text or '' for node in native.iter(f'{{{A}}}t')]
            preview = ET.fromstring((OUT/'slides'/f'{index:02d}.svg').read_text(encoding='utf-8'))
            expected = [node.text or '' for node in preview.iter('{http://www.w3.org/2000/svg}text')]
            assert actual == expected, f'PPTX/preview text differs on slide {index}'
            assert native.find(f'{{{P}}}transition/{{{P}}}fade') is not None
            identifiers = [node.attrib['id'] for node in native.iter(f'{{{P}}}cNvPr')]
            assert len(identifiers) == len(set(identifiers)), f'Duplicate shape ID on slide {index}'
            text_runs += len(actual)
    package_validation = {'pptxPackage':'PASS — ZIP, XML and relationships',
                          'pptxPreviewTextMatch':'PASS', 'editableTextRuns':text_runs,
                          'fadeTransitions':len(slides), 'nativePowerPointRendering':'NOT VERIFIED — COM unavailable'}
    (OUT/'package_validation.json').write_text(json.dumps(package_validation,indent=2)+'\n',encoding='utf-8')
    manifest = {'title':'Sahha Editorial','status':'SUBJECT-NEUTRAL DESIGN STUDY','size':{'width':W,'height':H,'ratio':'16:9'},
                'palette':C,'fonts':{'headings':'Georgia','body':'Arial'},'slides':[s.name for s in slides],
                'revision':2,'motifs':'Low-opacity rings, connection marks and corner dots; native editable vectors',
                'transitions':{'pptx':'Manual advance; medium fade','html':'420 ms crossfade; reduced-motion support'},
                'pptx':{'file':f'{BASENAME}.pptx','slides':len(slides),'xml_parts':parts,'native_text_and_shapes':True,'native_powerpoint_rendering':'NOT VERIFIED — COM unavailable'},
                'content_boundary':'Layout examples and clearly marked media placeholders only. User subjects are pending.',
                'generated_at':datetime.now(timezone.utc).isoformat()}
    (OUT/'design_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'status':'BUILT','templates':len(slides),'pptx_parts':parts,'directory':str(OUT)}))


if __name__ == '__main__':
    main()
