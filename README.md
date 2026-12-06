# Zhicheng Liao — Academic Homepage

A compact Jekyll academic homepage adapted from [Zhiqiu Lin's website](https://linzhiqiu.github.io/) and [AcadHomepage](https://github.com/RayeRen/acad-homepage.github.io). The original sidebar, typography, paper-box components, Sass theme, and JavaScript navigation are retained.

- Personal details: `_config.yml`
- Biography, news, awards, education: `_pages/about.md`
- Refined publication cards: `_data/publications.yml`
- Imported card styling / interactions: `assets/css/research-upgrade.css`, `assets/js/research-cards.js`
- Navigation: `_data/navigation.yml`
- Paper images / portrait: `images/`
- BibTeX / PDFs: `files/`
- Maintenance and deployment guide: [Chinese guide](docs/MAINTENANCE.zh-CN.md) / [HTML guide](docs/MAINTENANCE.html)

## Preview

Open `preview/index.html` for the included static preview. After editing the sources, regenerate it with:

```bash
python -m pip install -r requirements-preview.txt
python tools/build_preview.py --serve
```

The Python preview supports this page's current Liquid/Markdown constructs. It is not a general replacement for Jekyll. For the authoritative Jekyll build:

```bash
bundle install
bundle exec jekyll serve
```

## GitHub Pages

The GitHub account is configured as `zhix000`, with `repository: zhix000/zhix000.github.io`, `url: https://zhix000.github.io`, and an empty `baseurl`. Upload the project contents to that repository. Select **Settings → Pages → Deploy from a branch → main → /(root)**. Do not add a root `.nojekyll` file. Do not upload only the preview directory. See the guide for project-repository URLs and adding new papers/projects.

Publication metadata follows the two BibTeX entries supplied by the owner. No citation counts, unprovided social profiles, reviewer roles, or acceptance claims have been added. The owner-provided `scholar.jpg` is copied unchanged to `images/profile.jpg`; a CSS crop centers the face inside the circular avatar.

The original MIT license is retained in `LICENSE`. See `docs/SOURCES.md` for provenance and third-party notices.

## Maintain your academic homepage

See **[维护你的学术主页](docs/MAINTENANCE.zh-CN.md)** ([readable HTML](docs/MAINTENANCE.html)) for version-specific editing, publications, standalone paper websites, preview, deployment, and troubleshooting.

Create a standalone paper website without overwriting an existing project:

```bash
python tools/new_paper_page.py new-work
```

Edit `papers/new-work/index.html` and its `assets/`, then add `project: "/papers/new-work/"` to the matching record in `_data/publications.yml`. An external HTTPS project URL is also supported; `website` is an optional alias. The homepage displays **Project** only when a link is supplied. The preview builder copies the `papers/` directory so the complete path works at `http://127.0.0.1:8000/papers/new-work/`. Template text and figures are placeholders and must be replaced before publication.
