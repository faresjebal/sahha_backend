"""Apply page three of the supplied ESPRIT cover template to the English report.

Reuse the original artwork and text-box geometry, keeping the 29 PDF body pages
and the Word body XML unchanged. No Word automation or network access is needed.
"""

from __future__ import annotations

from copy import deepcopy
import hashlib
import io
import json
from pathlib import Path
import re
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "infrastructure/.state/document-tools"))

import pymupdf as fitz
from lxml import etree as ET
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph
from xml.sax.saxutils import escape

OUT = ROOT / "docs/internship"
TEMPLATES = OUT / "templates"
SOURCE = Path.home() / "Downloads/Page Garde Rapport Stage(Ang).docx"
BASE_PDF = OUT / "Sahha_Internship_Report_30_Pages_EN.pdf"
BASE_WORD = OUT / "Sahha_Internship_Report_Editable_EN.docx"
PDF = OUT / "Sahha_Internship_Report_30_Pages_EN_ESPRIT_Internship.pdf"
WORD = OUT / "Sahha_Internship_Report_Editable_EN_ESPRIT_Internship.docx"
NS = {
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "wp": "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing",
    "a": "http://schemas.openxmlformats.org/drawingml/2006/main",
    "r": "http://schemas.openxmlformats.org/officeDocument/2006/relationships",
    "v": "urn:schemas-microsoft-com:vml",
    "wps": "http://schemas.microsoft.com/office/word/2010/wordprocessingShape",
}


def q(prefix, local):
    return f"{{{NS[prefix]}}}{local}"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def text(node):
    return "".join(node.itertext(q("w", "t")))


def cover_blocks(details):
    subtitle = re.search(r"^## (.+)$", (OUT / "report_30_pages_en.md").read_text(encoding="utf-8"), re.M).group(1)
    # text, font size, bold, alignment (left=0, centre=1, right=2), colour
    return {
        "INFORMATION TECHNOLOGY": [("INFORMATION TECHNOLOGY", 20, True, 0, "000000")],
        "2022 - 2023": [("2025–2026", 28, True, 2, "C00000")],
        "TITLE": [("SAHHA", 25, True, 0, "000000"),
                  (subtitle, 13, True, 0, "000000"),
                  ("Engineering Internship Report — Version 1", 9, False, 0, "000000")],
        "By:": [
            (f"By: {details['student_name']}", 14, True, 0, "000000"),
            (f"Student ID: {details['student_id']} · Level: {details['level']} · Class: {details['class']}", 10, False, 0, "000000"),
            (f"Corporate Internship Supervisor: {details['company_supervisor_name']}", 12, True, 0, "000000"),
            (f"Supervisor contact: {details['contact_email']} · {details['contact_phone']}", 9, False, 0, "000000"),
            (f"Internship period: {details['internship_start']} — {details['internship_end']} · Duration: two months", 10, False, 0, "000000"),
        ],
        "LOGO ENTREPRISE": [
            (f"Host company: {details['company_name']}", 12, True, 1, "000000"),
            (details["company_address"], 8, False, 1, "000000"),
            (f"Company telephone: {details['company_phone']}", 8, False, 1, "000000"),
        ],
        "REPORT HEADING": [("ENGINEERING INTERNSHIP REPORT", 17.5, True, 1, "000000")],
        "INTERNSHIP BANNER": [("ENGINEERING INTERNSHIP", 20.5, True, 1, "FFFFFF")],
    }


def field_key(value):
    value = " ".join(value.split())
    for prefix in ["INFORMATION TECHNOLOGY", "2022 - 2023", "TITLE", "By:", "LOGO ENTREPRISE",
                   "REPORT HEADING", "INTERNSHIP BANNER"]:
        if value.startswith(prefix):
            return prefix
    raise ValueError(f"Unexpected template text box: {value}")


def add_heading_mask(cover, rect, key, fill):
    """Overlay a native document shape on wording baked into the artwork."""
    title = next(anchor for anchor in cover.findall(".//wp:anchor", NS)
                 if text(anchor).strip() == "TITLE")
    run = deepcopy(title.getparent().getparent())
    anchor = run.find(".//wp:anchor", NS)
    anchor.set("relativeHeight", str(251690000 + len(cover)))
    x, y, width, height = [round(value * 12700) for value in rect]
    for name, offset in [("positionH", x), ("positionV", y)]:
        position = anchor.find(f"wp:{name}", NS)
        position.set("relativeFrom", "page")
        position.find("wp:posOffset", NS).text = str(offset)
    extent = anchor.find("wp:extent", NS)
    extent.set("cx", str(width))
    extent.set("cy", str(height))
    shape_props = anchor.find(".//wps:spPr", NS)
    a_ns = "{" + NS["a"] + "}"
    for extent in shape_props.findall(".//a:ext", NS):
        extent.set("cx", str(width))
        extent.set("cy", str(height))
    for child in list(shape_props):
        if ET.QName(child).localname in {"noFill", "solidFill", "gradFill", "ln"}:
            shape_props.remove(child)
    solid = ET.SubElement(shape_props, a_ns + "solidFill")
    ET.SubElement(solid, a_ns + "srgbClr", {"val": fill})
    line = ET.SubElement(shape_props, a_ns + "ln")
    ET.SubElement(line, a_ns + "noFill")
    content = anchor.find(".//w:txbxContent", NS)
    for child in list(content):
        content.remove(child)
    paragraph = ET.SubElement(content, q("w", "p"))
    ET.SubElement(ET.SubElement(paragraph, q("w", "r")), q("w", "t")).text = key
    for fallback in run.xpath('.//*[local-name()="Fallback"]'):
        fallback.getparent().remove(fallback)
    cover.append(run)


def load_cover():
    raw = SOURCE.read_bytes()
    with zipfile.ZipFile(io.BytesIO(raw)) as archive:
        root = ET.fromstring(archive.read("word/document.xml"))
        body = root.find("w:body", NS)
        page = 1
        candidates = []
        for node in body:
            page += len(node.findall(".//w:lastRenderedPageBreak", NS))
            if page == 3 and node.findall(".//wp:anchor", NS):
                candidates.append(node)
        assert len(candidates) == 1, "Expected the original third-page cover paragraph"
        cover = deepcopy(candidates[0])
        section = deepcopy(body.find("w:sectPr", NS))
        margin = section.find("w:pgMar", NS)
        left, top = int(margin.get(q("w", "left"))) * 635, int(margin.get(q("w", "top"))) * 635
        relationships = ET.fromstring(archive.read("word/_rels/document.xml.rels"))
        rels = {node.get("Id"): node.get("Target") for node in relationships}
        anchors = cover.findall(".//wp:anchor", NS)
        assert len(anchors) == 6
        shapes = []
        background = None
        for anchor in anchors:
            x = int(anchor.find("wp:positionH/wp:posOffset", NS).text) + left
            y = int(anchor.find("wp:positionV/wp:posOffset", NS).text) + top
            extent = anchor.find("wp:extent", NS)
            rect = [x / 12700, y / 12700, int(extent.get("cx")) / 12700, int(extent.get("cy")) / 12700]
            for name, position in [("positionH", x), ("positionV", y)]:
                element = anchor.find(f"wp:{name}", NS)
                element.set("relativeFrom", "page")
                element.find("wp:posOffset", NS).text = str(position)
            content = anchor.find(".//w:txbxContent", NS)
            if content is None:
                image = anchor.find(".//a:blip", NS)
                assert image is not None
                background = archive.read("word/" + rels[image.get(q("r", "embed"))])
                image.set(q("r", "embed"), "rIdEspritCover")
                shapes.append({"type": "background", "rect": rect})
            else:
                shapes.append({"type": "text", "key": field_key(text(content)), "rect": rect})
        assert background is not None
    for key, rect, fill in [
        ("REPORT HEADING", [190, 178, 334, 34], "DFE0E1"),
        ("INTERNSHIP BANNER", [140, 253, 415, 32], "8C1F21"),
    ]:
        add_heading_mask(cover, rect, key, fill)
        shapes.append({"type": "text", "key": key, "rect": rect, "mask_fill": fill})
    return raw, cover, section, background, shapes


def set_box_text(content, blocks):
    for child in list(content):
        content.remove(child)
    for value, size, bold, alignment, colour in blocks:
        para = ET.SubElement(content, q("w", "p"))
        props = ET.SubElement(para, q("w", "pPr"))
        ET.SubElement(props, q("w", "jc"), {q("w", "val"): ["left", "center", "right"][alignment]})
        ET.SubElement(props, q("w", "spacing"), {q("w", "before"): "0", q("w", "after"): "60",
                                                     q("w", "line"): str(round(size * 1.2 * 20)), q("w", "lineRule"): "exact"})
        run = ET.SubElement(para, q("w", "r"))
        rp = ET.SubElement(run, q("w", "rPr"))
        ET.SubElement(rp, q("w", "rFonts"), {q("w", "ascii"): "Arial", q("w", "hAnsi"): "Arial"})
        ET.SubElement(rp, q("w", "sz"), {q("w", "val"): str(round(size * 2))})
        ET.SubElement(rp, q("w", "color"), {q("w", "val"): colour})
        ET.SubElement(rp, q("w", "lang"), {q("w", "val"): "en-GB"})
        if bold:
            ET.SubElement(rp, q("w", "b"))
        ET.SubElement(run, q("w", "t")).text = value


def make_cover_pdf(background, shapes, blocks, size):
    buffer = io.BytesIO()
    canvas = Canvas(buffer, pagesize=size)
    for name, file in [("CoverArial", "arial.ttf"), ("CoverArialBold", "arialbd.ttf")]:
        pdfmetrics.registerFont(TTFont(name, str(Path("C:/Windows/Fonts") / file)))
    from reportlab.lib.utils import ImageReader
    image_rect = next(shape["rect"] for shape in shapes if shape["type"] == "background")
    x, y, width, height = image_rect
    canvas.drawImage(ImageReader(io.BytesIO(background)), x, size[1] - y - height, width, height)
    for shape in shapes:
        if "mask_fill" in shape:
            x, top, width, height = shape["rect"]
            canvas.setFillColor("#" + shape["mask_fill"])
            canvas.rect(x, size[1] - top - height, width, height, stroke=0, fill=1)
    for shape in shapes:
        if shape["type"] != "text":
            continue
        x, top, width, height = shape["rect"]
        x, top, width, available = x + 7.2, top + 3.6, width - 14.4, height - 7.2
        used = 0
        for value, font_size, bold, alignment, colour in blocks[shape["key"]]:
            style = ParagraphStyle("cover", fontName="CoverArialBold" if bold else "CoverArial",
                                   fontSize=font_size, leading=font_size * 1.2, alignment=alignment,
                                   textColor="#" + colour)
            item = Paragraph(escape(value), style)
            _, paragraph_height = item.wrap(width, available)
            used += paragraph_height
            assert used <= available, f"Cover box overflow: {shape['key']}"
            item.drawOn(canvas, x, size[1] - top - used)
            used += 3
    canvas.showPage()
    canvas.save()
    return fitz.open(stream=buffer.getvalue(), filetype="pdf")


def report_body_nodes(root):
    body = root.find("w:body", NS)
    first_break = next(i for i, node in enumerate(body) if node.find('.//w:br[@w:type="page"]', NS) is not None)
    return list(body)[first_break + 1:]


def make_word(cover, section, background, blocks):
    # Modern DrawingML is retained; removing the legacy duplicate VML fallback
    # prevents duplicated text and avoids Word's old compatibility pagination.
    for fallback in cover.xpath('.//*[local-name()="Fallback"]'):
        fallback.getparent().remove(fallback)
    for marker in cover.findall(".//w:lastRenderedPageBreak", NS):
        marker.getparent().remove(marker)
    for content in cover.findall(".//w:txbxContent", NS):
        set_box_text(content, blocks[field_key(text(content))])
    for drawing_props in cover.findall(".//wps:bodyPr", NS):
        for key, value in [("lIns", "91440"), ("rIns", "91440"), ("tIns", "45720"), ("bIns", "45720")]:
            drawing_props.set(key, value)
    props = cover.find("w:pPr", NS)
    if props is None:
        props = ET.Element(q("w", "pPr"))
        cover.insert(0, props)
    for child in list(props):
        props.remove(child)
    ET.SubElement(props, q("w", "spacing"), {q("w", "before"): "0", q("w", "after"): "0", q("w", "line"): "1", q("w", "lineRule"): "exact"})
    with zipfile.ZipFile(BASE_WORD) as original:
        document = ET.fromstring(original.read("word/document.xml"))
        old_body = document.find("w:body", NS)
        nodes = report_body_nodes(document)
        largest_id = max(int(node.get("id")) for node in document.findall(".//wp:docPr", NS))
        for offset, node in enumerate(cover.findall(".//wp:docPr", NS), 1):
            node.set("id", str(largest_id + offset))
        for child in list(old_body):
            old_body.remove(child)
        old_body.append(cover)
        section_para = ET.SubElement(old_body, q("w", "p"))
        section_props = ET.SubElement(section_para, q("w", "pPr"))
        section.insert(0, ET.Element(q("w", "type"), {q("w", "val"): "nextPage"}))
        section_props.append(section)
        for node in nodes:
            old_body.append(node)
        relationships = ET.fromstring(original.read("word/_rels/document.xml.rels"))
        rel_ns = "http://schemas.openxmlformats.org/package/2006/relationships"
        ET.SubElement(relationships, f"{{{rel_ns}}}Relationship", {
            "Id": "rIdEspritCover", "Type": NS["r"] + "/image", "Target": "media/esprit-cover-page3.png"})
        with zipfile.ZipFile(WORD, "w", zipfile.ZIP_DEFLATED) as output:
            for info in original.infolist():
                raw = original.read(info.filename)
                if info.filename == "word/document.xml":
                    raw = ET.tostring(document, encoding="UTF-8", xml_declaration=True, standalone=True)
                elif info.filename == "word/_rels/document.xml.rels":
                    raw = ET.tostring(relationships, encoding="UTF-8", xml_declaration=True, standalone=True)
                output.writestr(info, raw)
            output.writestr("word/media/esprit-cover-page3.png", background)
    return nodes


def main():
    TEMPLATES.mkdir(parents=True, exist_ok=True)
    details = json.loads((OUT / "internship_details.json").read_text(encoding="utf-8"))
    blocks = cover_blocks(details)
    source, cover, section, background, shapes = load_cover()
    (TEMPLATES / "esprit_cover_page3_background.png").write_bytes(background)
    baseline_pdf_hash, baseline_word_hash = sha(BASE_PDF.read_bytes()), sha(BASE_WORD.read_bytes())
    baseline = fitz.open(BASE_PDF)
    assert len(baseline) == 30
    cover_pdf = make_cover_pdf(background, shapes, blocks, tuple(baseline[0].rect[2:]))
    result = fitz.open()
    result.insert_pdf(cover_pdf)
    result.insert_pdf(baseline, from_page=1)
    result.set_metadata(baseline.metadata)
    result.set_toc(baseline.get_toc())
    result.save(PDF, garbage=4, deflate=True)
    nodes = make_word(cover, section, background, blocks)
    output = fitz.open(PDF)
    assert len(output) == 30 and len(output.get_toc()) == 30
    for i in range(1, 30):
        assert output[i].get_text() == baseline[i].get_text(), f"Body text changed: page {i + 1}"
        assert output[i].get_pixmap().samples == baseline[i].get_pixmap().samples, f"Body pixels changed: page {i + 1}"
    compact = lambda value: re.sub(r"\s+", "", value)
    for group in blocks.values():
        for value, *_ in group:
            assert compact(value) in compact(output[0].get_text()), f"Missing cover field: {value}"
    for block in output[0].get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            assert output[0].rect.contains(fitz.Rect(line["bbox"])), "Cover text outside page"
    with zipfile.ZipFile(WORD) as word:
        tree = ET.fromstring(word.read("word/document.xml"))
        body = tree.find("w:body", NS)
        new_nodes = list(body)[2:]
        assert len(new_nodes) == len(nodes)
        assert all(ET.tostring(a) == ET.tostring(b) for a, b in zip(nodes, new_nodes)), "Word body XML changed"
        assert len(tree.findall(".//w:sectPr", NS)) == 2
        assert tree.find(".//w:sectPr", NS)[0].tag == q("w", "type")
        assert len(tree.findall('.//w:br[@w:type="page"]', NS)) == 28
        assert len(tree.findall(".//wp:docPr", NS)) == 18  # eight cover objects + ten original diagrams
        assert word.read("word/media/esprit-cover-page3.png") == background
        for group in blocks.values():
            for value, *_ in group:
                assert value in text(tree), f"Missing editable cover field: {value}"
        assert not re.search(r"graduat\w*|academic\s+supervisor|national engineering degree", text(tree), re.I)
    assert not re.search(r"graduat\w*|academic\s+supervisor|national engineering degree", " ".join(page.get_text() for page in output), re.I)
    assert sha(SOURCE.read_bytes()) == sha(source), "Original template changed"
    assert sha(BASE_PDF.read_bytes()) == baseline_pdf_hash and sha(BASE_WORD.read_bytes()) == baseline_word_hash
    evidence = {
        "updated_on": "2026-10-14", "source_template": str(SOURCE), "source_page": 3,
        "source_template_sha256": sha(source), "original_template_unchanged": True,
        "cover_artwork_sha256": sha(background), "cover_geometry": shapes,
        "report_pages": len(output), "body_pages_text_and_pixels_unchanged": 29,
        "word_body_xml_unchanged": True, "word_cover_native_editable": True,
        "word_rendered_pagination": "not verified; PDF is the 30-page reference",
        "previous_english_report_pdf_and_word_unchanged": True,
        "baseline_pdf_sha256": baseline_pdf_hash, "baseline_word_sha256": baseline_word_hash,
        "all_cover_fields_rendered": True,
        "cover_text_bounds_pass": True,
        "internship_headings_applied": True, "academic_supervisor_field_removed": True,
        "artifacts": {p.name: {"bytes": p.stat().st_size, "sha256": sha(p.read_bytes())} for p in [PDF, WORD]},
    }
    (OUT / "validation_esprit_cover.json").write_text(json.dumps(evidence, indent=2) + "\n", encoding="utf-8")
    (OUT / "templates/esprit_cover_page3.json").write_text(json.dumps({"source_page": 3, "source_sha256": sha(source), "shapes": shapes}, indent=2) + "\n", encoding="utf-8")
    output[0].get_pixmap(matrix=fitz.Matrix(1.5, 1.5)).save(ROOT / "infrastructure/.state/esprit-cover/updated-report-cover.png")
    print(json.dumps({"report_pages": 30, "preserved_body_pages": 29, "editable_cover": True, "original_template_unchanged": True}))


if __name__ == "__main__":
    main()
