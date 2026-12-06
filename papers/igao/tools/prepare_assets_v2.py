"""Rebuild the curated paper-site assets. Original experiments are never rerun.

IQA photos are lossless crops of the provided comparison strips. Attention
sprites retain source palettes, normalization and signed-difference colorbars.
"""
from pathlib import Path
import hashlib,json,shutil
import pymupdf
from PIL import Image

ROOT=Path(__file__).resolve().parents[1]
WORK=Path(r'C:\Users\Administrator\Desktop\CVPR2027')
PAPER=Path(r'C:\Users\Administrator\Desktop\CVPR_18211_IGAO\CVPR2027.pdf')
IQA_SOURCE=Path(r'C:\Users\Administrator\Desktop\vis_partiprompts_compare')
PROMPTS=Path(r'D:\Codes\DF\initno-main\prompt_dataset\PartiPrompts.json')
IQA_IDS=[125,175,227,202,237,238,151,152,176,223,239,193,118,222,102,192,264,106,76,38]
ATTENTION=[('sd14',98),('sd14',20),('sd14',80),('sd14',93),('sd14',3),('sd14',96),('sd14',89),('sd14',41),('sd3',32),('sd3',9),('sd3',34),('sd3',36)]
HERO_IDS=[41,80,3,96]
MODELS=['Base','IPCE','CAGIQA','AMFNet','LIQE','ARNIQA']
REFERENCED=set()

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()

def save(im,path,width=None,lossless=False):
    path.parent.mkdir(parents=True,exist_ok=True);im=im.convert('RGB')
    if width and im.width>width:im=im.resize((width,round(im.height*width/im.width)),Image.Resampling.LANCZOS)
    im.save(path,'WEBP',quality=95,method=6,lossless=lossless)
    rel=path.relative_to(ROOT).as_posix();REFERENCED.add(rel);return rel

def tile(im,layout,col,ch,bar):
    x0,x1=layout['x'][col];y0,y1=layout['y'][ch]
    if bar:x1=layout['x'][col+1][0]-7 if col+1<len(layout['x']) else layout['width']-5
    crop=im.crop((x0,y0,x1,y1));canvas=Image.new('RGB',(288 if bar else 192,192),'white')
    crop.thumbnail(canvas.size,Image.Resampling.LANCZOS)
    canvas.paste(crop,((canvas.width-crop.width)//2,(canvas.height-crop.height)//2));return canvas

def sprite(im,layout,columns,path,bar=False):
    w=288 if bar else 192;canvas=Image.new('RGB',(w*len(columns),576),'white')
    for i,col in enumerate(columns):
        if col is not None:
            for ch in range(3):canvas.paste(tile(im,layout,col,ch,bar),(i*w,ch*192))
    return dict(src=save(canvas,path),columns=len(columns),rows=3)

def extract(pdf,xref,name,width):
    pix=pymupdf.Pixmap(pdf,xref)
    mask=pdf.extract_image(xref).get('smask',0)
    if mask:pix=pymupdf.Pixmap(pix,pymupdf.Pixmap(pdf,mask))
    im=Image.frombytes('RGBA' if pix.alpha else 'RGB',(pix.width,pix.height),pix.samples)
    if im.mode=='RGBA':
        bg=Image.new('RGBA',im.size,'white');bg.alpha_composite(im);im=bg.convert('RGB')
    return save(im,ROOT/'assets'/'figures'/f'{name}.webp',width)

def main():
    assets=ROOT/'assets';data=dict(models=MODELS,iqa=[],attention=[],heroes=[])
    manifest=dict(revision=2,paper='CVPR2027.pdf',figures={},iqa=[],attention=[],heroes=[])
    pdf=pymupdf.open(PAPER)
    for page_index,name,width in [(0,'introduction',1800),(2,'aamp',1600),(3,'framework',2600),(4,'csgr',2000)]:
        x=pdf[page_index].get_images(full=True)[0][0]
        extract(pdf,x,name,width);manifest['figures'][name]=dict(pdf_page=page_index+1,xref=x)
    for xref,name,page,width in [(670,'structured_attention',13,2400),(771,'additional_rebalancing',18,2600)]:
        extract(pdf,xref,name,width);manifest['figures'][name]=dict(pdf_page=page,xref=xref)
    (assets/'paper').mkdir(exist_ok=True)
    target_pdf=assets/'paper'/'IGAO.pdf'
    if not target_pdf.exists() or sha(target_pdf)!=sha(PAPER):shutil.copy2(PAPER,target_pdf)
    prompts={int(r['id']):r['input'] for r in json.loads(PROMPTS.read_text(encoding='utf-8-sig'))}
    for id in IQA_IDS:
        source=IQA_SOURCE/f'compare_{id}.png';images={}
        with Image.open(source) as im:
            assert im.size==(1600,338)
            for model,x in zip(MODELS,[12,276,540,804,1068,1332]):
                images[model]=save(im.crop((x,40,x+256,296)),assets/'iqa'/f'{id:03d}'/f'{model.lower()}.webp',lossless=True)
            thumb=save(im.crop((540,40,796,296)),assets/'iqa'/f'{id:03d}'/'thumb.webp',112)
        data['iqa'].append(dict(id=id,prompt=prompts[id],images=images,thumb=thumb))
        manifest['iqa'].append(dict(id=id,prompt=prompts[id],source=source.name,source_sha256=sha(source),supplement=id not in [76,38],native_resolution=[256,256],lossless_crops=True))
    sets={}
    for family in ['sd14','sd3']:
        folder=WORK/f'vis_{family}_comparison'
        sets[family]=(folder,json.loads((folder/'dataset_manifest.json').read_text(encoding='utf-8'))['records'])
    for public_id,(family,id) in enumerate(ATTENTION,1):
        parent,records=sets[family];r=next(r for r in records if r['id']==id)
        folder=assets/'attention'/f'a{public_id:02d}';out=dict(id=public_id,prompt=r['prompt'])
        for key in ['baseline','optimized']:
            source=parent/r['assets'][key];assert sha(source)==r['sha256'][key]
            with Image.open(source) as im:out[key]=save(im,folder/f'{key}.webp',512)
        with Image.open(parent/r['assets']['optimized']) as im:out['thumb']=save(im,folder/'thumb.webp',112)
        rnd=r['best_round']['round'];states=[s for s in r['init_states'] if s['round']==rnd]
        with Image.open(parent/r['assets']['internal_combined']) as im:
            ia=sprite(im,r['maps']['init_attention'],[s['column'] for s in states],folder/'init_attention.webp')
        with Image.open(parent/r['assets']['internal_delta']) as im:
            di=sprite(im,r['maps']['init_delta'],[s['delta_column'] for s in states],folder/'init_delta.webp',True)
        offset=0 if family=='sd14' else 1
        main_key='attention' if family=='sd14' else 'combined'
        with Image.open(parent/r['assets'][main_key]) as im:
            ma=sprite(im,r['maps']['attention'],[offset,offset+1]+[offset+2+j for j in range(10)],folder/'main_attention.webp')
        with Image.open(parent/r['assets']['delta']) as im:
            md=sprite(im,r['maps']['delta'],list(range(1,12)),folder/'main_delta.webp',True)
        out['init']=dict(round=rnd,attention=ia,delta=di,states=[dict(label=s['label'],a=i,d=i if s['delta_column'] is not None else None) for i,s in enumerate(states)])
        times=r['steps'];labels=[]
        for i,t in enumerate(times):labels.append(f'{i+1:02d} · t={t}' if times.count(t)>1 else f't = {t}')
        out['main']=dict(attention=ma,delta=md,timesteps=times,labels=labels,palette='viridis' if family=='sd14' else 'coolwarm')
        data['attention'].append(out)
        manifest['attention'].append(dict(public_id=public_id,source_collection=parent.name,source_id=id,optimized_sha256=r['sha256']['optimized'],baseline_sha256=r['sha256']['baseline'],round=rnd,iteration_count=len(states),timesteps=times,paper_figure=6 if family=='sd14' else 5))
    parent,records=sets['sd14']
    for j,id in enumerate(HERO_IDS,1):
        r=next(r for r in records if r['id']==id);out=dict(id=j,prompt=r['prompt'])
        for key in ['baseline','optimized']:
            with Image.open(parent/r['assets'][key]) as im:out[key]=save(im,assets/'hero'/str(j)/f'{key}.webp',512)
        data['heroes'].append(out);manifest['heroes'].append(dict(id=j,source_collection=parent.name,source_id=id,paper_figure=6))
    (assets/'data.js').write_text('window.IGAO_DATA = '+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf-8')
    (ROOT/'tools'/'asset_manifest.json').write_text(json.dumps(manifest,indent=2),encoding='utf-8')
    # Prune only copied/generated WebP files inside this new revision directory.
    expected=Path(r'C:\Users\Administrator\Desktop\homepage\igao.github.io-v2').resolve()
    assert ROOT.resolve()==expected
    for path in assets.rglob('*.webp'):
        assert path.resolve().is_relative_to(expected)
        if path.relative_to(ROOT).as_posix() not in REFERENCED:path.unlink()
    for path in sorted(assets.rglob('*'),key=lambda p:len(p.parts),reverse=True):
        if path.is_dir() and not any(path.iterdir()):path.rmdir()
    print(json.dumps({'iqa_cases':len(data['iqa']),'attention_cases':len(data['attention']),'heroes':len(data['heroes']),'web_image_mb':round(sum(p.stat().st_size for p in assets.rglob('*.webp'))/1048576,2)}))

if __name__=='__main__':main()
