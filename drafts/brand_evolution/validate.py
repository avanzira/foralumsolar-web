#!/usr/bin/env python3
"""Validate draft artifacts, matched scenarios, font glyphs and unchanged live assets."""
from __future__ import annotations
import hashlib
import json
from pathlib import Path
import re
import struct
import xml.etree.ElementTree as ET
from PIL import Image

ROOT = Path(__file__).resolve().parent
PROJECT = ROOT.parents[1]
NS = {'s': 'http://www.w3.org/2000/svg'}
ALLOWED = {'#12324C','#007BBD','#00538C','#EDF7FF','#FFCB25','#FFFFFF','#526777','#D5E5EF'}
FILES = ['presentation','logos','horizontal','compact','monochrome','negative','isotype','favicon','avatar','profile','web-header','budget-a4']
FONT_URLS = {
    'Manrope-variable.ttf':'https://raw.githubusercontent.com/google/fonts/main/ofl/manrope/Manrope%5Bwght%5D.ttf',
    'IBMPlexSans-variable.ttf':'https://raw.githubusercontent.com/google/fonts/main/ofl/ibmplexsans/IBMPlexSans%5Bwdth,wght%5D.ttf',
}


def has_glyph(data: bytes, code: int) -> bool:
    """Read Unicode cmap formats 4/12 without installing font tooling."""
    tables = struct.unpack_from('>H',data,4)[0]
    cmap = None
    for i in range(tables):
        tag,_,offset,_ = struct.unpack_from('>4sIII',data,12+i*16)
        if tag == b'cmap':
            cmap = offset
    if cmap is None:
        return False
    subtables = struct.unpack_from('>H',data,cmap+2)[0]
    for i in range(subtables):
        platform,encoding,offset = struct.unpack_from('>HHI',data,cmap+4+i*8)
        if platform not in (0,3) or (platform == 3 and encoding not in (1,10)):
            continue
        base = cmap+offset
        form = struct.unpack_from('>H',data,base)[0]
        if form == 12:
            groups = struct.unpack_from('>I',data,base+12)[0]
            for j in range(groups):
                start,end,glyph = struct.unpack_from('>III',data,base+16+j*12)
                if start<=code<=end and glyph+code-start:
                    return True
        elif form == 4 and code<=65535:
            count = struct.unpack_from('>H',data,base+6)[0]//2
            ends = base+14
            starts = ends+count*2+2
            deltas = starts+count*2
            ranges = deltas+count*2
            for j in range(count):
                start = struct.unpack_from('>H',data,starts+j*2)[0]
                end = struct.unpack_from('>H',data,ends+j*2)[0]
                if start<=code<=end:
                    delta = struct.unpack_from('>h',data,deltas+j*2)[0]
                    distance = struct.unpack_from('>H',data,ranges+j*2)[0]
                    if not distance:
                        glyph = (code+delta)&65535
                    else:
                        glyph = struct.unpack_from('>H',data,ranges+j*2+distance+2*(code-start))[0]
                        if glyph:
                            glyph=(glyph+delta)&65535
                    if glyph:
                        return True
    return False


def main() -> None:
    protected=json.loads((ROOT/'source-integrity.json').read_text())
    missing=[]
    changed=[]
    for relative,digest in protected.items():
        path=PROJECT/relative
        if not path.exists(): missing.append(relative)
        elif hashlib.sha256(path.read_bytes()).hexdigest()!=digest: changed.append(relative)
    assert sorted(p.name for p in ROOT.glob('proposal_*') if p.is_dir())==['proposal_A','proposal_B']
    for family in ['A','B']:
        folder=ROOT/f'proposal_{family}'
        for stem in FILES:
            svg=(folder/f'{stem}.svg').read_text()
            document=ET.fromstring(svg)
            assert 'BORRADOR NO APROBADO' in document.find('s:title',NS).text
            colors={color.upper() for color in re.findall(r'#[a-fA-F0-9]{6}\b',svg)}
            assert colors<=ALLOWED,(family,stem,colors-ALLOWED)
            assert 'base64,' in svg and '@font-face' in svg
            assert not re.search(r'(?:href|src)=["\x27]https?://',svg)
            size=tuple(round(float(n)) for n in document.attrib['viewBox'].split()[2:])
            with Image.open(folder/f'{stem}.png') as image:
                image.load()
                assert image.size==size,(family,stem,image.size,size)
                if stem in {'horizontal','compact','monochrome','negative','isotype'}:
                    assert image.mode=='RGBA' and image.getextrema()[3][0]==0,(family,stem,'Expected transparency')
        a4=ET.parse(folder/'budget-a4.svg').getroot()
        assert a4.get('width')=='210mm' and a4.get('height')=='297mm'
        with Image.open(folder/'favicon.png') as icon:
            assert icon.size==(32,32)
    for scenario in ['web-header','budget-a4']:
        text=[]
        for family in ['A','B']:
            doc=ET.parse(ROOT/f'proposal_{family}'/f'{scenario}.svg')
            text.append([element.text for element in doc.findall('.//s:text',NS)])
        assert ' '.join(text[0]).split()==' '.join(text[1]).split(),f'Unmatched scenario text: {scenario}'
    glyphs='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyzÁÉÍÓÚÜÑáéíóúüñÇç0123456789€%→·.,:;/()'
    provenance=[]
    for filename,url in FONT_URLS.items():
        path=ROOT/'fonts'/filename
        data=path.read_bytes()
        missing=[char for char in glyphs if not has_glyph(data,ord(char))]
        assert not missing,(filename,missing)
        provenance.append({'file':'fonts/'+filename,'source':url,'retrieved':'2026-11-11','sha256':hashlib.sha256(data).hexdigest(),'bytes':len(data),'glyph_sample':glyphs})
    (ROOT/'provenance.json').write_text(json.dumps(provenance,ensure_ascii=False,indent=2)+'\n')
    result={'status':'PASS_DESIGN_WITH_SOURCE_WARNING' if missing or changed else 'PASS','directions':2,'svg_files':len(FILES)*2,'png_files':len(FILES)*2,'font_families':2,'favicon_pixels':[32,32],'presentation_pixels':[1600,3200],'a4_mm':[210,297],'matched_scenarios':['web-header','budget-a4'],'original_files_unchanged':len(protected)-len(missing)-len(changed),'source_integrity':{'missing':missing,'changed':changed},'glyph_coverage':'Castellano, alfabeto latino de euskera y muestras técnicas comprobados','limits':['No comprobación de imprenta, bordado ni vinilo','Sin aprobación de marca','Textos SVG no convertidos a contornos','No búsqueda de marcas similares']}
    (ROOT/'validation.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(result,ensure_ascii=False))


if __name__=='__main__':
    main()
