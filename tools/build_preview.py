"""Render a lightweight local preview from the Jekyll sources; GitHub Pages uses Jekyll."""
from pathlib import Path
import argparse, html, re, shutil
import markdown, sass, yaml
from bs4 import BeautifulSoup
from liquid import DictLoader, Environment

ROOT = Path(__file__).resolve().parents[1]

def frontmatter(text):
    if text.startswith('---\n'):
        _, metadata, body = text.split('---\n', 2)
        return yaml.safe_load(metadata) or {}, body
    return {}, text

def slug(value, separator):
    return re.sub(r'[^a-z0-9 -]', '', value.lower()).replace(' ', separator)

def build():
    site = yaml.safe_load((ROOT / '_config.yml').read_text(encoding='utf-8'))
    site['data'] = {p.stem: yaml.safe_load(p.read_text(encoding='utf-8')) for p in (ROOT / '_data').glob('*.yml')}
    metadata, body = frontmatter((ROOT / '_pages/about.md').read_text(encoding='utf-8'))
    page = dict(metadata, url='/')
    includes = {p.relative_to(ROOT / '_includes').as_posix(): p.read_text(encoding='utf-8') for p in (ROOT / '_includes').rglob('*.html')}
    def include_strings(text):
        return re.sub(r'{%\s*include\s+([\w./-]+)\s*%}', lambda m: '{% include "' + m[1] + '" %}', text)
    env = Environment(loader=DictLoader({k: include_strings(v) for k, v in includes.items()}))
    env.add_filter('relative_url', lambda value: str(value).lstrip('/'))
    env.add_filter('markdownify', lambda value: markdown.markdown(str(value)))
    env.add_filter('strip_html', lambda value: BeautifulSoup(str(value), 'html.parser').get_text())
    env.add_filter('escape_once', lambda value: html.escape(html.unescape(str(value))))
    ctx = dict(site=site, page=page, layout={'author_profile': True})
    body = env.from_string(body).render(**ctx)
    # Kramdown renders markdown='1' inside an otherwise unmarked paper-box div.
    # Python-Markdown handles nested raw HTML differently, so convert these blocks first.
    body = re.sub(r"<div class='paper-box-text' markdown='1'>(.*?)</div>", lambda m: "<div class='paper-box-text'>" + markdown.markdown(m[1].strip(), extensions=['extra']) + '</div>', body, flags=re.S)
    content = markdown.markdown(body, extensions=['extra', 'toc'], extension_configs={'toc': {'slugify': slug}})
    layout = frontmatter((ROOT / '_layouts/default.html').read_text(encoding='utf-8'))[1]
    rendered = env.from_string(include_strings(layout)).render(content=content, **ctx)
    out = ROOT / 'preview'
    out.mkdir(exist_ok=True)
    for folder in ['assets', 'images', 'files', 'papers']:
        if (ROOT / folder).is_dir():
            shutil.copytree(ROOT / folder, out / folder, dirs_exist_ok=True)
    scss = frontmatter((ROOT / 'assets/css/main.scss').read_text(encoding='utf-8'))[1]
    (out / 'assets/css/main.css').write_text(sass.compile(string=scss, include_paths=[str(ROOT / '_sass')], output_style='compressed'), encoding='utf-8')
    (out / 'index.html').write_text(rendered, encoding='utf-8')
    doc = markdown.markdown((ROOT / 'docs/MAINTENANCE.zh-CN.md').read_text(encoding='utf-8'), extensions=['extra', 'toc'])
    (ROOT / 'docs/MAINTENANCE.html').write_text('<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>维护你的学术主页</title><style>body{max-width:960px;margin:40px auto;padding:0 24px;font:16px/1.8 system-ui;color:#263445}a{color:#224b8d}pre{padding:16px;background:#f3f5f8;overflow:auto}code{font-family:Consolas,monospace}table{border-collapse:collapse}td,th{border:1px solid #ddd;padding:8px 12px}img{max-width:100%}</style><body>'+doc+'</body></html>', encoding='utf-8')
    print('Preview built:', out / 'index.html')
    return out

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--serve', action='store_true')
    parser.add_argument('--port', type=int, default=8000)
    args = parser.parse_args()
    out = build()
    if args.serve:
        from functools import partial
        from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
        print(f'Open http://127.0.0.1:{args.port}', flush=True)
        ThreadingHTTPServer(('127.0.0.1', args.port), partial(SimpleHTTPRequestHandler, directory=str(out))).serve_forever()
