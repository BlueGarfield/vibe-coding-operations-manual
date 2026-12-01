#!/usr/bin/env python3
"""MIT: source/export checks and page proof generation; no approval or publication."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import subprocess
import unicodedata
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile
from xml.etree import ElementTree as ET

import fitz
from PIL import Image, ImageDraw

ROOT=Path(__file__).resolve().parents[2]
NS={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main','r':'http://schemas.openxmlformats.org/package/2006/relationships'}
STEM='The_Vibe_Coding_Operations_Manual_v1.0.0'

def compact(value):return ''.join(value.split())
def slug(text):return ''.join(c for c in text.lower() if c in ' -_' or unicodedata.category(c)[0] in 'LN').replace(' ','-')
def strip_fences(text):return re.sub(r'(?ms)^(`{3,}|~{3,}).*?^\1\s*$','',text)
def anchors(path):
    values=set();counts={}
    for label in re.findall(r'^#{1,6} (.+)',strip_fences(path.read_text()),re.M):
        base=slug(label);n=counts.get(base,0);counts[base]=n+1;values.add(base+(f'-{n}' if n else ''))
    return values

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',default='build/manual');parser.add_argument('--allow-dirty',action='store_true');args=parser.parse_args()
    import os
    os.chdir(ROOT);out=Path(args.output);results={}
    files=subprocess.check_output(['git','ls-files','--cached','--others','--exclude-standard'],text=True).splitlines()
    files=sorted(set(files));md=[Path(f) for f in files if f.endswith('.md')]
    links=0
    def check_link(path,target):
        nonlocal links
        parts=urlsplit(target)
        if parts.scheme or parts.netloc:return
        dest=path.parent/unquote(parts.path) if parts.path else path
        assert dest.exists(),f'{path}: missing {target}'
        if parts.fragment and dest.suffix=='.md':assert unquote(parts.fragment) in anchors(dest),f'{path}: missing anchor {target}'
        links+=1
    for path in md:
        text=path.read_text()
        assert re.search('^# .+',text,re.M),f'{path}: no title'
        assert text.endswith('\n') and not re.search('[ \t]+$',text,re.M),f'{path}: whitespace'
        for match in re.finditer(r'(?<!!)\[[^\]]+\]\(([^)\s]+)(?:\s+"[^"]*")?\)',strip_fences(text)):check_link(path,match[1].strip('<>'))
    chapter=Path('manual/16-production-saas-readiness.md').read_text()
    blocks=re.findall(r'^### (SAAS-\d{2}) — ([^\n]+)\n(.*?)(?=^### |^## |\Z)',chapter,re.M|re.S)
    expected=[f'SAAS-{n:02}' for n in range(1,39)]
    assert [b[0] for b in blocks]==expected
    labels={'Control objective':'objective','Implementation guidance':'implementation_guidance','Verification procedure':'verification_procedure','Required supporting evidence':'required_evidence','Recommended control owner':'recommended_owner','Risk classification':'risk_classification','Release-blocking conditions':'release_blocking_conditions','Applicability criteria':'applicability_criteria'}
    csvpath=Path('templates/saas-control-register.csv')
    with csvpath.open(newline='') as f:raw=list(csv.reader(f,strict=True))
    assert len(raw)==39 and len(set(raw[0]))==len(raw[0]) and all(len(r)==len(raw[0]) for r in raw)
    with csvpath.open(newline='') as f:rows=list(csv.DictReader(f))
    assert [r['control_id'] for r in rows]==expected
    for (ident,title,body),row in zip(blocks,rows):
        assert row['control_name']==title
        for label,key in labels.items():
            value=re.search(r'^- \*\*'+re.escape(label)+r':\*\* (.+)$',body,re.M)
            assert value and value[1]==row[key],(ident,label)
        assert row['status']=='UNKNOWN' and row['applicability']=='UNREVIEWED' and row['blocker_disposition']=='UNASSESSED'
        assert not any(row[k] for k in ['actual_result','evidence_reference','reviewer','review_date'])
        n=int(ident[-2:]);gate='4' if n==38 else '1' if n<=11 or n==23 else '2' if 12<=n<=16 or 24<=n<=26 else '3'
        assert row['gate']==gate
        check_link(csvpath,row['chapter_reference'])
    assert re.findall(r'^- \[ \] \[(SAAS-\d{2})',Path('templates/saas-readiness-checklist.md').read_text(),re.M)==expected
    results.update(markdown_files=len(md),local_links_and_anchors=links,controls=38,csv_columns=len(raw[0]))
    # Run exact existing check bodies rather than a reimplementation.
    for name in ['documentation-quality.yml','security-checks.yml']:
        source=(Path('.github/workflows')/name).read_text()
        block=source.split("          python3 - <<'PY'\n",1)[1].split('\n          PY',1)[0]
        code='\n'.join(line[10:] for line in block.splitlines())
        process=subprocess.run(['python3','-c',code],capture_output=True,text=True)
        assert process.returncode==0,process.stdout+process.stderr
        results[name]=process.stdout.strip()
    manifest=json.loads((out/'build-manifest.json').read_text())
    assert args.allow_dirty or not manifest['dirty_layout_preview'],'Dirty preview cannot be released'
    for name,value in manifest['inputs'].items():assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==value,f'Stale input: {name}'
    for name,value in manifest['assets'].items():assert hashlib.sha256((out/name).read_bytes()).hexdigest()==value,f'Asset hash mismatch: {name}'
    pdf=fitz.open(out/(STEM+'.pdf'));pdftext=compact(''.join(p.get_text() for p in pdf))
    with ZipFile(out/(STEM+'.docx')) as z:
        document=ET.fromstring(z.read('word/document.xml'))
        docxtext=compact(''.join(n.text or '' for n in document.findall('.//w:t',NS)))
        bookmarks={n.attrib['{'+NS['w']+'}name'] for n in document.findall('.//w:bookmarkStart',NS)}
        internal=[n.attrib.get('{'+NS['w']+'}anchor') for n in document.findall('.//w:hyperlink',NS)]
        internal=[v for v in internal if v]
        assert all(v in bookmarks for v in internal),set(internal)-bookmarks
        media=[n for n in z.namelist() if n.startswith('word/media/')]
        assert len(media)==7,len(media)
        rels=ET.fromstring(z.read('word/_rels/document.xml.rels'))
        external=[n.attrib['Target'] for n in rels if n.attrib.get('TargetMode')=='External']
        assert all(urlsplit(x).scheme in ('https','http','mailto') for x in external),external
    headings=[]
    for chapterpath in sorted(Path('manual').glob('*.md')):
        title=chapterpath.read_text().splitlines()[0][2:];headings.append(title)
        assert compact(title) in pdftext and compact(title) in docxtext,title
    for ident,title,body in blocks:
        assert compact(ident+' — '+title) in pdftext and compact(ident+' — '+title) in docxtext,ident
        for label in labels:
            value=re.search(r'^- \*\*'+re.escape(label)+r':\*\* (.+)$',body,re.M)[1]
            assert compact(label+': '+value) in pdftext,(ident,label,'PDF')
            assert compact(label+': '+value) in docxtext,(ident,label,'DOCX')
    for phrase in [manifest['source_revision'],'Creative Commons Attribution 4.0 International','Permission is hereby granted','Bitstream Vera','Gate 4: Human release authorization']:
        assert compact(phrase) in pdftext and compact(phrase) in docxtext,phrase
    image_boxes=[];pdf_links=0
    for index,page in enumerate(pdf):
        text=page.get_text()
        assert re.search(re.escape(manifest['source_revision'][:12])+r'\s+'+str(index+1)+r'\b',text),f'Page number {index+1}'
        for info in page.get_image_info():
            box=fitz.Rect(info['bbox']);assert box.x0>=45 and box.y0>=40 and box.x1<=page.rect.width-45 and box.y1<=page.rect.height-40,(index+1,box)
            image_boxes.append({'page':index+1,'bbox':list(box)})
        for link in page.get_links():
            if link['kind']==fitz.LINK_GOTO:assert 0<=link['page']<len(pdf),link
            if link['kind']==fitz.LINK_URI:assert urlsplit(link['uri']).scheme in ('http','https','mailto'),link
            pdf_links+=1
    assert len(image_boxes)==7,image_boxes
    proofs=out/'proofs';proofs.mkdir(exist_ok=True)
    for index,page in enumerate(pdf):page.get_pixmap(matrix=fitz.Matrix(1.25,1.25),alpha=False).save(proofs/f'page-{index+1:03}.png')
    for start in range(0,len(pdf),6):
        sheet=Image.new('RGB',(1800,1770),'#d8e1e9');draw=ImageDraw.Draw(sheet)
        for offset in range(min(6,len(pdf)-start)):
            image=Image.open(proofs/f'page-{start+offset+1:03}.png');image.thumbnail((580,825))
            x=offset%3*600+(600-image.width)//2;y=offset//3*885+28
            sheet.paste(image,(x,y));draw.text((x,y-20),f'PAGE {start+offset+1}',fill='black')
        sheet.save(proofs/f'sheet-{start//6+1:02}.jpg',quality=90)
    results.update(pdf_pages=len(pdf),docx_internal_links=len(internal),docx_external_links=len(external),pdf_links=pdf_links,diagrams=image_boxes,chapters=len(headings),source_revision=manifest['source_revision'],source_manifest_sha256=manifest['source_manifest_sha256'],assets=manifest['assets'])
    (out/'validation-results.json').write_text(json.dumps(results,indent=2,sort_keys=True)+'\n')
    print(json.dumps(results,indent=2))

if __name__=='__main__':main()
