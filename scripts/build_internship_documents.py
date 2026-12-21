"""Build the English journal and report without touching the VM.

Inputs are editable Markdown and the original Downloads PDF. Optional packages
are resolved from the ignored local document-tools directory, never installed
by this script. Output generation rejects page and journal-cell overflow.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from datetime import datetime, timedelta
from pathlib import Path
import re
import sys
import unicodedata
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
LOCAL_TOOLS = ROOT / "infrastructure/.state/document-tools"
if LOCAL_TOOLS.is_dir():
    sys.path.insert(0, str(LOCAL_TOOLS))

import pymupdf as fitz
from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from reportlab.graphics import renderPDF, renderSVG
from reportlab.graphics.shapes import Drawing, Line, Polygon, Rect, String
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph, Spacer, Table, TableStyle

OUT = ROOT / "docs/internship"
ASSETS = OUT / "diagrams/en"
REPORT_SOURCE = OUT / "report_30_pages_en.md"
JOURNAL_SOURCE = OUT / "internship_journal_en.md"
DETAILS_SOURCE = OUT / "internship_details.json"
TEMPLATE = Path.home() / "Downloads/journal_stage_4_en.pdf"
FONT_DIR = Path("C:/Windows/Fonts")
NAVY = colors.HexColor("#153147")
TEAL = colors.HexColor("#087F83")
INK = colors.HexColor("#253A48")
GRAY = colors.HexColor("#596C77")
LIGHT = colors.HexColor("#EEF5F6")
LINE = colors.HexColor("#C7D8DD")
W, H = A4
CONTENT_W = W - 108

DIAGRAM_LABELS_EN = {
    "Plateforme": "Platform",
    "Créer / gérer les organisations": "Create / manage organisations",
    "Admin organisation": "Organisation admin",
    "Départements, personnel, adhésions": "Departments, staff, memberships",
    "Réceptionniste": "Receptionist",
    "Patients administratifs et planning": "Administrative patients and scheduling",
    "Médecin": "Doctor",
    "Soins, documents, collaboration": "Care, documents, collaboration",
    "Profil et opérations personnelles": "Own profile and operations",
    "Navigateur": "Browser",
    "Session et routage": "Session and routing",
    "Découverte et configuration": "Discovery and configuration",
    "Audit : fondation": "Audit: foundation",
    "Ingestion centrale différée": "Central ingestion deferred",
    "Services propriétaires": "Owning services",
    "REST / contrats internes": "REST / internal contracts",
    "9 bases et comptes": "9 databases / accounts",
    "Événements": "Events",
    "Caches bornés": "Bounded caches",
    "S3 privé": "Private S3",
    "Octets / File": "Bytes / File",
    "identité administrative": "administrative identity",
    "Connexion": "Login",
    "Vérifier identifiants": "Check credentials",
    "Cookies HttpOnly": "HttpOnly cookies",
    "Lecture protégée": "Protected read",
    "JWT + route autorisée": "JWT + authorised route",
    "Session courante ?": "Current session?",
    "Décision actuelle": "Current decision",
    "DTO autorisé": "Authorised DTO",
    "Réponse privée": "Private response",
    "Issues alternatives selon état et autorité": "Alternative outcomes by state and authority",
    "Autorité": "Authority",
    "Demande de lecture": "Read request",
    "Session + ressource": "Session + resource",
    "Droit courant ?": "Current permission?",
    "Accès autorisé": "Access authorised",
    "Jeton temporaire": "Temporary token",
    "Jeton lié à l'acteur": "Actor-bound token",
    "Lecture + jeton": "Read + token",
    "Recontrôle + usage unique": "Recheck + single use",
    "Objet privé": "Private object",
    "Octets": "Bytes",
    "Flux protégé": "Protected stream",
    "Référence explicite": "Explicit referral",
    "Consentement et finalité": "Consent and purpose",
    "Éléments sélectionnés": "Selected information",
    "Avis sans accès global": "Advice without global access",
    "Participation après acceptation": "Participation after acceptance",
    "Soins partagés bornés": "Bounded shared care",
    "Clinical / File : décision à chaque lecture": "Clinical / File: decide on every read",
    "Organisation · patient · propriétaire · état · grant courant": "Organisation · patient · owner · state · current grant",
    "Révocation / expiration retirent l'accès futur": "Revocation / expiry remove future access",
    "Domaine": "Domain",
    "Sa base PG": "Own PG database",
    "Métier + outbox : commit": "Business + outbox: commit",
    "Intention persistée": "Persisted intent",
    "Acquittement": "Acknowledgement",
    "Livraison répétable": "Repeatable delivery",
    "Déduplication / offset": "Deduplication / offset",
    "Reprise après panne": "Recovery after failure",
    "VM Azure Ubuntu — processus natifs / architecture cible": "Azure Ubuntu VM — native processes / target architecture",
    "Utilisateurs": "Users",
    "Navigateur HTTPS": "HTTPS browser",
    "Artefacts approuvés": "Approved artefacts",
    "Entrée HTTPS + SPA": "HTTPS entry + SPA",
    "Assets React / proxy": "React assets / proxy",
    "API et WebSocket": "API and WebSocket",
    "Applications Java": "Java applications",
    "Comptes isolés / systemd": "Isolated accounts / systemd",
    "9 bases privées": "9 private databases",
    "Cache local": "Local cache",
    "KRaft local": "Local KRaft",
    "Implantation à fixer": "Location to be selected",
    "Livraison : agent dédié → staging → promotion limitée": "Delivery: dedicated agent → staging → restricted promotion",
    "Releases root-owned · configuration protégée · pas de build PR sur la VM": "Root-owned releases · protected configuration · no PR builds on the VM",
    "CI hébergée": "Hosted CI",
    "Tests et contrôles": "Tests and checks",
    "Artefacts": "Artefacts",
    "JAR + SPA + manifeste": "JAR + SPA + manifest",
    "Staging VM": "VM staging",
    "Agent de déploiement": "Deployment agent",
    "Helper root limité": "Restricted root helper",
    "Vérification": "Verification",
    "Sondes + parcours": "Probes + workflows",
    "Approbation / cible autorisée": "Approval / authorised target",
}


def english_label(value):
    return "\n".join(DIAGRAM_LABELS_EN.get(line, line) for line in value.split("\n"))


def internship_details():
    return json.loads(DETAILS_SOURCE.read_text(encoding="utf-8"))


def fonts():
    for name, filename in [("Sahha", "arial.ttf"), ("Sahha-Bold", "arialbd.ttf"),
                           ("Sahha-Italic", "ariali.ttf")]:
        pdfmetrics.registerFont(TTFont(name, str(FONT_DIR / filename)))
    pdfmetrics.registerFontFamily("Sahha", normal="Sahha", bold="Sahha-Bold",
                                 italic="Sahha-Italic", boldItalic="Sahha-Bold")


def drawing(height):
    return Drawing(480, height)


def box(d, x, top, width, height, title, detail="", fill=LIGHT, size=9):
    title, detail = english_label(title), english_label(detail)
    y = d.height - top - height
    d.add(Rect(x, y, width, height, rx=5, ry=5, fillColor=fill,
               strokeColor=LINE, strokeWidth=.7))
    lines = [title] + (detail.split("\n") if detail else [])
    start = y + height / 2 + (len(lines) - 1) * 5.5
    for i, text in enumerate(lines):
        font = "Sahha-Bold" if i == 0 else "Sahha"
        fs = size if i == 0 else size - .6
        if pdfmetrics.stringWidth(text, font, fs) > width - 10:
            raise ValueError(f"Diagram label exceeds box: {text}")
        d.add(String(x + width / 2, start - i * 11 - 3, text,
                     fontName=font, fontSize=fs, fillColor=INK,
                     textAnchor="middle"))


def arrow(d, points, label="", dashed=False):
    label = english_label(label)
    converted = [(x, d.height - y) for x, y in points]
    for start, end in zip(converted, converted[1:]):
        line = Line(*start, *end, strokeColor=TEAL, strokeWidth=1)
        if dashed:
            line.strokeDashArray = [3, 2]
        d.add(line)
    x1, y1 = converted[-2]
    x2, y2 = converted[-1]
    angle = math.atan2(y2 - y1, x2 - x1)
    head = [x2, y2,
            x2 - 6 * math.cos(angle - .45), y2 - 6 * math.sin(angle - .45),
            x2 - 6 * math.cos(angle + .45), y2 - 6 * math.sin(angle + .45)]
    d.add(Polygon(head, fillColor=TEAL, strokeColor=TEAL, strokeWidth=.5))
    if label:
        lx = (x1 + x2) / 2
        ly = (y1 + y2) / 2 + 5
        tw = pdfmetrics.stringWidth(label, "Sahha", 7.5)
        d.add(Rect(lx - tw / 2 - 2, ly - 2, tw + 4, 10,
                   fillColor=colors.white, strokeColor=None))
        d.add(String(lx, ly, label, fontName="Sahha", fontSize=7.5,
                     fillColor=GRAY, textAnchor="middle"))


def sequence(participants, steps):
    d = drawing(54 + len(steps) * 23)
    xs = [44 + i * 392 / (len(participants) - 1) for i in range(len(participants))]
    for x, title in zip(xs, participants):
        box(d, x - 43, 0, 86, 32, title, size=8)
        d.add(Line(x, d.height - 32, x, 8, strokeColor=LINE,
                   strokeWidth=.7, strokeDashArray=[3, 3]))
    for i, (source, target, label) in enumerate(steps):
        top = 55 + 23 * i
        arrow(d, [(xs[source], top), (xs[target], top)], label)
    return d


def diagrams():
    result = {}
    d = drawing(225)
    actors = [("Plateforme", "Créer / gérer les organisations"),
              ("Admin organisation", "Départements, personnel, adhésions"),
              ("Réceptionniste", "Patients administratifs et planning"),
              ("Médecin", "Soins, documents, collaboration"),
              ("Patient", "Profil et opérations personnelles")]
    for i, (actor, task) in enumerate(actors):
        y = 5 + i * 44
        box(d, 0, y, 142, 34, actor)
        box(d, 182, y, 298, 34, task)
        arrow(d, [(142, y + 17), (182, y + 17)])
    result["usecases"] = d

    d = drawing(300)
    box(d, 162, 0, 156, 35, "React + TypeScript", "Navigateur")
    box(d, 162, 65, 156, 35, "API Gateway", "Session et routage")
    arrow(d, [(240, 35), (240, 65)], "HTTPS / API / WebSocket")
    box(d, 0, 63, 135, 40, "Eureka + Config", "Découverte et configuration", size=8)
    arrow(d, [(135, 83), (162, 83)])
    box(d, 345, 63, 135, 40, "Audit : fondation", "Ingestion centrale différée", size=8)
    box(d, 0, 132, 480, 62, "Services propriétaires",
        "Auth · Organisation · Patient · Scheduling\nClinical · Communication · Notification · File", size=10)
    arrow(d, [(240, 100), (240, 132)], "REST / contrats internes")
    for x, title, detail in [(0, "PostgreSQL", "9 bases et comptes"),
                             (124, "Kafka", "Événements"),
                             (248, "Redis", "Caches bornés"),
                             (372, "S3 privé", "Octets / File")]:
        box(d, x, 247, 108, 46, title, detail, size=9)
        arrow(d, [(240, 194), (240, 220), (x + 54, 220), (x + 54, 247)])
    result["architecture"] = d

    d = drawing(310)
    entities = [
        (0, 0, "User [Auth]", "id, accountStatus\n1 → n UserSession"),
        (167, 0, "Organisation [Org]", "id, status\n1 → n Department"),
        (334, 0, "Patient [Patient]", "registrationId, orgId\nidentité administrative"),
        (0, 114, "Membership [Org]", "userId, orgId\nroles, status"),
        (167, 114, "Appointment [Sch]", "patientId, doctorId\nstatus, dates, version"),
        (334, 114, "Consultation [Clin]", "appointmentId, author\nDRAFT / FINALIZED"),
        (0, 228, "Grant [Comm]", "recipient, patient, org\nscope, expiry, status"),
        (167, 228, "MedicalFile [File]", "consultationId, owner\nchecksum, state, key"),
        (334, 228, "Correction [Clin]", "consultationId, author\nreason, before, after"),
    ]
    for x, y, title, detail in entities:
        box(d, x, y, 146, 76, title, detail, size=8.2)
    arrow(d, [(73, 76), (73, 114)], dashed=True)
    arrow(d, [(240, 76), (125, 114)], dashed=True)
    arrow(d, [(407, 76), (284, 114)], dashed=True)
    arrow(d, [(313, 152), (334, 152)], dashed=True)
    arrow(d, [(407, 190), (407, 228)], "1 → n")
    arrow(d, [(350, 190), (282, 228)], dashed=True)
    arrow(d, [(146, 266), (167, 266)], dashed=True)
    result["data_model"] = d

    result["authentication"] = sequence(
        ["Navigateur", "Gateway", "Auth", "Service"],
        [(0, 1, "Connexion"), (1, 2, "Vérifier identifiants"),
         (2, 1, "Session / cookies"), (1, 0, "Cookies HttpOnly"),
         (0, 1, "Lecture protégée"), (1, 3, "JWT + route autorisée"),
         (3, 2, "Session courante ?"), (2, 3, "Décision actuelle"),
         (3, 1, "DTO autorisé"), (1, 0, "Réponse privée")])

    d = drawing(232)
    states = [(0, 0, "REQUESTED"), (167, 0, "CONFIRMED"),
              (334, 0, "CHECKED_IN"), (334, 100, "IN_PROGRESS"),
              (167, 100, "COMPLETED"), (0, 100, "RESCHEDULED")]
    for x, y, title in states:
        box(d, x, y, 146, 40, title, size=8.5)
    arrow(d, [(146, 20), (167, 20)])
    arrow(d, [(313, 20), (334, 20)])
    arrow(d, [(407, 40), (407, 100)])
    arrow(d, [(334, 120), (313, 120)])
    arrow(d, [(210, 40), (210, 70), (73, 70), (73, 100)])
    arrow(d, [(73, 100), (73, 60), (185, 60), (185, 40)], dashed=True)
    box(d, 0, 185, 480, 40, "Issues alternatives selon état et autorité",
        "CANCELLED · REJECTED · NO_SHOW", size=9)
    result["appointment_states"] = d

    result["files"] = sequence(
        ["Navigateur", "Gateway", "File", "Autorité", "S3 privé"],
        [(0, 1, "Demande de lecture"), (1, 2, "Session + ressource"),
         (2, 3, "Droit courant ?"), (3, 2, "Accès autorisé"),
         (2, 1, "Jeton temporaire"), (1, 0, "Jeton lié à l'acteur"),
         (0, 1, "Lecture + jeton"), (1, 2, "Recontrôle + usage unique"),
         (2, 4, "Objet privé"), (4, 2, "Octets"),
         (2, 1, "Flux protégé"), (1, 0, "Document")])

    d = drawing(246)
    box(d, 154, 0, 172, 36, "Référence explicite", "Consentement et finalité")
    box(d, 0, 82, 220, 54, "SECOND_OPINION", "Éléments sélectionnés\nAvis sans accès global", size=9)
    box(d, 260, 82, 220, 54, "SHARED_TREATMENT", "Participation après acceptation\nSoins partagés bornés", size=9)
    arrow(d, [(240, 36), (240, 60), (110, 60), (110, 82)])
    arrow(d, [(240, 36), (240, 60), (370, 60), (370, 82)])
    box(d, 0, 185, 480, 52, "Clinical / File : décision à chaque lecture",
        "Organisation · patient · propriétaire · état · grant courant\nRévocation / expiration retirent l'accès futur", size=9)
    arrow(d, [(110, 136), (110, 185)])
    arrow(d, [(370, 136), (370, 185)])
    result["sharing"] = d

    result["events"] = sequence(
        ["Domaine", "Sa base PG", "Kafka", "Projection"],
        [(0, 1, "Métier + outbox : commit"), (1, 0, "Intention persistée"),
         (0, 2, "Publication / eventId"), (2, 0, "Acquittement"),
         (2, 3, "Livraison répétable"), (3, 2, "Déduplication / offset"),
         (2, 3, "Reprise après panne")])

    d = drawing(345)
    d.add(Rect(0, 0, 480, 264, rx=7, ry=7,
               fillColor=colors.HexColor("#F6F9FB"), strokeColor=LINE))
    d.add(String(14, 244, english_label("VM Azure Ubuntu — processus natifs / architecture cible"),
                 fontName="Sahha-Bold", fontSize=9, fillColor=NAVY))
    box(d, 0, 0, 150, 38, "Utilisateurs", "Navigateur HTTPS")
    box(d, 330, 0, 150, 38, "Azure DevOps", "Artefacts approuvés")
    for x, title, detail in [(14, "Entrée HTTPS + SPA", "Assets React / proxy"),
                             (173, "Gateway", "API et WebSocket"),
                             (332, "Applications Java", "Comptes isolés / systemd")]:
        box(d, x, 119, 134, 52, title, detail, size=8.1)
    arrow(d, [(75, 38), (75, 119)], "HTTPS")
    arrow(d, [(148, 145), (173, 145)])
    arrow(d, [(307, 145), (332, 145)])
    for x, title, detail in [(14, "PostgreSQL", "9 bases privées"),
                             (132, "Redis", "Cache local"),
                             (250, "Kafka", "KRaft local"),
                             (368, "S3 privé", "Implantation à fixer")]:
        box(d, x, 210, 98, 48, title, detail, size=7.7)
    arrow(d, [(399, 171), (399, 190), (63, 190), (63, 210)])
    arrow(d, [(399, 190), (299, 190), (299, 210)])
    arrow(d, [(399, 190), (417, 190), (417, 210)])
    arrow(d, [(399, 190), (181, 190), (181, 210)])
    box(d, 14, 289, 452, 42, "Livraison : agent dédié → staging → promotion limitée",
        "Releases root-owned · configuration protégée · pas de build PR sur la VM", size=8)
    arrow(d, [(405, 38), (473, 38), (473, 281), (440, 281), (440, 289)], dashed=True)
    result["deployment"] = d

    d = drawing(200)
    nodes = [(0, 0, "GitHub", "Commit / PR"), (167, 0, "CI hébergée", "Tests et contrôles"),
             (334, 0, "Artefacts", "JAR + SPA + manifeste"),
             (334, 133, "Staging VM", "Agent de déploiement"),
             (167, 133, "Promotion", "Helper root limité"),
             (0, 133, "Vérification", "Sondes + parcours")]
    for x, y, title, detail in nodes:
        box(d, x, y, 146, 50, title, detail)
    arrow(d, [(146, 25), (167, 25)])
    arrow(d, [(313, 25), (334, 25)])
    arrow(d, [(407, 50), (407, 133)], "Approbation / cible autorisée")
    arrow(d, [(334, 158), (313, 158)])
    arrow(d, [(167, 158), (146, 158)])
    result["pipeline"] = d
    return result


def parse_blocks(text):
    lines = text.strip().splitlines()
    blocks = []
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        if line.startswith(":::diagram "):
            blocks.append(("diagram", line.split()[1]))
            i += 1
        elif line.startswith("#"):
            level = len(line) - len(line.lstrip("#"))
            blocks.append((f"h{level}", line.lstrip("# ")))
            i += 1
        elif line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [x.strip() for x in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            blocks.append(("table", rows))
        else:
            paragraph = [line]
            i += 1
            while i < len(lines) and lines[i].strip() and not lines[i].startswith(("#", "|", ":::")):
                paragraph.append(lines[i].strip())
                i += 1
            blocks.append(("p", " ".join(paragraph)))
    return blocks


def paragraph(text, style):
    # Sources are plain text rather than unrestricted HTML.
    return Paragraph(escape(text), style)


def flowables(blocks, artwork, scale=1):
    styles = {
        "p": ParagraphStyle("body", fontName="Sahha", fontSize=10.2 * scale,
                            leading=14.2 * scale, textColor=INK, spaceAfter=8 * scale,
                            splitLongWords=True),
        "h1": ParagraphStyle("title", fontName="Sahha-Bold", fontSize=21 * scale,
                             leading=25 * scale, textColor=NAVY, spaceAfter=17 * scale),
        "h2": ParagraphStyle("sub", fontName="Sahha-Bold", fontSize=12 * scale,
                             leading=15 * scale, textColor=TEAL,
                             spaceBefore=8 * scale, spaceAfter=7 * scale),
        "cell": ParagraphStyle("cell", fontName="Sahha", fontSize=8.5 * scale,
                               leading=11.4 * scale, textColor=INK,
                               splitLongWords=True),
        "head": ParagraphStyle("head", fontName="Sahha-Bold", fontSize=8.5 * scale,
                               leading=11.4 * scale, textColor=colors.white),
        "caption": ParagraphStyle("caption", fontName="Sahha-Italic", fontSize=8.6 * scale,
                                  leading=11.6 * scale, textColor=GRAY, spaceAfter=10 * scale),
    }
    result = []
    for kind, value in blocks:
        if kind == "diagram":
            original = artwork[value]
            factor = min(1, CONTENT_W / original.width) * scale
            diagram = Drawing(original.width * factor, original.height * factor)
            diagram.add(original, name="diagram")
            diagram.scale(factor, factor)
            result.extend([diagram, Spacer(1, 7 * scale)])
        elif kind == "table":
            cols = len(value[0])
            weights = {2: [1.25, 2.3], 3: [1.15, 1.5, 1.65],
                       6: [.98, .78, .95, .96, .96, .96]}.get(cols, [1] * cols)
            widths = [CONTENT_W * x / sum(weights) for x in weights]
            data = [[paragraph(c, styles["head"] if index == 0 else styles["cell"])
                     for c in row] for index, row in enumerate(value)]
            table = Table(data, colWidths=widths, hAlign="LEFT")
            table.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), NAVY),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, LIGHT]),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 5 * scale),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5 * scale),
                ("LINEBELOW", (0, -1), (-1, -1), .5, LINE),
            ]))
            result.extend([table, Spacer(1, 11 * scale)])
        else:
            style = styles["caption"] if value.startswith("Figure ") else styles.get(kind, styles["p"])
            if value.startswith("[R") and kind == "p":
                style = ParagraphStyle("ref", parent=styles["p"], fontSize=8.3 * scale,
                                       leading=11.3 * scale, spaceAfter=5 * scale)
            result.append(paragraph(value, style))
    return result


def height_of(items):
    total = 0
    for item in items:
        _, height = item.wrap(CONTENT_W, H)
        total += height + item.getSpaceBefore() + item.getSpaceAfter()
    return total


def cover_page(canvas, blocks):
    """Give the academic cover its own hierarchy while using source content."""
    title = next(value for kind, value in blocks if kind == "h1")
    subtitle = next(value for kind, value in blocks if kind == "h2")
    values = [value for kind, value in blocks if kind == "p"]
    canvas.setFillColor(NAVY)
    canvas.rect(0, H - 280, W, 280, fill=1, stroke=0)
    canvas.setFillColor(TEAL)
    canvas.rect(0, H - 286, W, 6, fill=1, stroke=0)
    canvas.setFillColor(colors.white)
    canvas.setFont("Sahha", 10)
    canvas.drawString(54, H - 56, values[1].upper())
    canvas.setFont("Sahha-Bold", 53)
    canvas.drawString(51, H - 139, title)
    style = ParagraphStyle("cover-title", fontName="Sahha", fontSize=19,
                           leading=25, textColor=colors.white)
    item = paragraph(subtitle, style)
    _, height = item.wrap(CONTENT_W, 160)
    item.drawOn(canvas, 54, H - 165 - height)
    canvas.setFillColor(TEAL)
    canvas.setFont("Sahha-Bold", 12)
    canvas.drawString(54, H - 326, values[0])
    canvas.setFillColor(GRAY)
    canvas.setFont("Sahha", 9.5)
    canvas.drawString(54, H - 350, values[2])
    y = H - 402
    for value in values[3:-2]:
        item = paragraph(value, ParagraphStyle("identity", fontName="Sahha",
                         fontSize=10.5, leading=14, textColor=INK))
        _, height = item.wrap(CONTENT_W, 100)
        item.drawOn(canvas, 54, y - height)
        y -= max(height + 15, 31)
    tagline = paragraph(values[-1], ParagraphStyle("tagline", fontName="Sahha-Italic",
                        fontSize=11, leading=15, textColor=TEAL))
    _, height = tagline.wrap(CONTENT_W, 100)
    tagline.drawOn(canvas, 54, 117 - height)
    canvas.setFillColor(GRAY)
    canvas.setFont("Sahha", 9)
    canvas.drawString(54, 75, values[-2])
    canvas.setStrokeColor(LINE)
    canvas.line(54, 44, W - 54, 44)
    canvas.setFont("Sahha", 8)
    canvas.drawString(54, 29, "Working draft · engineering internship report")
    canvas.drawRightString(W - 54, 29, "1 / 30")


def make_report(pages, artwork):
    path = OUT / "Sahha_Internship_Report_30_Pages_EN.pdf"
    canvas = Canvas(str(path), pagesize=A4, pageCompression=1)
    canvas.setTitle("Sahha — Engineering Internship Report — 30 pages")
    details = internship_details()
    canvas.setAuthor(details["student_name"] or f"Student {details['student_id']}")
    evidence = []
    for index, blocks in enumerate(pages, 1):
        title = next(value for kind, value in blocks if kind == "h1")
        if index == 1:
            cover_page(canvas, blocks)
            canvas.bookmarkPage("page-1")
            canvas.addOutlineEntry(title, "page-1", 0, False)
            canvas.showPage()
            evidence.append({"page": 1, "title": title, "layout_scale": 1,
                             "layout": "dedicated academic cover"})
            continue
        top = H - 73
        available = top - 57
        for scale in [1, .98, .96]:
            items = flowables(blocks, artwork, scale)
            used = height_of(items)
            if used <= available:
                break
        else:
            raise ValueError(f"Report page {index} overflows: {used:.1f} > {available:.1f}")
        canvas.setFillColor(TEAL)
        canvas.setFont("Sahha-Bold", 9)
        canvas.drawString(54, H - 32, "SAHHA  /  ENGINEERING INTERNSHIP REPORT")
        canvas.setStrokeColor(LINE)
        canvas.line(54, H - 49, W - 54, H - 49)
        canvas.bookmarkPage(f"page-{index}")
        canvas.addOutlineEntry(title, f"page-{index}", 0, False)
        y = top
        for item in items:
            y -= item.getSpaceBefore()
            _, height = item.wrap(CONTENT_W, H)
            y -= height
            item.drawOn(canvas, 54, y)
            y -= item.getSpaceAfter()
        canvas.setStrokeColor(LINE)
        canvas.line(54, 44, W - 54, 44)
        canvas.setFillColor(GRAY)
        canvas.setFont("Sahha", 8)
        canvas.drawString(54, 29, "Working draft · 12/10/2026 · synthetic data")
        canvas.drawRightString(W - 54, 29, f"{index} / 30")
        canvas.showPage()
        evidence.append({"page": index, "title": title, "layout_scale": scale,
                         "content_height_pt": round(used, 1),
                         "available_height_pt": round(available, 1)})
    canvas.save()
    return path, evidence


def export_diagrams(artwork):
    for name, diagram in artwork.items():
        svg_path = ASSETS / f"{name}.svg"
        renderSVG.drawToFile(diagram, str(svg_path))
        # PDF font aliases are internal; standalone SVGs need portable families.
        svg = svg_path.read_text(encoding="utf-8")
        svg = svg.replace("font-family: Sahha-Bold;", "font-family: Arial, Helvetica, sans-serif; font-weight: bold;")
        svg = svg.replace("font-family: Sahha-Italic;", "font-family: Arial, Helvetica, sans-serif; font-style: italic;")
        svg = svg.replace("font-family: Sahha;", "font-family: Arial, Helvetica, sans-serif;")
        svg = svg.replace("<title>...</title>", f"<title>Sahha — {name}</title>")
        svg_path.write_text(svg, encoding="utf-8")
        # Render through PDF so Word images use the exact embedded fonts.
        raw = renderPDF.drawToString(diagram)
        doc = fitz.open(stream=raw, filetype="pdf")
        doc[0].get_pixmap(matrix=fitz.Matrix(2.5, 2.5)).save(ASSETS / f"{name}.png")


def make_word(pages):
    doc = Document()
    section = doc.sections[0]
    section.page_width, section.page_height = Inches(8.2677), Inches(11.6929)
    section.top_margin = section.bottom_margin = Inches(.65)
    section.left_margin = section.right_margin = Inches(.72)
    style = doc.styles["Normal"]
    style.font.name = "Arial"
    style.font.size = Pt(10)
    style.paragraph_format.space_after = Pt(6)
    style.paragraph_format.line_spacing = 1.05
    for name, size, color in [("Heading 1", 20, "153147"), ("Heading 2", 12, "087F83")]:
        style = doc.styles[name]
        style.font.name = "Arial"
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor.from_string(color)
        style.paragraph_format.space_before = Pt(6)
        style.paragraph_format.space_after = Pt(10)
    header = section.header.paragraphs[0]
    header.text = "SAHHA  /  ENGINEERING INTERNSHIP REPORT"
    header.runs[0].font.size = Pt(8)
    footer = section.footer.paragraphs[0]
    footer.text = "Working draft · 12/10/2026  |  "
    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), "PAGE")
    footer._p.append(field)
    for index, blocks in enumerate(pages):
        if index:
            doc.add_page_break()
        for kind, value in blocks:
            if kind.startswith("h"):
                doc.add_heading(value, int(kind[1:]))
            elif kind == "diagram":
                doc.add_picture(str(ASSETS / f"{value}.png"), width=Inches(6.55))
            elif kind == "table":
                table = doc.add_table(rows=0, cols=len(value[0]))
                table.style = "Light Shading Accent 1"
                for row_values in value:
                    cells = table.add_row().cells
                    for cell, text in zip(cells, row_values):
                        cell.text = text
                        for p in cell.paragraphs:
                            p.paragraph_format.space_after = Pt(3)
                            for run in p.runs:
                                run.font.size = Pt(8)
                doc.add_paragraph().paragraph_format.space_after = Pt(1)
            else:
                p = doc.add_paragraph(value)
                if value.startswith("Figure "):
                    for run in p.runs:
                        run.italic = True
                        run.font.size = Pt(8)
                if value.startswith("[R"):
                    for run in p.runs:
                        run.font.size = Pt(8)
    doc.core_properties.title = "Sahha — Engineering Internship Report"
    doc.core_properties.subject = "Version 1 — design, implementation and delivery"
    doc.core_properties.language = "en-GB"
    details = internship_details()
    doc.core_properties.author = details["student_name"] or f"Student {details['student_id']}"
    path = OUT / "Sahha_Internship_Report_Editable_EN.docx"
    doc.save(path)
    return path


def internship_period():
    source = JOURNAL_SOURCE.read_text(encoding="utf-8")
    match = re.search(r"^Period: (\d{2}/\d{2}/\d{4})–(\d{2}/\d{2}/\d{4})$", source, re.M)
    if not match:
        raise ValueError("Journal source must specify its period in dd/mm/yyyy")
    return tuple(datetime.strptime(value, "%d/%m/%Y").date() for value in match.groups())


def expected_journal_dates():
    start, end = internship_period()
    if end < start:
        raise ValueError("Internship end must not precede its start")
    days = []
    day = start
    while day <= end:
        if day.weekday() < 5:
            days.append(day.strftime("%d/%m/%Y"))
        day += timedelta(days=1)
    return days


def journal_entries():
    source = JOURNAL_SOURCE.read_text(encoding="utf-8")
    entries = re.findall(r"### Day (\d+) — (\d{2}/\d{2}/\d{4}) — ([^\n]+)\s+Form summary: ([^\n]+)", source)
    expected = expected_journal_dates()
    if [int(n) for n, _, _, _ in entries] != list(range(1, len(expected) + 1)):
        raise ValueError("Expected one sequential journal entry per weekday")
    if [day for _, day, _, _ in entries] != expected:
        raise ValueError("Journal dates must cover every weekday in the period exactly once")
    return entries


def insert_text(page, rect, text, fontsize=8.7):
    page.insert_font(fontname="SahhaEmbedded", fontfile=str(FONT_DIR / "arial.ttf"))
    remaining = page.insert_textbox(rect, text, fontname="SahhaEmbedded",
                                    fontsize=fontsize, color=(.12, .2, .25),
                                    lineheight=1.12, overlay=True)
    if remaining < 0:
        raise ValueError(f"Journal text does not fit: {text}")


def make_journal(entries):
    before = hashlib.sha256(TEMPLATE.read_bytes()).hexdigest()
    doc = fitz.open(TEMPLATE)
    if len(doc) != 5:
        raise ValueError("The inspected journal template should have five pages")
    # Copy a blank daily page before evaluation; preserve all supervisor content.
    original = fitz.open(TEMPLATE)
    doc.insert_pdf(original, from_page=2, to_page=2, start_at=3)
    original.close()
    continued = doc[3]
    continued.add_redact_annot(fitz.Rect(450, 792, 538, 811), fill=(1, 1, 1))
    continued.apply_redactions()
    insert_text(continued, fitz.Rect(450, 796, 538, 810), "Page 3 (continued)", 8)
    start, end = internship_period()
    details = internship_details()
    assert details["internship_start"] == start.strftime("%d/%m/%Y")
    assert details["internship_end"] == end.strftime("%d/%m/%Y")
    # Replace only the preprinted default level, preserving the rest of the form.
    cover = doc[0]
    cover.add_redact_annot(fitz.Rect(222, 213, 311, 227), fill=(1, 1, 1))
    cover.apply_redactions()
    supervisor_contact = details["contact_role"] == "company_supervisor"
    for x, y, width, text in [
        (224, 185, 290, details["student_name"] or "[Student name to complete]"),
        (224, 214, 290, f"{details['level']} | Class: {details['class']}"),
        (224, 249, 290, details["student_id"]),
        (266, 279, 260, f"{details['company_name']} | Tel: {details['company_phone']}"),
        (270, 299, 255, details["company_address"]),
        (266, 318, 260, details["company_supervisor_name"] or "[Supervisor name to complete]"),
        (257, 336, 260, details["contact_email"] if supervisor_contact else "[Supervisor email to confirm]"),
        (253, 354, 260, details["contact_phone"] if supervisor_contact else "[Supervisor telephone to confirm]"),
        (273, 372, 100, start.strftime("%d/%m/%Y")),
        (405, 372, 120, end.strftime("%d/%m/%Y")),
        (318, 410, 213, "Internship duration: two months"),
    ]:
        insert_text(cover, fitz.Rect(x, y, x + width, y + 19), text, 8.2)
    contact_note = "Draft — evaluation, stamp and signature are reserved for the supervisor."
    if not supervisor_contact:
        contact_note = (f"Additional contact (owner to confirm): {details['contact_email']}"
                        f" | Tel: {details['contact_phone']}")
    insert_text(cover, fitz.Rect(57, 433, 538, 446), contact_note, 7.7)
    insert_text(doc[1], fitz.Rect(57, 75, 538, 87),
                f"Two months: {start:%d/%m/%Y}–{end:%d/%m/%Y} | Monday–Friday entries | Date format: dd/mm/yyyy", 7.5)
    cell_evidence = []
    for page_index, chunk in [(1, entries[:15]), (2, entries[15:30]), (3, entries[30:])]:
        page = doc[page_index]
        rows = sorted(line["bbox"][1]
                      for block in page.get_text("dict")["blocks"] if "lines" in block
                      for line in block["lines"]
                      if 150 < line["bbox"][0] < 156
                      and "".join(span["text"] for span in line["spans"]).isspace())
        if len(rows) < len(chunk):
            raise ValueError("Not enough template rows for the daily journal")
        for top, (number, entry_date, _, summary) in zip(rows, chunk):
            day = int(number)
            insert_text(page, fitz.Rect(62, top + .2, 143, top + 28),
                        entry_date, 8.8)
            insert_text(page, fitz.Rect(153, top + .1, 532, top + 28), summary, 8.6)
            cell_evidence.append({"day": day, "date": entry_date, "pdf_page": page_index + 1,
                                  "font_size": 8.6, "date_confirmed": True})
    if details["student_name"]:
        revision = "_" + re.sub(r"[^A-Za-z0-9]+", "_", details["student_name"]).strip("_")
    else:
        revision = "_supervisor" if supervisor_contact else ""
    path = OUT / f"Internship_Journal_Sahha_15-07-2026_to_15-09-2026_{details['student_id']}{revision}_EN.pdf"
    doc.set_metadata({"title": "Sahha Internship Journal — 15/07/2026 to 15/09/2026",
                      "author": details["student_name"] or f"Student {details['student_id']}",
                      "subject": "Two months — English — dates in dd/mm/yyyy"})
    doc.save(path, garbage=4, deflate=True)
    doc.close()
    after = hashlib.sha256(TEMPLATE.read_bytes()).hexdigest()
    if before != after:
        raise ValueError("Original template changed unexpectedly")
    return path, before, cell_evidence


def validate(report, journal, word, page_layout, cells, template_hash):
    pdf = fitz.open(report)
    daily = fitz.open(journal)
    assert len(pdf) == 30
    assert len(daily) == 6
    expected_dates = expected_journal_dates()
    assert len(cells) == len(expected_dates) == 45
    assert len(pdf.get_toc()) == 30
    texts = [page.get_text() for page in pdf]
    assert all(text.strip() for text in texts)
    source_pages = re.split(r"<!-- PAGE \d{2} -->", REPORT_SOURCE.read_text(encoding="utf-8"))[1:]
    french_pages = re.split(r"<!-- PAGE \d{2} -->",
                            (OUT / "rapport_30_pages.md").read_text(encoding="utf-8"))[1:]
    assert len(source_pages) == len(french_pages) == 30
    # Preserve every chapter/block and table shape in the translation.
    for index, (english, french) in enumerate(zip(source_pages, french_pages), 1):
        english_blocks, french_blocks = parse_blocks(english), parse_blocks(french)
        assert index == 1 or [kind for kind, _ in english_blocks] == [kind for kind, _ in french_blocks], (
            f"Translation structure differs on page {index}")
        for (kind, value), (_, original_value) in zip(english_blocks, french_blocks):
            if kind == "table":
                assert [len(row) for row in value] == [len(row) for row in original_value]
                numeric = lambda rows: re.findall(r"\b\d+(?:[./:]\d+)*\b", " ".join(" ".join(row) for row in rows))
                assert numeric(value) == numeric(original_value), f"Changed table figures on page {index}"
            elif kind == "diagram":
                assert value == original_value
        assert re.findall(r"\[R[\d, R]+\]", english) == re.findall(r"\[R[\d, R]+\]", french)
        assert re.findall(r"https?://\S+", english) == re.findall(r"https?://\S+", french)
    # The template's Arial mapping may extract a visible hyphen as U+00AD.
    compact = lambda text: re.sub(r"\s+", "", unicodedata.normalize("NFKC", text).replace("\u00ad", "-"))
    for index, source in enumerate(source_pages):
        rendered = compact(texts[index])
        for kind, value in parse_blocks(source):
            if kind in {"p", "h1", "h2"}:
                assert compact(value) in rendered or compact(value.upper()) in rendered, (
                    f"Missing rendered paragraph on page {index + 1}: {value[:70]}")
            elif kind == "table":
                for row in value:
                    for cell in row:
                        assert compact(cell) in rendered, f"Missing table cell on page {index + 1}: {cell}"
    for cell, (_, entry_date, _, summary) in zip(cells, journal_entries()):
        page = daily[cell["pdf_page"] - 1]
        assert entry_date in page.get_text(), f"Missing journal date {entry_date}"
        assert compact(summary) in compact(page.get_text()), f"Missing entry {entry_date}"
    date_column = []
    for page in [daily[1], daily[2], daily[3]]:
        date_column.extend(re.findall(r"\d{2}/\d{2}/\d{4}",
                                     page.get_text(clip=fitz.Rect(57, 100 if page.number == 1 else 75, 146, 775))))
    assert date_column == expected_dates
    assert not any("[date" in page.get_text().lower() for page in daily)
    assert "15/07/2026" in daily[0].get_text() and "15/09/2026" in daily[0].get_text()
    assert compact("Internship duration: two months") in compact(daily[0].get_text())
    details = internship_details()
    supplied_keys = ["student_id", "level", "class", "company_name", "company_address",
                     "company_phone", "contact_email", "contact_phone"]
    if details["student_name"]:
        supplied_keys.append("student_name")
    if details["company_supervisor_name"]:
        supplied_keys.append("company_supervisor_name")
    for key in supplied_keys:
        assert compact(details[key]) in compact(daily[0].get_text()), f"Missing journal field {key}"
        assert compact(details[key]) in compact(texts[0]), f"Missing report field {key}"
    assert "4th year" not in daily[0].get_text()
    if details["student_name"]:
        assert "[Student name" not in daily[0].get_text()
        assert pdf.metadata["author"] == daily.metadata["author"] == details["student_name"]
        assert Document(word).core_properties.author == details["student_name"]
    if details["contact_role"] == "company_supervisor":
        cover = daily[0]
        assert compact(details["company_supervisor_name"]) in compact(
            cover.get_text(clip=fitz.Rect(266, 318, 526, 337)))
        assert compact(details["contact_email"]) in compact(
            cover.get_text(clip=fitz.Rect(257, 336, 517, 355)))
        assert compact(details["contact_phone"]) in compact(
            cover.get_text(clip=fitz.Rect(253, 354, 513, 373)))
        assert "owner to confirm" not in cover.get_text()
    original = fitz.open(TEMPLATE)
    signature_rect = fitz.Rect(57, 452, 538, 775)
    assert daily[0].get_pixmap(clip=signature_rect).samples == original[0].get_pixmap(clip=signature_rect).samples
    # Evaluation and recommendations pages remain visually and textually unchanged.
    for output_index, original_index in [(4, 3), (5, 4)]:
        assert daily[output_index].get_text() == original[original_index].get_text()
        assert daily[output_index].get_pixmap().samples == original[original_index].get_pixmap().samples
    import xml.etree.ElementTree as ET
    for name in ["architecture", "data_model", "authentication", "appointment_states",
                 "files", "sharing", "events", "deployment", "pipeline", "usecases"]:
        svg_path = ASSETS / f"{name}.svg"
        ET.parse(svg_path)
        assert "font-family: Sahha" not in svg_path.read_text(encoding="utf-8")
        labels = [node.text or "" for node in ET.parse(svg_path).iter()
                  if node.tag.endswith("}text")]
        untranslated = {label for label, translated in DIAGRAM_LABELS_EN.items() if label != translated}
        assert not any(label in untranslated for label in labels)
    import zipfile
    with zipfile.ZipFile(word) as z:
        xml = z.read("word/document.xml").decode("utf-8")
        assert xml.count('w:type="page"') == 29
        assert len([name for name in z.namelist() if name.startswith("word/media/")]) == 10
        for key in supplied_keys:
            assert escape(details[key]) in xml, f"Missing Word field {key}"
        word_text = compact(" ".join(node.text or "" for node in ET.fromstring(xml).iter()
                                     if node.tag.endswith("}t")))
        for source in source_pages:
            for kind, value in parse_blocks(source):
                values = [cell for row in value for cell in row] if kind == "table" else [value]
                if kind != "diagram":
                    assert all(compact(value) in word_text for value in values), "Missing Word source content"
        assert Document(word).core_properties.language == "en-GB"
    french_validation = json.loads((OUT / "validation_fr.json").read_text(encoding="utf-8"))
    for name in ["Rapport_Sahha_30_pages.pdf", "Rapport_Sahha_modifiable.docx"]:
        assert hashlib.sha256((OUT / name).read_bytes()).hexdigest() == french_validation["artifacts"][name]["sha256"]
    pdf_bounds = []
    for index, page in enumerate(pdf):
        for block in page.get_text("dict")["blocks"]:
            if "lines" not in block:
                continue
            for line in block["lines"]:
                x0, y0, x1, y1 = line["bbox"]
                if x0 < 0 or y0 < 0 or x1 > page.rect.width + 1 or y1 > page.rect.height + 1:
                    pdf_bounds.append({"page": index + 1, "bbox": line["bbox"]})
    assert not pdf_bounds, f"Text outside report pages: {pdf_bounds}"
    result = {
        "generated_on": "2026-10-12", "report_language": "en", "journal_language": "en",
        "report_pages": len(pdf), "journal_pages": len(daily), "journal_days": len(cells),
        "diagram_count": 10, "word_explicit_page_breaks": 29,
        "word_rendered_page_count": "not verified; PDF is the 30-page reference",
        "source_template_sha256": template_hash, "source_template_unchanged": True,
        "supervisor_pages_unchanged": True, "cover_signature_area_unchanged": True,
        "all_source_headings_and_paragraphs_rendered": True, "svg_xml_and_fonts_pass": True,
        "translation_body_structure_and_references_preserved": True,
        "table_figures_preserved": True, "all_table_cells_rendered": True,
        "all_word_source_content_rendered": True, "french_report_and_word_unchanged": True,
        "diagram_labels_language": "en",
        "all_cells_fit": True,
        "report_page_bounds_pass": True, "internship_dates_confirmed": True,
        "internship_start": "15/07/2026", "internship_end": "15/09/2026",
        "date_format": "dd/mm/yyyy", "weekday_coverage_pass": True,
        "schedule_assumption": "Monday-Friday; no holiday/absence information supplied",
        "identities_confirmed": bool(details["student_name"] and details["company_supervisor_name"]),
        "supplied_administrative_fields_rendered": True,
        "supervisor_fields_correctly_assigned": details["contact_role"] == "company_supervisor",
        "administrative_fields_source": DETAILS_SOURCE.name,
        "unconfirmed_fields": [key for key in ["student_name", "company_supervisor_name", "contact_role"]
                               if not details[key]],
        "daily_assignment": "provisional retrospective reconstruction",
        "vm_validation_performed_by_generator": False,
        "page_word_counts": [len(re.findall(r"\S+", text)) for text in texts],
        "page_layout": page_layout, "journal_cells": cells,
        "artifacts": {path.name: {"bytes": path.stat().st_size,
                                    "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
                      for path in [report, journal, word]},
    }
    (OUT / "validation.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    # A montage is a review artifact, not a replacement for full-page inspection.
    from PIL import Image
    montage = Image.new("RGB", (5 * 238, 6 * 355), "#e4eaee")
    for index, page in enumerate(pdf):
        pix = page.get_pixmap(matrix=fitz.Matrix(.38, .38))
        tile = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
        montage.paste(tile, ((index % 5) * 238 + 5, (index // 5) * 355 + 5))
    montage.save(ROOT / "infrastructure/.state/report-review-montage.png")
    for index in [0, 10, 12, 14, 18, 20, 23, 24, 26, 27, 29]:
        pdf[index].get_pixmap(matrix=fitz.Matrix(1.25, 1.25)).save(
            ROOT / f"infrastructure/.state/report-review-{index + 1:02d}.png")
    daily[0].get_pixmap(matrix=fitz.Matrix(1.25, 1.25)).save(ROOT / "infrastructure/.state/journal-review-cover.png")
    daily[1].get_pixmap(matrix=fitz.Matrix(1.25, 1.25)).save(ROOT / "infrastructure/.state/journal-review-daily.png")
    daily[2].get_pixmap(matrix=fitz.Matrix(1.25, 1.25)).save(ROOT / "infrastructure/.state/journal-review-middle-daily.png")
    daily[3].get_pixmap(matrix=fitz.Matrix(1.25, 1.25)).save(ROOT / "infrastructure/.state/journal-review-last-daily.png")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report-only", action="store_true",
                        help="Reuse and revalidate the existing journal without rewriting an open PDF")
    args = parser.parse_args()
    if not TEMPLATE.is_file():
        raise SystemExit(f"Original PDF not found: {TEMPLATE}")
    ASSETS.mkdir(parents=True, exist_ok=True)
    fonts()
    source = REPORT_SOURCE.read_text(encoding="utf-8")
    raw = re.split(r"<!-- PAGE \d{2} -->", source)[1:]
    markers = re.findall(r"<!-- PAGE (\d{2}) -->", source)
    if markers != [f"{index:02d}" for index in range(1, 31)]:
        raise ValueError("Expected exactly 30 consecutive report page markers")
    pages = [parse_blocks(text) for text in raw]
    artwork = diagrams()
    export_diagrams(artwork)
    report, page_layout = make_report(pages, artwork)
    word = make_word(pages)
    if args.report_only:
        previous = json.loads((OUT / "validation.json").read_text(encoding="utf-8"))
        journal_name = next(name for name in previous["artifacts"] if name.startswith("Internship_Journal_"))
        journal = OUT / journal_name
        template_hash, cells = previous["source_template_sha256"], previous["journal_cells"]
        assert hashlib.sha256(TEMPLATE.read_bytes()).hexdigest() == template_hash
    else:
        journal, template_hash, cells = make_journal(journal_entries())
    result = validate(report, journal, word, page_layout, cells, template_hash)
    print(json.dumps({key: result[key] for key in ["report_pages", "journal_pages",
          "journal_days", "diagram_count", "source_template_unchanged", "all_cells_fit"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
