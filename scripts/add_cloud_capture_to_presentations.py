#!/usr/bin/env python3
"""Add genuine screenshots and bundled video links to NEW EN/FR PowerPoint copies.

Uses the existing compatible decks and standard-library Open XML. Originals stay intact.
No media is generated, invented or marked complete by this formatter.
"""
from hashlib import sha256
import json
from pathlib import Path
import posixpath
import re
import struct
import sys
import urllib.parse
import xml.etree.ElementTree as ET
from zipfile import ZipFile, ZIP_DEFLATED

P = 'http://schemas.openxmlformats.org/presentationml/2006/main'
A = 'http://schemas.openxmlformats.org/drawingml/2006/main'
R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
REL = 'http://schemas.openxmlformats.org/package/2006/relationships'
CT = 'http://schemas.openxmlformats.org/package/2006/content-types'
for prefix, namespace in [('p', P), ('a', A), ('r', R)]: ET.register_namespace(prefix, namespace)
BASE = Path.home()/'Desktop/Sahha-Presentations/Requirements-Revision'
MEDIA = BASE/'Cloud-Evidence'
LANGUAGES = {
    'en': {'source': 'English-Compatible.pptx', 'target': 'English-With-Demo.pptx',
           'title': 'The application in practice', 'video': 'Application demonstration',
           'click': 'Click the image to open the bundled 2-minute video.',
           'synthetic': 'Genuine deployed application · synthetic demonstration data',
           'evidence': 'Recorded use-case evidence', 'limit': 'Observed limitation: security scan pending; download remains blocked.'},
    'fr': {'source': 'Francais-Compatible.pptx', 'target': 'Francais-With-Demo.pptx',
           'title': "L’application en pratique", 'video': "Démonstration de l’application",
           'click': 'Cliquer sur l’image pour ouvrir la vidéo jointe de 2 minutes.',
           'synthetic': 'Application réellement déployée · données de démonstration fictives',
           'evidence': 'Preuves des cas d’utilisation', 'limit': 'Limite observée : analyse de sécurité en attente ; téléchargement bloqué.'},
}
FRENCH_TITLES = {
    'UC-01': 'Organisation et équipe', 'UC-02': 'Disponibilités, patient, rendez-vous et accueil',
    'UC-03': 'Consultation et finalisation immuable', 'UC-04': 'Document médical privé et contrôle de sécurité',
    'UC-05': 'Messagerie entre médecins', 'UC-06': 'Partage ciblé avec consentement',
    'UC-07': 'Révocation et refus d’accès', 'UC-08': 'Espace patient et rendez-vous',
}


def element(parent, namespace, name, attributes=None, text=None):
    node = ET.SubElement(parent, '{'+namespace+'}'+name, attributes or {})
    if text is not None: node.text = text
    return node


def xml(root):
    return ET.tostring(root, encoding='utf-8', xml_declaration=True)


def append_xml(original, container, fragment):
    # Preserve original root namespace declarations, including prefixes named by
    # mc:Ignorable. ElementTree alone can drop those declarations on reserialise.
    text = original.decode('utf-8')
    pattern = r'</(?:[A-Za-z_][\w.-]*:)?'+container+r'\s*>'
    addition = ET.tostring(fragment,encoding='unicode')
    updated, count = re.subn(pattern,lambda match:addition+match.group(),text,count=1)
    if count!=1: raise ValueError('Expected presentation XML container is absent.')
    return updated.encode('utf-8')


def confined(directory, relative):
    result = (directory/relative).resolve(strict=True)
    if not result.is_relative_to(directory.resolve()) or not result.is_file():
        raise ValueError('Media path is outside the capture directory.')
    return result


def relationships(layout):
    rels = ET.Element('{'+REL+'}Relationships')
    element(rels, REL, 'Relationship', {'Id': 'rId1', 'Type': R+'/slideLayout', 'Target': layout})
    return rels


class Slide:
    def __init__(self, width, height, language, hidden=False):
        self.width, self.height, self.language = width, height, language
        self.root = ET.Element('{'+P+'}sld', {'show': '0'} if hidden else {})
        common = element(self.root, P, 'cSld')
        background = element(common, P, 'bg')
        properties = element(background, P, 'bgPr')
        element(element(properties, A, 'solidFill'), A, 'srgbClr', {'val': 'F4F6F1'})
        element(properties, A, 'effectLst')
        self.tree = element(common, P, 'spTree')
        group = element(self.tree, P, 'nvGrpSpPr')
        element(group, P, 'cNvPr', {'id': '1', 'name': ''})
        element(group, P, 'cNvGrpSpPr'); element(group, P, 'nvPr')
        transform = element(element(self.tree, P, 'grpSpPr'), A, 'xfrm')
        for name, attr in [('off', {'x':'0','y':'0'}), ('ext', {'cx':'0','cy':'0'}),
                           ('chOff', {'x':'0','y':'0'}), ('chExt', {'cx':'0','cy':'0'})]:
            element(transform, A, name, attr)
        element(element(self.root, P, 'clrMapOvr'), A, 'masterClrMapping')
        self.next_id = 2

    def transform(self, parent, x, y, width, height):
        node = element(parent, A, 'xfrm')
        element(node, A, 'off', {'x':str(round(x*self.width/1280)), 'y':str(round(y*self.height/720))})
        element(node, A, 'ext', {'cx':str(round(width*self.width/1280)), 'cy':str(round(height*self.height/720))})

    def text(self, x, y, width, height, text, size=18, color='173D34'):
        shape = element(self.tree, P, 'sp')
        nonvisual = element(shape, P, 'nvSpPr')
        element(nonvisual, P, 'cNvPr', {'id':str(self.next_id), 'name':'Capture caption '+str(self.next_id)})
        self.next_id += 1
        element(nonvisual, P, 'cNvSpPr', {'txBox':'1'}); element(nonvisual, P, 'nvPr')
        props = element(shape, P, 'spPr'); self.transform(props, x, y, width, height)
        element(element(props, A, 'prstGeom', {'prst':'rect'}), A, 'avLst')
        element(props, A, 'noFill'); element(element(props, A, 'ln'), A, 'noFill')
        body = element(shape, P, 'txBody')
        element(body, A, 'bodyPr', {'wrap':'square','lIns':'0','rIns':'0','tIns':'0','bIns':'0'})
        element(body, A, 'lstStyle')
        for line in text.split('\n'):
            paragraph = element(body, A, 'p')
            run = element(paragraph, A, 'r')
            properties = element(run, A, 'rPr', {'lang':'fr-FR' if self.language=='fr' else 'en-US', 'sz':str(size*100)})
            element(element(properties, A, 'solidFill'), A, 'srgbClr', {'val':color})
            element(properties, A, 'latin', {'typeface':'Aptos'})
            element(run, A, 't', text=line)

    def picture(self, x, y, width, height, relationship, hyperlink=None):
        picture = element(self.tree, P, 'pic')
        nonvisual = element(picture, P, 'nvPicPr')
        metadata = element(nonvisual, P, 'cNvPr', {'id':str(self.next_id), 'name':'Genuine Sahha capture '+str(self.next_id),
                                                  'descr':'Unmodified screenshot of the deployed Sahha application with synthetic data.'})
        self.next_id += 1
        if hyperlink: element(metadata, A, 'hlinkClick', {'{'+R+'}id':hyperlink})
        element(element(nonvisual, P, 'cNvPicPr'), A, 'picLocks', {'noChangeAspect':'1'})
        element(nonvisual, P, 'nvPr')
        fill = element(picture, P, 'blipFill')
        element(fill, A, 'blip', {'{'+R+'}embed':relationship})
        element(element(fill, A, 'stretch'), A, 'fillRect')
        props = element(picture, P, 'spPr'); self.transform(props, x, y, width, height)
        element(element(props, A, 'prstGeom', {'prst':'rect'}), A, 'avLst')


def add_image(package, rels, file, unique, rid):
    data = file.read_bytes()
    if data[:8] != b'\x89PNG\r\n\x1a\n' or struct.unpack('>II', data[16:24]) != (1920,1080):
        raise ValueError('Expected a genuine 1920x1080 PNG capture.')
    name = 'capture-'+unique+'.png'
    package['ppt/media/'+name] = data
    element(rels, REL, 'Relationship', {'Id':rid, 'Type':R+'/image', 'Target':'../media/'+name})


def validate_package(package):
    for name, data in package.items():
        if name.endswith(('.xml','.rels')): ET.fromstring(data)
        if name.endswith('.rels'):
            source = '' if name == '_rels/.rels' else posixpath.dirname(posixpath.dirname(name))
            for relation in ET.fromstring(data):
                if relation.attrib.get('TargetMode') == 'External': continue
                target = relation.attrib['Target']
                resolved = target.lstrip('/') if target.startswith('/') else posixpath.normpath(posixpath.join(source,target))
                if resolved not in package: raise ValueError('Broken internal presentation relationship.')


def build(directory, receipt, language):
    wording = LANGUAGES[language]
    source = BASE/wording['source']
    with ZipFile(source) as archive: package = {name:archive.read(name) for name in archive.namelist()}
    presentation = ET.fromstring(package['ppt/presentation.xml'])
    if len(presentation.find('{'+P+'}sldIdLst'))!=26:
        raise ValueError('Expected the reviewed 26-slide compatible source deck.')
    size = presentation.find('{'+P+'}sldSz')
    width,height = int(size.attrib['cx']),int(size.attrib['cy'])
    layout = next(relation.attrib['Target'] for relation in ET.fromstring(package['ppt/slides/_rels/slide13.xml.rels'])
                  if relation.attrib['Type'] == R+'/slideLayout')
    chapters = {chapter['id']:chapter for chapter in receipt['chapters']}

    overview = Slide(width,height,language)
    overview.text(54,35,1150,32,wording['synthetic'],14)
    overview.text(54,82,1160,65,wording['title'],34)
    rels = relationships(layout)
    for index, identifier in enumerate(['UC-01','UC-02','UC-06']):
        chapter = chapters[identifier]; image = confined(directory,chapter['screenshot'])
        rid = 'rId'+str(index+2)
        add_image(package,rels,image,language+'-overview-'+identifier,rid)
        overview.picture(54+index*398,200,376,211.5,rid)
        title = FRENCH_TITLES[identifier] if language=='fr' else chapter['title']
        overview.text(54+index*398,435,376,100,identifier+'\n'+title,17)
    overview.text(54,620,1150,65,'Sahha · '+receipt['release_id']+'\n'+('All patients and staff in these captures are fictional.' if language=='en' else 'Tous les patients et professionnels présentés sont fictifs.'),14)
    package['ppt/slides/slide13.xml'] = xml(overview.root)
    package['ppt/slides/_rels/slide13.xml.rels'] = xml(rels)

    demo = Slide(width,height,language)
    demo.text(54,28,1160,28,wording['synthetic'],13)
    demo.text(54,67,1160,50,wording['video'],31)
    rels = relationships(layout)
    add_image(package,rels,confined(directory,chapters['UC-03']['screenshot']),language+'-video-poster','rId2')
    video = confined(directory,receipt['presentationVideos'][language]['file'])
    if sha256(video.read_bytes()).hexdigest() != receipt['presentationVideos'][language]['sha256']:
        raise ValueError('Video differs from the verified recording receipt.')
    relative = video.relative_to(BASE).as_posix()
    element(rels,REL,'Relationship',{'Id':'rId3','Type':R+'/hyperlink',
        'Target':urllib.parse.quote(relative,safe='/'),'TargetMode':'External'})
    demo.picture(170,132,940,528.75,'rId2','rId3')
    demo.text(54,674,1160,29,wording['click'],14)
    package['ppt/slides/slide14.xml'] = xml(demo.root)
    package['ppt/slides/_rels/slide14.xml.rels'] = xml(rels)

    ids = presentation.find('{'+P+'}sldIdLst')
    presentation_rels = ET.fromstring(package['ppt/_rels/presentation.xml.rels'])
    types = ET.fromstring(package['[Content_Types].xml'])
    next_id = max(int(item.attrib['id']) for item in ids)+1
    for number, chapter in enumerate(receipt['chapters'],27):
        slide = Slide(width,height,language,hidden=True)
        slide.text(54,25,1170,25,wording['evidence']+' · '+chapter['id'],13)
        slide.text(54,62,1170,60,FRENCH_TITLES[chapter['id']] if language=='fr' else chapter['title'],26)
        rels = relationships(layout)
        add_image(package,rels,confined(directory,chapter['screenshot']),language+'-'+chapter['id'],'rId2')
        slide.picture(165,128,950,534.375,'rId2')
        caption = wording['limit'] if chapter.get('limitation') else wording['synthetic']
        slide.text(54,677,1170,27,caption,12)
        name = 'ppt/slides/slide'+str(number)+'.xml'
        package[name] = xml(slide.root)
        package['ppt/slides/_rels/slide'+str(number)+'.xml.rels'] = xml(rels)
        rid = 'rIdCapture'+str(number)
        new_id = element(ids,P,'sldId',{'id':str(next_id),'{'+R+'}id':rid}); next_id+=1
        new_relation = element(presentation_rels,REL,'Relationship',{'Id':rid,'Type':R+'/slide','Target':'slides/slide'+str(number)+'.xml'})
        new_type = element(types,CT,'Override',{'PartName':'/'+name,'ContentType':'application/vnd.openxmlformats-officedocument.presentationml.slide+xml'})
        package['ppt/presentation.xml'] = append_xml(package['ppt/presentation.xml'],'sldIdLst',new_id)
        package['ppt/_rels/presentation.xml.rels'] = append_xml(package['ppt/_rels/presentation.xml.rels'],'Relationships',new_relation)
        package['[Content_Types].xml'] = append_xml(package['[Content_Types].xml'],'Types',new_type)
    validate_package(package)
    target = BASE/wording['target']
    if target.exists(): target = target.with_stem(target.stem+'-'+directory.name)
    with ZipFile(target,'x',ZIP_DEFLATED) as archive:
        for name,data in package.items(): archive.writestr(name,data)
    with ZipFile(target) as archive:
        if archive.testzip() is not None: raise ValueError('Presentation ZIP integrity failed.')
    return {'language':language,'file':str(target),'slides':len(ids),'hiddenEvidenceSlidesAdded':8,
            'zipXmlRelationships':'PASS','videoMode':'LINKED_BUNDLED_MP4',
            'nativePowerPointOpening':'NOT_YET_VERIFIED','sha256':sha256(target.read_bytes()).hexdigest()}


def main():
    bundle = len(sys.argv)==3 and sys.argv[1]=='bundle'
    if len(sys.argv)!=(3 if bundle else 2): raise ValueError('Pass the completed capture directory.')
    directory = Path(sys.argv[2] if bundle else sys.argv[1]).resolve(strict=True)
    if not directory.is_relative_to(MEDIA.resolve()): raise ValueError('Expected the cloud evidence directory.')
    receipt = json.loads((directory/'walkthrough.json').read_text(encoding='utf-8'))
    if (receipt.get('schema')!='sahha-cloud-walkthrough-v1' or not receipt.get('allUseCasesCaptured')
            or receipt.get('syntheticOnly') is not True or receipt.get('isApplicationEvidence') is False
            or receipt.get('origin')!='https://sahha-demo-fares.spaincentral.cloudapp.azure.com'
            or receipt.get('release_id')!='b2-2455b5189399'):
        raise ValueError('All eight genuine use-case captures are required before replacing presentation media.')
    if bundle:
        validation = json.loads((directory/'presentation-media-validation.json').read_text(encoding='utf-8'))
        files = [directory/'walkthrough.json',directory/'Capture-Results.md',directory/'presentation-media-validation.json']
        files += [confined(directory,chapter['screenshot']) for chapter in receipt['chapters']]
        files += [confined(directory,chapter['video']) for chapter in receipt['chapters']]
        files += [confined(directory,item['file']) for item in receipt['roleVideos']]
        files += [confined(directory,item['file']) for item in receipt['roleScreenshots']]
        files += [confined(directory,item['file']) for item in receipt['presentationVideos'].values()]
        files += [confined(directory,receipt['completeVideo']['file'])]
        for chapter in receipt['chapters']:
            for step in chapter['steps']:
                files += [confined(directory,step['video']),confined(directory,step['screenshot'])]
        for item in validation:
            file = Path(item['file']).resolve(strict=True)
            if file.parent!=BASE.resolve() or sha256(file.read_bytes()).hexdigest()!=item['sha256']:
                raise ValueError('Presentation copy differs from its media validation receipt.')
            files.append(file)
        target = BASE/('Sahha-Demo-Presentations-'+directory.name.removeprefix('FULL-WALKTHROUGH-')+'.zip')
        with ZipFile(target,'x',ZIP_DEFLATED) as archive:
            for file in dict.fromkeys(files):
                archive.write(file,file.relative_to(BASE).as_posix(),compress_type=0 if file.suffix=='.mp4' else ZIP_DEFLATED)
        (directory/'presentation-package.json').write_text(json.dumps({'file':str(target),'files':len(files),
            'sha256':sha256(target.read_bytes()).hexdigest(),'containsPasswords':False,'containsCookieStorage':False},indent=2)+'\n',encoding='utf-8')
        print('PASS: presentation/video ZIP created with relative video links intact.')
        return
    results = [build(directory,receipt,language) for language in LANGUAGES]
    (directory/'presentation-media-validation.json').write_text(json.dumps(results,indent=2)+'\n',encoding='utf-8')
    print('PASS: new English/French PowerPoint copies contain real screenshots and bundled video links; originals retained.')


if __name__=='__main__':
    try: main()
    except (ValueError,OSError,KeyError,ET.ParseError):
        print('STOP: presentation media export failed; inspect the completed capture and existing media copies.',file=sys.stderr)
        raise SystemExit(1)
