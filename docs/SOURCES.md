# Sources and modification notes

## Template

- Reference page: https://linzhiqiu.github.io/
- Repository: https://github.com/linzhiqiu/linzhiqiu.github.io
- Source revision: `0682f5346a5f717c668b263237ed5e64c6b9daee` (retrieved 2026-12-05).
- Upstream template: https://github.com/RayeRen/acad-homepage.github.io
- Original MIT license retained verbatim in the root LICENSE (Copyright 2022 Yi Ren).
- Sass theme, fonts, navigation scripts, original `paper-box` markup and default layout are retained. New code changes personal content, uses deployment-aware internal URLs, removes unneeded analytics/MathJax and old profiles, adds local preview support and small accessibility/responsive fixes.

## Personal information

Owner-provided profile screenshot: name, pronouns, preferred email, education dates, advisor, research areas. Owner-provided award list and two BibTeX entries are the authority for awards and publication status. No identity match was inferred from unrelated same-name Google search results. The owner-provided C:/Users/Administrator/Desktop/scholar.jpg is copied byte-for-byte to images/profile.jpg. The circular crop is defined in CSS; the original photograph is unchanged.

The advisor's name follows the supplied screenshot (Baoliang Chen); publication authors follow the supplied BibTeX (Baoliang Chen). Graduation year 2028 is marked expected. The profile account's join date is not used as an education date. The owner confirmed the GitHub account zhix000. The profile link and standard GitHub Pages user-site configuration now use that account. A code repository is linked only where the paper itself identifies it.

## Papers and figure assets

1. MA-CLIP: https://arxiv.org/abs/2511.09948 ; framework figure: https://arxiv.org/html/2511.09948v3/frame.png ; code URL verified from the paper: https://github.com/zhix000/MA-CLIP . AAAI 2026 volume/issue/pages follow the owner's BibTeX; DOI: https://doi.org/10.1609/aaai.v40i9.37627 .
2. AGQG: https://arxiv.org/abs/2512.22780 ; framework figure: https://arxiv.org/html/2512.22780v1/img_frame2.png . Status: arXiv preprint, 2025, per owner's BibTeX.

Images are the owner's paper figures resized for the homepage; no third-party personal photos or research contributions are included. Paper authors retain rights in their figures. Google Scholar profile https://scholar.google.com/citations?user=pYJxwA8AAAAJ was provided by the owner; automated access triggered verification, so no citation metrics or exhaustive publication claims are displayed.

## Third-party components

The template incorporates Minimal Mistakes (Michael Rose), AcademicPages, and AcadHomepage under MIT licenses. Font Awesome CSS/code is MIT; Font Awesome Free fonts use SIL OFL 1.1 and SVG icons use CC BY 4.0. Academicons CSS is MIT and fonts use SIL OFL 1.1. Existing copyright/license headers in Sass, CSS, and JS files are retained. jQuery and its bundled navigation/lightbox/scroll/sticky plugins retain their upstream headers. See THIRD_PARTY_LICENSES.txt for included license texts and URLs.

2026-12-06 update: the rounded-square avatar styling and Research & publications cards were integrated from the refined local version into the original sidebar layout, including scoped CSS, figure dialogs, and BibTeX interactions. Publication metadata is now maintained in _data/publications.yml.
