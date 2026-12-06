"""Create the requested local-only v3 revision, preserving the v2 project."""
from pathlib import Path
from PIL import Image, ImageChops
from bs4 import BeautifulSoup
import base64, hashlib, html, io, json, re, shutil
import xml.etree.ElementTree as ET

PARENT = Path(r'C:\Users\Administrator\Desktop\homepage')
SOURCE = PARENT / 'igao.github.io-v2'
ROOT = PARENT / 'igao.github.io-v3'
CASES = Path(r'C:\Users\Administrator\Desktop\CVPR2027')
TEMP = Path(r'C:\Users\Administrator\AppData\Local\Temp')

BIBTEX = '''@inproceedings{liao2026beyond,
  title={Beyond Cosine Similarity: Magnitude-Aware CLIP for No-Reference Image Quality Assessment},
  author={Liao, Zhicheng and Wu, Dongxu and Shi, Zhenshan and Mai, Sijie and Zhu, Hanwei and Zhu, Lingyu and Jiang, Yuncheng and Chen, Baoliang},
  booktitle={Proceedings of the AAAI Conference on Artificial Intelligence},
  volume={40}, number={9}, pages={6934--6942}, year={2026},
  doi={10.1609/aaai.v40i9.37627}
}'''

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def fragment(text):
    return BeautifulSoup(text, 'html.parser')

def compare(r):
    p=html.escape(r['prompt'], quote=True)
    return f'''<figure><div class="comparison" data-compare><img src="{r['baseline']}" alt="Base: {p}" width="512" height="512"><img class="optimized" src="{r['optimized']}" alt="IGAO: {p}" width="512" height="512"><span class="image-label">Base</span><span class="image-label right">IGAO</span><span class="comparison-line" aria-hidden="true"><span class="comparison-grip"></span></span><input type="range" min="0" max="100" value="50" aria-label="Compare Base and IGAO: {p}"></div><figcaption class="prompt">{p}</figcaption></figure>'''

def main():
    assert SOURCE.resolve() != ROOT.resolve()
    if not ROOT.exists():
        shutil.copytree(SOURCE, ROOT, ignore=shutil.ignore_patterns('__pycache__', '.git'))
    provenance={'revision':3, 'base_project':str(SOURCE), 'hero_sources':[], 'analysis_sources':[]}
    data_path=ROOT/'assets/data.js'
    data=json.loads(data_path.read_text(encoding='utf-8').removeprefix('window.IGAO_DATA = ').strip().removesuffix(';'))
    heroes=[{'id':1, 'prompt':'A man in a hat', 'baseline':'assets/hero/1/baseline.webp', 'optimized':'assets/hero/1/optimized.webp'}]
    pairs=[
        ('A parrot on a perch', CASES/'vis_sd14_comparison/assets/098/baseline.png', CASES/'vis_sd14_comparison/assets/098/optimized.png'),
        ('A sign that says Deep Learning', CASES/'vis_sd3_comparison_2023/assets/064/baseline.png', CASES/'vis_sd3_comparison_2023/assets/064/optimized.png'),
        ('A cow in a pasture', CASES/'vis_sd3_comparison/assets/048/baseline.png', CASES/'vis_sd3_comparison/assets/048/optimized.png'),
        ('A green pepper', TEMP/'codex-clipboard-59ecee78-1083-4565-804f-78924eeb9e7e.png', TEMP/'codex-clipboard-63d874c7-8f30-4d44-8610-d3ec4f2cb4c2.png'),
    ]
    for n,(prompt,base,optimized) in enumerate(pairs,2):
        record={'id':n, 'prompt':prompt}
        folder=ROOT/'assets/hero'/str(n);folder.mkdir(exist_ok=True)
        for key,src in [('baseline',base),('optimized',optimized)]:
            dst=folder/(key+'.webp')
            im=Image.open(src).convert('RGB');im.save(dst, 'WEBP', lossless=True, method=6)
            assert ImageChops.difference(im,Image.open(dst).convert('RGB')).getbbox() is None
            record[key]=dst.relative_to(ROOT).as_posix()
            provenance['hero_sources'].append({'output':record[key],'source':str(src),'source_sha256':digest(src),'pixel_identical':True})
        heroes.append(record)
    data['heroes']=heroes
    data_path.write_text('window.IGAO_DATA = '+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf-8')

    # Preserve the original vector layout and native map/colorbar pixels.
    # Only the generation-model label is removed; PNGs are encoded losslessly.
    ET.register_namespace('', 'http://www.w3.org/2000/svg')
    analysis_figures=[]
    for id,name,title in [(53,'attention_evolution_train','A cartoon of a train going to the moon'),(55,'attention_evolution_lotus','A photo of a lotus flower made of water')]:
        src=CASES/'vis_sd3_comparison_2023/cases'/f'ID{id:03}'/'comparison.svg'
        tree=ET.fromstring(src.read_text(encoding='utf-8'))
        for text in tree.findall('.//{http://www.w3.org/2000/svg}text'):
            if text.text=='Baseline (SD3)':text.text='Base'
        for im in tree.findall('.//{http://www.w3.org/2000/svg}image'):
            for attr,value in list(im.attrib.items()):
                if value.startswith('data:image/png;base64,'):
                    original=Image.open(io.BytesIO(base64.b64decode(value.split(',',1)[1]))).convert('RGBA')
                    buf=io.BytesIO();original.save(buf,'WEBP',lossless=True,method=6)
                    assert ImageChops.difference(original,Image.open(io.BytesIO(buf.getvalue())).convert('RGBA')).getbbox() is None
                    im.set(attr,'data:image/webp;base64,'+base64.b64encode(buf.getvalue()).decode('ascii'))
        dst=ROOT/'assets/figures'/f'{name}.svg'
        dst.write_bytes(ET.tostring(tree,encoding='utf-8',xml_declaration=True))
        provenance['analysis_sources'].append({'source':str(src),'source_sha256':digest(src),'output':dst.relative_to(ROOT).as_posix(),'modifications':['Baseline (SD3) label replaced with Base','Embedded PNGs losslessly encoded as WebP']})
        analysis_figures.append(f'<figure class="figure evolution-example"><a href="assets/figures/{name}.svg" data-lightbox data-title="{html.escape(title,quote=True)}"><img src="assets/figures/{name}.svg" width="2400" height="600" alt="{html.escape(title,quote=True)}: Base and IGAO results, QDNT initialization and CSGR attention evolution with signed differences." loading="lazy" decoding="async"></a></figure>')

    for filename in ['index.html','iqa.html','attention.html']:
        soup=BeautifulSoup((ROOT/filename).read_text(encoding='utf-8'),'html.parser')
        nav=soup.select_one('#site-nav')
        if not nav.select_one('a[href="index.html#citation"]'):
            anchor=soup.new_tag('a',href='index.html#citation');anchor.string='BibTeX'
            nav.select_one('a[href="index.html#analysis"]').insert_after(anchor)
        if not soup.select_one('link[href="assets/revision-v3.css"]'):
            soup.head.append(soup.new_tag('link',rel='stylesheet',href='assets/revision-v3.css'))
            script=soup.new_tag('script',src='assets/revision-v3.js',defer='');soup.head.append(script)
        if filename=='index.html':
            for label in soup.select('.hero-takeaway'):label.decompose()
            grid=soup.select_one('.teaser-pairs');grid.clear()
            for record in heroes:grid.append(fragment(compare(record)))
            grid['id']='showcase-track';grid['aria-label']='Base and IGAO image comparisons'
            footer=soup.select_one('.showcase-footer');footer.clear()
            footer.append(fragment('<span>Drag to compare</span><a href="attention.html">Explore attention evolution</a>'))
            tabs=soup.select_one('.analysis-tabs')
            tabs['role']='tablist'
            if not tabs.select_one('[data-analysis="evolution"]'):
                tabs.insert(0,fragment('<button class="active" data-analysis="evolution" aria-pressed="true">Attention evolution</button>'))
            for b in tabs.select('button'):
                active=b.get('data-analysis')=='evolution'
                b['class']=['active'] if active else []
                b['aria-pressed']=str(active).lower()
                # Keep the existing accessible button-group pattern for all tabs.
            tabs['role']='group'
            previous=soup.select_one('[data-analysis-panel="evolution"]')
            if previous:previous.decompose()
            for panel in soup.select('[data-analysis-panel]'):panel['hidden']=''
            evolution=fragment('<div data-analysis-panel="evolution"><p class="section-summary">Attention evolution through QDNT initialization and CSGR-guided denoising. Signed differences indicate increases and decreases relative to Before Init.</p><div class="evolution-examples">'+''.join(analysis_figures)+'</div></div>')
            tabs.insert_after(evolution)
            if soup.select_one('#citation'):soup.select_one('#citation').decompose()
            citation=fragment('<section class="section citation-section" id="citation" aria-labelledby="citation-heading"><div class="container"><div class="section-heading"><div><p class="eyebrow">Citation</p><h2 id="citation-heading">BibTeX</h2></div><button class="button secondary copy-bibtex" type="button" id="copy-bibtex" aria-describedby="copy-status"><svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="8" y="8" width="12" height="13" rx="2"></rect><path d="M16 8V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v9a2 2 0 0 0 2 2h3"></path></svg><span>Copy BibTeX</span></button></div><pre class="citation-code"><code id="bibtex-code">'+html.escape(BIBTEX)+'</code></pre><p id="copy-status" class="copy-status" role="status" aria-live="polite"></p></div></section>')
            # Citation is the last main-content section, after Further analysis.
            soup.select_one('main').append(citation)
        (ROOT/filename).write_text(str(soup),encoding='utf-8')
    (ROOT/'assets/paper/citation.bib').write_text(BIBTEX+'\n',encoding='utf-8')
    (ROOT/'tools/revision_v3_manifest.json').write_text(json.dumps(provenance,indent=2,ensure_ascii=False),encoding='utf-8')
    original=(SOURCE/'README.txt').read_text(encoding='utf-8')
    original=re.sub(r'Revision highlights\n.*?(?=Scientific content)', '', original, flags=re.S)
    original=original.replace('tools/prepare_pages_v2.py: page content and structure', 'tools/prepare_v3.py: v3 assets, page structure and supplied citation')
    original=original.replace('tools/prepare_assets_v2.py: source selection and asset preparation', 'tools/prepare_assets_v2.py: legacy v2 source selection (retained for provenance)')
    original=original.replace('assets/site.css and assets/revision.css: presentation', 'assets/site.css, assets/revision.css and assets/revision-v3.css: presentation')
    original=original.replace('assets/site.js and assets/revision.js: interactions', 'assets/site.js, assets/revision.js and assets/revision-v3.js: interactions')
    new='''IGAO project website - revision 3
================================

This is a separate revision. The v2 project has not been changed.

Revision 3
  The first homepage comparison is retained. Four supplied comparison pairs
  (parrot, Deep Learning sign, cow, peppers) are added to the showcase.
  All five comparisons appear together in one row on a wide screen.
  Smaller screens wrap the comparisons into rows; no pagination is used. Original images appear on the left of every slider.
  The requested showcase tagline is removed.
  Further analysis opens with Attention evolution, followed by Structured
  attention, Spatial rebalancing and Resource usage. Train and lotus examples
  retain native signed difference colorbars and the original vector layout.
  A final BibTeX section has navigation links and a Copy BibTeX button, with
  a fallback for ordinary local-file previews. The entry is the temporary
  citation supplied by the user; replace it with the IGAO entry when available.
  No external script, image service, font or build dependency is required.

'''
    (ROOT/'README.txt').write_text(new+original[original.index('Start here'):],encoding='utf-8')
    self_path=Path(__file__).resolve()
    if self_path!=(ROOT/'tools/prepare_v3.py').resolve():shutil.copy2(self_path,ROOT/'tools/prepare_v3.py')
    for filename in ['build_pages.py','build_assets.py']:
        (ROOT/'tools'/filename).write_text('from prepare_v3 import main\nif __name__ == "__main__":\n    main()\n',encoding='utf-8')
    print(json.dumps({'root':str(ROOT),'hero_pairs':len(heroes),'attention_evolution_figures':2,'added_asset_mb':round(sum((ROOT/x['output']).stat().st_size for x in provenance['hero_sources']+provenance['analysis_sources'])/1024**2,2)}))

if __name__=='__main__':main()
