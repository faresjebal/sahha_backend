#!/usr/bin/env python3
"""Build image-slide PowerPoint copies from the checked preview PNGs.

This copy avoids editable shape and embedded note structures. The editable deck
and standalone speaker notes remain separate deliverables.
"""
from pathlib import Path
from types import SimpleNamespace
from zipfile import ZipFile
from hashlib import sha256
import json
import xml.etree.ElementTree as ET

from PIL import Image
import build_presentation_theme as theme
from build_timed_presentations import BASE, build, MAIN


def main():
    results = []
    for language in ('en','fr'):
        out = BASE/language
        originals = build(language)
        slides = [SimpleNamespace(name=s.name,bg=s.bg,nodes=[],appendix=s.appendix,
                                  language=s.language,notes='') for s in originals]
        images = [out/'slides'/f'{index:02d}.png' for index in range(1,len(slides)+1)]
        for image in images:
            with Image.open(image) as source:
                assert source.size == (1280,720)
        target = out/f'Sahha_{language.upper()}_Requirements_Compatible.pptx'
        parts = theme.write_pptx(slides,target,image_paths=images)
        with ZipFile(target) as package:
            assert package.testzip() is None
            assert not any('notesSlide' in name for name in package.namelist())
            for index,image in enumerate(images,1):
                assert sha256(package.read(f'ppt/media/slide{index}.png')).digest()==sha256(image.read_bytes()).digest()
                slide = ET.fromstring(package.read(f'ppt/slides/slide{index}.xml'))
                assert len(slide.findall(f'.//{{{theme.P}}}pic')) == 1
                assert (slide.attrib.get('show')=='0') == originals[index-1].appendix
        results.append({'language':language,'file':str(target),'slides':len(slides),'main_slides':MAIN,
                        'image_hashes_match':True,'editable_slide_text':False,'embedded_speaker_notes':False,
                        'notes':'Use the separate SPEAKER_NOTES.md. Visual appearance matches checked PNGs.',
                        'package_parts':parts,'native_powerpoint_open':'AWAITING USER CHECK'})
    (BASE/'compatibility_validation.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({'status':'BUILT','languages':['en','fr'],'slides_each':len(slides),'pixel_source_hashes':'PASS'}))


if __name__ == '__main__':
    main()
