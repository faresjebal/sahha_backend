"""Package Sahha scenes using the complete python-pptx default template.

The template, notes master and license are vendored beside this module. A
rendered-image variant provides a compatibility copy while retaining the same
speaker notes, slide order and hidden appendices.
"""
from datetime import datetime, timezone
from copy import deepcopy
from html import escape
from pathlib import Path
import posixpath
import xml.etree.ElementTree as ET
from zipfile import ZipFile, ZIP_DEFLATED

P = 'http://schemas.openxmlformats.org/presentationml/2006/main'
A = 'http://schemas.openxmlformats.org/drawingml/2006/main'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
PKG = 'http://schemas.openxmlformats.org/package/2006/relationships'
CT = 'http://schemas.openxmlformats.org/package/2006/content-types'
NS = {'p':P, 'a':A, 'r':R}
for prefix, namespace in NS.items():
    ET.register_namespace(prefix, namespace)
TEMPLATES = Path(__file__).resolve().parent/'presentation_templates'


def xml(root):
    # Windows' OPC reader expects the package control parts in their default
    # namespace, despite otherwise equivalent namespace-prefixed XML.
    namespace = root.tag.partition('}')[0].removeprefix('{')
    if namespace in (PKG,CT,'http://schemas.openxmlformats.org/officeDocument/2006/extended-properties'):
        ET.register_namespace('',namespace)
    return ET.tostring(root, encoding='utf-8', xml_declaration=True)


def rels(items):
    root = ET.Element(f'{{{PKG}}}Relationships')
    for identifier, kind, target in items:
        ET.SubElement(root, f'{{{PKG}}}Relationship', Id=identifier, Type=R+'/'+kind, Target=target)
    return xml(root)


def write_presentation(slides, target, shape_xml, fill_xml, group_xml, width, height, emu, image_paths=None):
    with ZipFile(TEMPLATES/'default.pptx') as template:
        parts = {name:template.read(name) for name in template.namelist()}
    types = ET.fromstring(parts['[Content_Types].xml'])

    def content_type(name, kind):
        for existing in types:
            if existing.attrib.get('PartName') == '/'+name:
                types.remove(existing)
        ET.SubElement(types, f'{{{CT}}}Override', PartName='/'+name,
                      ContentType='application/vnd.openxmlformats-officedocument.'+kind+'+xml')

    # Keep the standard global theme, view/presentation properties and master
    # relationships. New slide relationships use IDs outside the template range.
    presentation = ET.fromstring(parts['ppt/presentation.xml'])
    relationships = ET.fromstring(parts['ppt/_rels/presentation.xml.rels'])
    master_list = presentation.find('p:sldMasterIdLst', NS)
    position = list(presentation).index(master_list)+1
    with_notes = any(getattr(s, 'notes', '') for s in slides)
    if with_notes:
        master_ids = ET.Element(f'{{{P}}}notesMasterIdLst')
        ET.SubElement(master_ids, f'{{{P}}}notesMasterId', {f'{{{R}}}id':'rIdSahhaNotes'})
        presentation.insert(position, master_ids)
        position += 1
        ET.SubElement(relationships, f'{{{PKG}}}Relationship', Id='rIdSahhaNotes',
                      Type=R+'/notesMaster', Target='notesMasters/notesMaster1.xml')
        parts['ppt/notesMasters/notesMaster1.xml'] = (TEMPLATES/'notesMaster.xml').read_bytes()
        parts['ppt/notesMasters/_rels/notesMaster1.xml.rels'] = rels([('rId1','theme','../theme/theme2.xml')])
        parts['ppt/theme/theme2.xml'] = parts['ppt/theme/theme1.xml']
        content_type('ppt/notesMasters/notesMaster1.xml','presentationml.notesMaster')
        content_type('ppt/theme/theme2.xml','theme')
    slide_ids = ET.Element(f'{{{P}}}sldIdLst')
    presentation.insert(position, slide_ids)
    presentation.find('p:sldSz', NS).attrib.update(cx=str(width*emu), cy=str(height*emu), type='screen16x9')

    # Remove the template's stale thumbnail, and replace its personal metadata.
    root_rels = ET.fromstring(parts['_rels/.rels'])
    for item in list(root_rels):
        if item.attrib['Type'].endswith('/thumbnail'):
            root_rels.remove(item)
            parts.pop(item.attrib['Target'], None)
    parts['_rels/.rels'] = xml(root_rels)
    now = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    parts['docProps/core.xml'] = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
        'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" '
        'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
        '<dc:title>Sahha — Engineering Internship</dc:title><dc:creator>Mohamed Fares Jebali</dc:creator>'
        '<cp:lastModifiedBy>Sahha presentation builder</cp:lastModifiedBy>'
        f'<dcterms:created xsi:type="dcterms:W3CDTF">{now}</dcterms:created>'
        f'<dcterms:modified xsi:type="dcterms:W3CDTF">{now}</dcterms:modified></cp:coreProperties>').encode('utf-8')
    app = ET.fromstring(parts['docProps/app.xml'])
    extended = 'http://schemas.openxmlformats.org/officeDocument/2006/extended-properties'
    for tag, value in [('Slides',len(slides)),('Notes',len(slides) if with_notes else 0),
                       ('HiddenSlides',sum(getattr(s,'appendix',False) for s in slides)),
                       ('Application','Sahha presentation builder'),('PresentationFormat','On-screen Show (16:9)')]:
        node = app.find(f'{{{extended}}}'+tag)
        if node is None:
            node = ET.SubElement(app,f'{{{extended}}}'+tag)
        node.text = str(value)
    # Keep counts/title vectors consistent with the actual parts.
    vt = 'http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes'
    for child in list(app):
        if child.tag.endswith(('HeadingPairs','TitlesOfParts')):
            app.remove(child)
    headings = ET.SubElement(app, f'{{{extended}}}HeadingPairs')
    vector = ET.SubElement(headings, f'{{{vt}}}vector', size='4', baseType='variant')
    for tag,value in [('lpstr','Theme'),('i4','1'),('lpstr','Slide Titles'),('i4',str(len(slides)))]:
        ET.SubElement(ET.SubElement(vector,f'{{{vt}}}variant'),f'{{{vt}}}'+tag).text=value
    titles = ET.SubElement(app, f'{{{extended}}}TitlesOfParts')
    vector = ET.SubElement(titles, f'{{{vt}}}vector', size=str(len(slides)+1), baseType='lpstr')
    ET.SubElement(vector,f'{{{vt}}}lpstr').text='Office Theme'
    for slide in slides:
        ET.SubElement(vector,f'{{{vt}}}lpstr').text=slide.name
    parts['docProps/app.xml'] = xml(app)

    if image_paths is not None:
        assert len(image_paths) == len(slides)
        if not any(node.attrib.get('Extension')=='png' for node in types):
            types.insert(0,ET.Element(f'{{{CT}}}Default',Extension='png',ContentType='image/png'))
    for index, slide in enumerate(slides, 1):
        identifier = f'rIdSahhaSlide{index}'
        ET.SubElement(slide_ids, f'{{{P}}}sldId', {'id':str(255+index),f'{{{R}}}id':identifier})
        ET.SubElement(relationships,f'{{{PKG}}}Relationship', Id=identifier, Type=R+'/slide',Target=f'slides/slide{index}.xml')
        slide_rels = [('rId1','slideLayout','../slideLayouts/slideLayout7.xml')]
        if image_paths is None:
            shapes = ''.join(shape_xml(n,j) for j,n in enumerate(slide.nodes,2))
        else:
            parts[f'ppt/media/slide{index}.png'] = Path(image_paths[index-1]).read_bytes()
            slide_rels += [('rIdImage','image',f'../media/slide{index}.png')]
            shapes = ('<p:pic><p:nvPicPr><p:cNvPr id="2" name="Slide appearance"/>'
                '<p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr/></p:nvPicPr>'
                '<p:blipFill><a:blip r:embed="rIdImage"/><a:stretch><a:fillRect/></a:stretch></p:blipFill>'
                f'<p:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{width*emu}" cy="{height*emu}"/>'
                '</a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>')
        hidden = ' show="0"' if getattr(slide,'appendix',False) else ''
        parts[f'ppt/slides/slide{index}.xml'] = (f'<p:sld xmlns:p="{P}" xmlns:a="{A}" xmlns:r="{R}"{hidden}>'
            f'<p:cSld name="{escape(slide.name,quote=True)}"><p:bg><p:bgPr>{fill_xml(slide.bg)}<a:effectLst/>'
            f'</p:bgPr></p:bg><p:spTree>{group_xml()}{shapes}</p:spTree></p:cSld>'
            '<p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>'
            '<p:transition spd="med" advClick="1"><p:fade/></p:transition></p:sld>').encode('utf-8')
        content_type(f'ppt/slides/slide{index}.xml','presentationml.slide')
        if with_notes:
            slide_rels += [('rIdNotes','notesSlide',f'../notesSlides/notesSlide{index}.xml')]
            notes = ET.parse(TEMPLATES/'notes.xml').getroot()
            notes_tree = notes.find('p:cSld/p:spTree',NS)
            master = ET.parse(TEMPLATES/'notesMaster.xml').getroot()
            for original in master.findall('p:cSld/p:spTree/p:sp',NS):
                ph = original.find('p:nvSpPr/p:nvPr/p:ph',NS)
                if ph is None or ph.attrib.get('type') not in ('body','sldImg','sldNum'):
                    continue
                shape = deepcopy(original)
                shape.find('p:nvSpPr/p:cNvPr',NS).set('id',str(len(notes_tree)+1))
                notes_tree.append(shape)
            for shape in notes.findall('p:cSld/p:spTree/p:sp',NS):
                placeholder = shape.find('p:nvSpPr/p:nvPr/p:ph',NS)
                body = shape.find('p:txBody',NS)
                if body is None:
                    continue
                for paragraph in body.findall('a:p',NS):
                    body.remove(paragraph)
                kind = placeholder.attrib.get('type')
                lines = getattr(slide,'notes','').split('\n') if kind == 'body' else [str(index) if kind == 'sldNum' else '']
                for line in lines:
                    paragraph = ET.SubElement(body,f'{{{A}}}p')
                    run = ET.SubElement(paragraph,f'{{{A}}}r')
                    ET.SubElement(run,f'{{{A}}}rPr',lang=getattr(slide,'language','en-US'),sz='1200')
                    ET.SubElement(run,f'{{{A}}}t').text=line
            parts[f'ppt/notesSlides/notesSlide{index}.xml'] = xml(notes)
            parts[f'ppt/notesSlides/_rels/notesSlide{index}.xml.rels'] = rels([
                ('rId1','notesMaster','../notesMasters/notesMaster1.xml'),('rId2','slide',f'../slides/slide{index}.xml')])
            content_type(f'ppt/notesSlides/notesSlide{index}.xml','presentationml.notesSlide')
        parts[f'ppt/slides/_rels/slide{index}.xml.rels'] = rels(slide_rels)

    parts['ppt/presentation.xml'] = xml(presentation)
    parts['ppt/_rels/presentation.xml.rels'] = xml(relationships)
    parts['[Content_Types].xml'] = xml(types)
    for name, data in parts.items():
        if name.endswith(('.xml','.rels')):
            root = ET.fromstring(data)
            if name.endswith('.rels'):
                base = '' if name == '_rels/.rels' else posixpath.dirname(posixpath.dirname(name))
                ids = [node.attrib['Id'] for node in root]
                assert len(ids)==len(set(ids)), name
                for node in root:
                    if node.attrib.get('TargetMode') != 'External':
                        resolved = posixpath.normpath(posixpath.join(base,node.attrib['Target']))
                        assert resolved in parts, (name,resolved)
    with ZipFile(target,'w',ZIP_DEFLATED) as package:
        for name, data in parts.items():
            package.writestr(name,data)
    return len(parts)
