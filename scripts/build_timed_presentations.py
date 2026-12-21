#!/usr/bin/env python3
"""Build matching EN/FR drafts from the approved local Sahha visual system.

Both school brief screenshots and the user-provided startup profile are mapped
to the content. Genuine media and final Azure acceptance remain pending.
"""
from datetime import datetime, timezone
from html import escape
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from zipfile import ZipFile

import build_presentation_theme as theme
from presentation_content import build, TIMES, REQUIREMENTS, MAIN

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT/'docs/internship/presentation'
C = theme.C


def clock(seconds):
    return f'{seconds//60:02d}:{seconds%60:02d}'


def export(language, slides):
    out = BASE/language
    (out/'slides').mkdir(parents=True, exist_ok=True)
    basename = f'Sahha_Presentation_{language.upper()}_Requirements'
    for index, slide in enumerate(slides, 1):
        for n in slide.nodes:
            if n['kind'] == 'line':
                assert min(n['x'], n['x2']) >= 0 and max(n['x'], n['x2']) <= theme.W
                assert min(n['y'], n['y2']) >= 0 and max(n['y'], n['y2']) <= theme.H
            else:
                assert n['x'] >= 0 and n['y'] >= 0 and n['x']+n['w'] <= theme.W and n['y']+n['h'] <= theme.H, (language, slide.key, n)
        (out/'slides'/f'{index:02d}.svg').write_text(theme.svg(slide), encoding='utf-8')
    parts = theme.write_pptx(slides, out/f'{basename}.pptx')
    runs = 0
    with ZipFile(out/f'{basename}.pptx') as package:
        assert package.testzip() is None
        assert len(ET.fromstring(package.read('ppt/presentation.xml')).findall(f'.//{{{theme.P}}}sldId')) == len(slides)
        for index, slide in enumerate(slides, 1):
            native = ET.fromstring(package.read(f'ppt/slides/slide{index}.xml'))
            text = [node.text or '' for node in native.iter(f'{{{theme.A}}}t')]
            preview = ET.fromstring((out/'slides'/f'{index:02d}.svg').read_text(encoding='utf-8'))
            assert text == [node.text or '' for node in preview.iter('{http://www.w3.org/2000/svg}text')]
            assert (native.attrib.get('show') == '0') == slide.appendix
            note = ET.fromstring(package.read(f'ppt/notesSlides/notesSlide{index}.xml'))
            body = [shape for shape in note.findall(f'{{{theme.P}}}cSld/{{{theme.P}}}spTree/{{{theme.P}}}sp')
                    if (ph := shape.find(f'{{{theme.P}}}nvSpPr/{{{theme.P}}}nvPr/{{{theme.P}}}ph')) is not None and ph.attrib.get('type') == 'body']
            assert len(body) == 1
            assert '\n'.join(node.text or '' for node in body[0].iter(f'{{{theme.A}}}t')) == slide.notes
            assert all(node.attrib.get('lang') == slide.language for node in native.iter(f'{{{theme.A}}}rPr'))
            runs += len(text)
    package_qa = {'pptxPackage':'PASS — ZIP, XML and relationships', 'pptxPreviewTextMatch':'PASS',
                  'editableTextRuns':runs, 'speakerNotes':len(slides), 'hiddenAppendices':len(slides)-MAIN, 'language':language,
                  'package_template':'python-pptx standard default package and full notes master',
                  'nativePowerPointRendering':'NOT VERIFIED — COM unavailable'}
    (out/'package_validation.json').write_text(json.dumps(package_qa, indent=2)+'\n', encoding='utf-8')
    manifest = {'title':f'Sahha {language.upper()} — 10-minute draft', 'language':language,
                'status':'CONTENT REWRITTEN AGAINST BOTH BRIEF IMAGES — genuine media and final release evidence pending',
                'palette':C, 'slides':[s.name for s in slides], 'mainSlides':MAIN, 'appendixSlides':len(slides)-MAIN,
                'pptx':{'file':f'{basename}.pptx','slides':len(slides),'xml_parts':parts},
                'timing':{'hardLimitSeconds':600,'plannedSeconds':540,'bufferSeconds':60,'demoSeconds':120},
                'slidePlan':[{'id':s.key,'title':s.name,'appendix':s.appendix,'seconds':s.seconds,'start':clock(s.start),'end':clock(s.end),'requirements':s.requirements} for s in slides],
                'sources':['docs/PROJECT_CONTEXT.md','docs/INTERNSHIP_PLAN.md','docs/internship/internship_details.json',
                           'User screenshot 6f5e9079-17e5-4433-997c-146124d3d572.jpeg',
                           'User screenshot a7d644a1-e69e-4f40-8959-8415d6d8f0a5.jpeg',
                           'User: small startup specialising in custom web applications'],
                'generated_at':datetime.now(timezone.utc).isoformat()}
    (out/'design_manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    export_html(out, basename, language, slides)
    summary = ('WORKING DRAFT · 18 main slides + 8 appendices · 09:00 planned + 01:00 buffer · video 02:00' if language == 'en'
               else 'VERSION PROVISOIRE · 18 diapositives principales + 8 annexes · objectif 09:00 + marge 01:00 · vidéo 02:00')
    lines = ['# '+('Sahha — speaking notes' if language == 'en' else 'Sahha — notes de présentation'), '', summary, '']
    for index, slide in enumerate(slides, 1):
        lines += [f'## {index:02d}. {slide.name}', '', slide.notes, '']
    (out/'SPEAKER_NOTES.md').write_text('\n'.join(lines), encoding='utf-8')
    return manifest


def export_html(out, basename, language, slides):
    reference = (BASE/'design/Sahha_Visual_Theme_v2.html').read_text(encoding='utf-8')
    css = re.search(r'<style>(.*?)</style>', reference, re.S).group(1)
    pages = ''.join(f'<section class="slide" data-appendix="{str(s.appendix).lower()}" aria-label="{escape(s.name, quote=True)}">{theme.svg(s)}</section>' for s in slides)
    labels = ('Previous', 'Present / overview', 'Next', 'Main deck', 'Appendices') if language == 'en' else ('Précédente', 'Présenter / vue globale', 'Suivante', 'Présentation', 'Annexes')
    script = '''const allPages=[...document.querySelectorAll('.slide')];
const mainPages=allPages.filter(p=>p.dataset.appendix==='false');
const appendixPages=allPages.filter(p=>p.dataset.appendix==='true');let pages=mainPages,index=0;
function fit(){document.body.style.setProperty('--scale',Math.min(innerWidth/1280,innerHeight/720)*.96)}
function show(){const presenting=document.body.classList.contains('presenting');allPages.forEach(p=>{const active=p===pages[index];p.classList.toggle('active',active);p.setAttribute('aria-hidden',String(presenting&&!active))});fit()}
function move(step){index=Math.max(0,Math.min(pages.length-1,index+step));document.body.classList.add('presenting');show()}
function toggle(){document.body.classList.toggle('presenting');show()}
function showAppendix(){pages=appendixPages;index=0;document.body.classList.add('presenting');show()}
function showMain(){pages=mainPages;index=0;document.body.classList.add('presenting');show()}
addEventListener('resize',fit);addEventListener('keydown',e=>{if(['ArrowRight','PageDown',' '].includes(e.key)){e.preventDefault();move(1)}if(['ArrowLeft','PageUp'].includes(e.key)){e.preventDefault();move(-1)}if(e.key==='Escape'){document.body.classList.remove('presenting');show()}});show();'''
    controls = f'<nav class="controls"><button onclick="move(-1)" aria-label="{labels[0]}">←</button><button onclick="toggle()">{labels[1]}</button><button onclick="move(1)" aria-label="{labels[2]}">→</button><button onclick="showMain()">{labels[3]}</button><button onclick="showAppendix()">{labels[4]}</button></nav>'
    status = 'Working draft' if language == 'en' else 'Version provisoire'
    html = f'<!doctype html><html lang="{language}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Sahha {language.upper()} — {status}</title><style>{css}</style></head><body>{pages}{controls}<script>{script}</script></body></html>'
    (out/f'{basename}.html').write_text(html, encoding='utf-8')


def main():
    assert sum(TIMES)==540 and MAIN==18
    decks={language:build(language) for language in ('en','fr')}
    manifests={language:export(language,slides) for language,slides in decks.items()}
    assert [s.key for s in decks['en']]==[s.key for s in decks['fr']]
    assert manifests['en']['timing']==manifests['fr']['timing']
    plan={'status':'CONTENT MAPPED TO BOTH SCHOOL BRIEF IMAGES; genuine media and final release evidence pending',
          'brief':{'hard_limit_seconds':600,'received_sections':['Introduction','1. Cadre du projet','2. Analyse des besoins','3. Choix technologiques','4. Architecture et conception de la solution','5. Réalisation et démonstration','Conclusion et perspectives'],
                   'missing_sections':[],'additional_instructions':'10-minute duration is visible; final lines below the mail controls are partially obscured.'},
          'languages':['en','fr'],'main_slides':MAIN,'appendix_slides':len(decks['en'])-MAIN,
          'planned_seconds':540,'buffer_seconds':60,'demo_seconds':120,
          'rehearsal_status':'PENDING — allocated timing, not measured rehearsal',
          'company_profile_source':'User: small startup working on custom web applications on demand.',
          'slide_plan':manifests['en']['slidePlan']}
    (BASE/'presentation_plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    coverage=[]
    for code,requirement,keys in REQUIREMENTS:
        pages={language:[i+1 for i,s in enumerate(slides) if s.key in keys] for language,slides in decks.items()}
        assert pages['en']==pages['fr'] and any(page<=MAIN for page in pages['en'])
        coverage.append({'id':code,'requirement_fr':requirement,'slide_keys':keys,'pages':pages,
                         'status':'CONTENT_MAPPED_MEDIA_PENDING' if code in ('5A','5B') else 'CONTENT_MAPPED'})
    report={'status':'ALL 18 VISIBLE CONTENT BULLETS MAPPED; MEDIA/REHEARSAL/FINAL RELEASE STILL PENDING',
            'source_images':['6f5e9079-17e5-4433-997c-146124d3d572.jpeg','a7d644a1-e69e-4f40-8959-8415d6d8f0a5.jpeg'],
            'requirements':coverage,'duration':{'limit':600,'content_including_video':540,'buffer':60,'video':120},
            'company_profile':'User-provided small startup, custom web applications; no client/team/achievement claims added.'}
    (BASE/'requirements_coverage.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    review=BASE/'content-review'
    review.mkdir(exist_ok=True)
    matrix=['# Correspondance avec les consignes / Requirements coverage','',
            'Both user-supplied screenshots have been read. All visible content bullets are mapped below.',
            'This records content coverage; genuine screenshots/video, final release evidence and rehearsal remain pending.','',
            '| ID | Exigence de la consigne | Diapositives EN / FR |','|---|---|---|']
    for entry in coverage:
        matrix.append('| '+entry['id']+' | '+entry['requirement_fr']+' | '+', '.join(str(n) for n in entry['pages']['en'])+' |')
    matrix+=['','Timing: 09:00 content including 02:00 video, with 01:00 buffer inside the 10-minute limit.','',
             'Company presentation uses the user-confirmed startup description. The existing-baseline critique concerns the documented starting React prototype, not an invented market study.']
    (review/'REQUIREMENTS_MATRIX.md').write_text('\n'.join(matrix)+'\n',encoding='utf-8')
    for language,slides in decks.items():
        title='Sahha — complete rewritten content' if language=='en' else 'Sahha — contenu intégral réécrit'
        lines=['# '+title,'', '18 main slides / diapositives principales · 8 appendices / annexes · 09:00 + 01:00 buffer / marge','']
        for i,slide in enumerate(slides[:MAIN],1):
            lines += [f'## {i:02d}. {slide.name}','',f'{clock(slide.start)}–{clock(slide.end)} · '+', '.join(slide.requirements),'']
            for node in slide.nodes[:-2]:
                if node['kind']=='text':
                    value=' '.join(node['lines'])
                    if value and value!=slide.name:lines.append('- '+value)
            lines += ['',('Speaking notes' if language=='en' else 'Notes orales')+':',slide.notes.split('\n',1)[1],'']
        (review/f'REWRITE_{language.upper()}.md').write_text('\n'.join(lines),encoding='utf-8')
    print(json.dumps({'status':'BUILT','languages':['en','fr'],'slides_each':26,'main_each':18,'appendix_each':8,
                      'mapped_content_requirements':len(coverage),'planned_seconds':540,'buffer_seconds':60,'demo_seconds':120}))


if __name__ == '__main__':
    main()
