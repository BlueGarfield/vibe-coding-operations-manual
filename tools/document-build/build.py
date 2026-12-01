#!/usr/bin/env python3
"""MIT-licensed original build code; see LICENSES/MIT.txt.
Build both editions from the same Pandoc AST, then render DOCX through LibreOffice.
"""
import argparse
import asyncio
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import zipfile
from datetime import datetime, timezone
from urllib.parse import unquote, urlsplit, quote

import fitz
from docx import Document
from docx.oxml import OxmlElement
from docx.shared import Inches, Pt, RGBColor
from docx.oxml.ns import qn
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parents[2]
STEM = 'The_Vibe_Coding_Operations_Manual_v1.0.0'
REPO = 'https://github.com/BlueGarfield/vibe-coding-operations-manual'

def run(*args, **kwargs):
    return subprocess.check_output(list(map(str, args)), text=True, **kwargs)

def walk(value, transform):
    if isinstance(value, dict):
        value = transform(value)
        return {key: walk(item, transform) for key, item in value.items()}
    if isinstance(value, list):
        return [walk(item, transform) for item in value]
    return value

def slug(text):
    import unicodedata
    return ''.join(c for c in text.lower() if c in ' -_' or unicodedata.category(c)[0] in 'LN').replace(' ', '-')

async def diagrams(items, out):
    async with async_playwright() as api:
        browser = await api.chromium.launch(executable_path=os.environ.get('CHROMIUM', shutil.which('chromium')), args=['--no-sandbox'])
        page = await browser.new_page(viewport={'width': 1600, 'height': 1200}, device_scale_factor=2)
        await page.set_content('<html><body style="margin:0;background:white"><div id="diagram"></div></body></html>')
        await page.add_script_tag(path=str(ROOT / 'tools/document-build/node_modules/mermaid/dist/mermaid.min.js'))
        await page.evaluate("mermaid.initialize({startOnLoad:false,theme:'base',securityLevel:'strict',themeVariables:{fontFamily:'DejaVu Sans',fontSize:'18px',primaryColor:'#e7f1f6',primaryTextColor:'#142b43',primaryBorderColor:'#3d687d',lineColor:'#3d687d'},flowchart:{curve:'linear',htmlLabels:false}})")
        for index, code in enumerate(items):
            # Reorient layout for portrait pages; preserve every node and edge.
            code=re.sub(r'flowchart LR', 'flowchart TD', code)
            await page.evaluate('''async ([code,id]) => {
                const result=await mermaid.render(id,code);
                document.getElementById('diagram').innerHTML=result.svg;
                const svg=document.querySelector('svg');
                const box=svg.viewBox.baseVal;
                svg.style.maxWidth='none';
                svg.style.width=Math.min(1250,box.width)+'px';
                svg.style.height=(Math.min(1250,box.width)*box.height/box.width)+'px';
            }''', [code, f'diagram{index}'])
            element = page.locator('svg')
            await element.screenshot(path=str(out / f'diagram-{index+1:02}.png'))
            (out / f'diagram-{index+1:02}.svg').write_text(await element.evaluate('(el)=>el.outerHTML'))
        await browser.close()

def field(paragraph, instruction):
    value = OxmlElement('w:fldSimple')
    value.set(qn('w:instr'), instruction)
    paragraph._p.append(value)

def style_docx(path, revision, manifest_hash, timestamp):
    doc = Document(path)
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Inches(8.27), Inches(11.69)
    sec.top_margin, sec.bottom_margin = Inches(.72), Inches(.72)
    sec.left_margin, sec.right_margin = Inches(.75), Inches(.75)
    sec.header_distance = sec.footer_distance = Inches(.3)
    for s in doc.styles:
        if s.name.startswith('Heading '): s.name=s.name.lower()
    normal = doc.styles['Normal']
    normal.font.name = 'DejaVu Sans'; normal.font.size = Pt(9.5)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.08
    for name, size in [('Heading 1',23),('Heading 2',15),('Heading 3',11.5)]:
        s=doc.styles[name];s.font.name='DejaVu Sans';s.font.size=Pt(size);s.font.color.rgb=RGBColor.from_string('183D55')
        s.paragraph_format.keep_with_next=True
        s.paragraph_format.space_before=Pt(13);s.paragraph_format.space_after=Pt(7)
    doc.styles['Heading 1'].paragraph_format.page_break_before=True
    if 'Source Code' in doc.styles:
        doc.styles['Source Code'].font.name='DejaVu Sans Mono';doc.styles['Source Code'].font.size=Pt(7.5)
    if 'Verbatim Char' in doc.styles:
        doc.styles['Verbatim Char'].font.name='DejaVu Sans Mono';doc.styles['Verbatim Char'].font.size=Pt(8.1)
    for table in doc.tables:
        table.autofit=False
        # Proportional widths based on longest content, bounded to avoid extreme columns.
        weights=[]
        for i in range(len(table.columns)):
            weights.append(min(50,max(15,max(len(row.cells[i].text) for row in table.rows)**.5*6)))
        total=sum(weights)
        for rownum,row in enumerate(table.rows):
            split=OxmlElement('w:cantSplit');row._tr.get_or_add_trPr().append(split)
            for i,cell in enumerate(row.cells):
                cell.width=Inches(6.77*weights[i]/total)
                for p in cell.paragraphs:
                    p.paragraph_format.space_after=Pt(4)
                    for r in p.runs:r.font.size=Pt(8)
                if len(table.rows)<=6 and sum(len(c.text) for row in table.rows for c in row.cells)<900 and rownum<len(table.rows)-1:
                    for p in cell.paragraphs:p.paragraph_format.keep_with_next=True
                if rownum==0:
                    shade=OxmlElement('w:shd');shade.set(qn('w:fill'),'E7F1F6');cell._tc.get_or_add_tcPr().append(shade)
            if rownum==0:
                repeat=OxmlElement('w:tblHeader');row._tr.get_or_add_trPr().append(repeat)
    # Fit every rendered diagram inside printable width AND height.
    for figure_index,shape in enumerate(doc.inline_shapes):
        description=shape._inline.docPr.get("descr", "Workflow diagram")
        for element in shape._inline.iter():
            if "descr" in element.attrib:element.set("descr",description)
        width,height=shape.width/914400,shape.height/914400
        height_limit=7.7 if figure_index==6 else 6.9
        scale=min(6.5/width,height_limit/height)
        shape.width=int(shape.width*scale);shape.height=int(shape.height*scale)
        paragraph=shape._inline.getparent().getparent().getparent()
        prop=paragraph.find(qn('w:pPr'))
        if prop is None:prop=OxmlElement('w:pPr');paragraph.insert(0,prop)
        justify=OxmlElement('w:jc');justify.set(qn('w:val'),'center');prop.append(justify)
    # Keep reference bullets compact to avoid a mostly-empty references page.
    in_references=False
    for p in doc.paragraphs:
        if p.style.name.startswith('Heading'):
            in_references=p.text in ('Further reading','Primary references and current requirements')
        if in_references and not p.style.name.startswith('Heading'):
            p.paragraph_format.space_after=Pt(3)
            p.paragraph_format.keep_with_next=False
    # Keep each assessment block's short list together where possible.
    paragraphs=doc.paragraphs
    for i,p in enumerate(paragraphs):
        if p.style.name=='Heading 3' and re.match(r'SAAS-\d\d',p.text):
            for nxt in paragraphs[i+1:i+8]:nxt.paragraph_format.keep_with_next=True
            if i+8<len(paragraphs):paragraphs[i+8].paragraph_format.keep_with_next=False
    # Avoid a one-line chapter ending by keeping the last few paragraphs together.
    starts=[i for i,p in enumerate(paragraphs) if p.style.name=='Heading 1']+[len(paragraphs)]
    for left,right in zip(starts,starts[1:]):
        tail=[p for p in paragraphs[left+1:right] if p.text.strip()][-3:]
        for p in tail[:-1]:p.paragraph_format.keep_with_next=True
        if tail:tail[-1].paragraph_format.keep_with_next=False
    header=sec.header.paragraphs[0]
    header.text='CLICKLESS LAB  /  VIBE CODING OPERATIONS MANUAL'
    header.runs[0].font.size=Pt(7);header.runs[0].font.color.rgb=RGBColor.from_string('527286')
    footer=sec.footer.paragraphs[0]
    footer.text=f'COMMUNITY EDITION v1.0.0   •   {revision[:12]}                                  '
    field(footer,'PAGE')
    for r in footer.runs:r.font.size=Pt(7)
    # Insert a typographic cover before Pandoc's table of contents.
    cover_anchor=doc.element.body[0]
    first=doc.paragraphs[0]
    specs=[('CLICKLESS LAB',14,'167D91'),('BLUEGARFIELD VENTURE STUDIOS',9,'527286'),('',12,'183D55'),('THE VIBE CODING\nOPERATIONS MANUAL',32,'183D55'),('Community Edition v1.0.0',16,'167D91'),('Adam Berba',15,'183D55'),("Don't just vibe code. Vibe engineer.",12,'527286'),('',12,'183D55'),('A practical framework for AI-assisted engineering,\nSaaS readiness, and accountable human decisions.',11,'183D55'),('',12,'183D55'),('COMMUNITY EDITION • 1 DECEMBER 2026',9,'527286'),(f'Source revision: {revision}',7,'527286'),(f'Source manifest SHA-256: {manifest_hash}',6.5,'527286'),('CC BY 4.0 educational material • MIT original software\nThird-party rights reserved. See licensing and notices.',8,'527286')]
    for text,size,color in specs:
        p=doc.add_paragraph(text)
        cover_anchor.addprevious(p._p)
        p.paragraph_format.space_after=Pt(15 if size>12 else 9)
        for r in p.runs:r.font.name='DejaVu Sans';r.font.size=Pt(size);r.font.color.rgb=RGBColor.from_string(color)
    cover_break=doc.add_paragraph()
    cover_break.add_run().add_break(__import__('docx').enum.text.WD_BREAK.PAGE)
    cover_anchor.addprevious(cover_break._p)
    from docx.enum.style import WD_STYLE_TYPE
    toc_style=doc.styles.add_style('Manual TOC Entry',WD_STYLE_TYPE.PARAGRAPH)
    toc_style.base_style=normal
    toc_style.paragraph_format.space_after=Pt(7)
    p=doc.add_paragraph('Contents',style='Title');cover_anchor.addprevious(p._p)
    headings=[p for p in doc.paragraphs if p.style.name=='Heading 1']
    for index,heading in enumerate(headings):
        start=OxmlElement('w:bookmarkStart');start.set(qn('w:id'),str(5000+index));start.set(qn('w:name'),f'manual_toc_{index}')
        end=OxmlElement('w:bookmarkEnd');end.set(qn('w:id'),str(5000+index))
        heading._p.insert(1 if len(heading._p) and heading._p[0].tag==qn('w:pPr') else 0,start);heading._p.append(end)
        p=doc.add_paragraph(style='Manual TOC Entry')
        cover_anchor.addprevious(p._p)
        link=OxmlElement('w:hyperlink');link.set(qn('w:anchor'),f'manual_toc_{index}')
        r=OxmlElement('w:r');text=OxmlElement('w:t');text.text=heading.text+'  ...  [page]';r.append(text);link.append(r);p._p.append(link)
    # Freeze metadata to the source commit date. Word/LO may update display fields.
    doc.core_properties.author='Adam Berba'
    doc.core_properties.title='The Vibe Coding Operations Manual — Community Edition v1.0.0'
    doc.core_properties.subject='AI-assisted engineering and production SaaS readiness'
    doc.core_properties.created=doc.core_properties.modified=datetime.fromtimestamp(timestamp,timezone.utc)
    settings=doc.settings.element
    update=OxmlElement('w:updateFields');update.set(qn('w:val'),'true');settings.append(update)
    doc.save(path)

def normalize_docx(path, timestamp):
    # Canonical ZIP metadata removes archive timestamps, retaining document contents.
    stamp=datetime.fromtimestamp(timestamp,timezone.utc)
    date=(max(1980,stamp.year),stamp.month,stamp.day,stamp.hour,stamp.minute,stamp.second//2*2)
    with zipfile.ZipFile(path) as f: entries={n:f.read(n) for n in f.namelist()}
    temporary=path.with_suffix('.tmp')
    with zipfile.ZipFile(temporary,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as f:
        for name in sorted(entries):
            info=zipfile.ZipInfo(name,date);info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16
            f.writestr(info,entries[name])
    temporary.replace(path)

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',default='build/manual');parser.add_argument('--allow-dirty',action='store_true');args=parser.parse_args()
    os.chdir(ROOT);out=Path(args.output).resolve();out.mkdir(parents=True,exist_ok=True)
    source_paths=sorted(list(Path('manual').glob('*.md'))+[Path('LICENSE.md'),Path('LICENSES/MIT.txt'),Path('release/THIRD_PARTY_NOTICES.md'),Path('release/notices/DejaVu-font-license.txt')]+list(Path('tools/document-build').glob('*.py'))+[Path('tools/document-build/package.json'),Path('tools/document-build/package-lock.json'),Path('tools/document-build/requirements.txt')])
    dirty=run('git','status','--porcelain','--',*source_paths).strip()
    if dirty and not args.allow_dirty:raise SystemExit('Commit document inputs before final build; use --allow-dirty only for layout development.')
    revision=run('git','rev-parse','HEAD').strip()
    timestamp=int(run('git','show','-s','--format=%ct','HEAD').strip())
    files={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in source_paths}
    manifest_hash=hashlib.sha256(json.dumps(files,sort_keys=True).encode()).hexdigest()
    manifest={'source_revision':revision,'source_date_epoch':timestamp,'source_manifest_sha256':manifest_hash,'inputs':files,'dirty_layout_preview':bool(dirty)}
    chapters=sorted(Path('manual').glob('*.md'));assert len(chapters)==16
    sources=chapters+[Path('LICENSE.md'),Path('release/THIRD_PARTY_NOTICES.md')]
    asts={};targets={};all_diagrams=[]
    for index,path in enumerate(sources):
        ast=json.loads(run('pandoc','--from=gfm','--to=json',path));prefix=f'ch{index+1:02}' if index<16 else f'appendix{index-15}'
        headers=[]
        def collect(node):
            if node.get('t')=='Header':headers.append(node['c'])
            return node
        walk(ast,collect)
        # Map both Pandoc IDs and GitHub heading slugs to prefixed internal anchors.
        for level,attrs,inlines in headers:
            label=''.join(n['c'] if n['t']=='Str' else ' ' if n['t']=='Space' else '' for n in inlines)
            new=f'{prefix}-{attrs[0]}'
            targets[(str(path),attrs[0])]=new;targets[(str(path),slug(label))]=new
        targets[(str(path),'')]=f'{prefix}-{headers[0][1][0]}'
        asts[path]=(ast,prefix)
    merged=[]
    for path,(ast,prefix) in asts.items():
        context={'heading':path.stem}
        def convert(node):
            if node.get('t')=='Header':
                context['heading']=' '.join(n['c'] for n in node['c'][2] if n['t']=='Str')
                node['c'][1][0]=f"{prefix}-{node['c'][1][0]}"
            if node.get('t')=='Link':
                url,title=node['c'][2];parts=urlsplit(url)
                if not parts.scheme and not parts.netloc:
                    dest=(path.parent/unquote(parts.path)).resolve().relative_to(ROOT).as_posix() if parts.path else str(path)
                    key=(dest,unquote(parts.fragment))
                    if key in targets:node['c'][2][0]='#'+targets[key]
                    else:
                        kind='tree' if (ROOT/dest).is_dir() else 'blob'
                        node['c'][2][0]=f'{REPO}/{kind}/{revision}/{quote(dest)}'+('#'+parts.fragment if parts.fragment else '')
            if node.get('t')=='CodeBlock' and 'mermaid' in node['c'][0][1]:
                all_diagrams.append(node['c'][1]);num=len(all_diagrams)
                image = {'t': 'Image', 'c': [
                    ['', [], [['width', '6.5in']]],
                    [{'t': 'Str', 'c': f'Diagram {num}: '+context['heading']}],
                    [str(out / f'diagram-{num:02}.png'), '']]}
                return {'t': 'Para', 'c': [image]}
            return node
        merged.extend(walk(ast['blocks'],convert))
    # Append font permission and MIT notice in full, without granting external rights.
    notice='\n# License texts and font permission\n\n## MIT License — original software\n\n'+Path('LICENSES/MIT.txt').read_text()+'\n## DejaVu font permission\n\n'+Path('release/notices/DejaVu-font-license.txt').read_text()
    merged.extend(json.loads(run('pandoc','--from=gfm','--to=json',input=notice))['blocks'])
    combined={'pandoc-api-version':next(iter(asts.values()))[0]['pandoc-api-version'],'meta':{},'blocks':merged}
    asyncio.run(diagrams(all_diagrams,out))
    astfile=out/'manual.json';astfile.write_text(json.dumps(combined))
    docx=out/(STEM+'.docx')
    subprocess.run(['pandoc',str(astfile),'--from=json','--to=docx','--standalone','--output',str(docx)],check=True)
    style_docx(docx,revision,manifest_hash,timestamp);normalize_docx(docx,timestamp)
    office=os.environ.get('LIBREOFFICE') or shutil.which('libreoffice') or shutil.which('soffice')
    if not office:raise SystemExit('Set LIBREOFFICE to a headless soffice executable for actual DOCX rendering.')
    with tempfile.TemporaryDirectory(prefix='manual-office-') as temp:
        subprocess.run([office,f'-env:UserInstallation={Path(temp).as_uri()}','--headless','--convert-to','pdf:writer_pdf_Export','--outdir',str(out),str(docx)],check=True,timeout=180)
    pdf=out/(STEM+'.pdf')
    # Fill an ordinary, linked TOC from actual DOCX pagination, then render again.
    # This avoids reliance on Word/LibreOffice auto-updating TOC fields on open.
    document=fitz.open(pdf)
    texts=[' '.join(page.get_text().split()) for page in document]
    document.close()
    doc=Document(docx)
    headings=[p.text for p in doc.paragraphs if p.style.name=='Heading 1']
    entries=[p for p in doc.paragraphs if p.style.name=='Manual TOC Entry']
    for title,p in zip(headings,entries):
        candidates=[i+1 for i,text in enumerate(texts) if i>1 and ''.join(title.split()) in ''.join(text.split())]
        if not candidates:raise RuntimeError(f'TOC target not found in rendered DOCX: {title}')
        text=p._p.find('.//'+qn('w:t'));text.text=title+'  ...  '+str(candidates[0])
    doc.save(docx);normalize_docx(docx,timestamp)
    with tempfile.TemporaryDirectory(prefix='manual-office-final-') as temp:
        subprocess.run([office,f'-env:UserInstallation={Path(temp).as_uri()}','--headless','--convert-to','pdf:writer_pdf_Export','--outdir',str(out),str(docx)],check=True,timeout=180)
    document=fitz.open(pdf)
    metadata=document.metadata;dt=datetime.fromtimestamp(timestamp,timezone.utc).strftime('D:%Y%m%d%H%M%SZ')
    metadata.update({'creationDate':dt,'modDate':dt,'author':'Adam Berba','title':'The Vibe Coding Operations Manual — Community Edition v1.0.0'})
    document.set_metadata(metadata)
    xml_metadata=document.get_xml_metadata()
    if xml_metadata:
        iso=datetime.fromtimestamp(timestamp,timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
        xml_metadata=re.sub(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z',iso,xml_metadata)
        document.set_xml_metadata(xml_metadata)
    document.xref_set_key(-1,'ID',f'[<{manifest_hash[:32]}><{manifest_hash[:32]}>]')
    temp_pdf=pdf.with_suffix('.normalized.pdf');document.save(temp_pdf,garbage=4,deflate=True,no_new_id=True);document.close();temp_pdf.replace(pdf)
    manifest['tools']={'pandoc':run('pandoc','--version').splitlines()[0],'libreoffice':run(office,'--version').strip(),'chromium':run(os.environ.get('CHROMIUM',shutil.which('chromium')),'--version').strip(),'python':run('python3','--version').strip(),**{p:importlib.metadata.version(p) for p in ['python-docx','PyMuPDF','Pillow','playwright']},'mermaid':json.loads((ROOT/'tools/document-build/node_modules/mermaid/package.json').read_text())['version']}
    manifest['assets']={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in [pdf,docx]}
    manifest['diagrams']=len(all_diagrams)
    (out/'build-manifest.json').write_text(json.dumps(manifest,indent=2,sort_keys=True)+'\n')
    (out/'SHA256SUMS').write_text(''.join(f'{value}  {name}\n' for name,value in manifest['assets'].items()))
    print(json.dumps({'source_revision':revision,'diagrams':len(all_diagrams),'assets':manifest['assets']},indent=2))

if __name__=='__main__':main()
