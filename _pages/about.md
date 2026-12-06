---
permalink: /
title: ""
excerpt: "Zhicheng Liao — Computer Vision, Image Quality Assessment, and Image Generation."
author_profile: true
redirect_from: [/about/, /about.html]
---

<span class='anchor' id='about-me'></span>

Hi! I am **Zhicheng Liao**, an M.S. student in the School of Computer Science at [South China Normal University](https://www.scnu.edu.cn/), advised by Prof. **Baoliang Chen**. I received my undergraduate degree from the same school in 2025.

My research interests include **computer vision**, **image quality assessment**, and **image generation**. I am interested in evaluating perceptual quality and improving the quality of generated images.

Feel free to contact me at [zcliao@m.scnu.edu.cn](mailto:zcliao@m.scnu.edu.cn). You can also find my publications on [Google Scholar](https://scholar.google.com/citations?user=pYJxwA8AAAAJ&hl=en).

# 🔥 News
- *2026*: Received the **National Scholarship for Graduate Students**.
- *2026*: **MA-CLIP** was published at **AAAI 2026**.
- *2025*: Released **Plug In, Grade Right: Psychology-Inspired AGIQA**, a pluggable grading module for image quality assessment.

<section class="research-section research-upgrade" id="-publications" aria-labelledby="research-title"><div class="section-heading"><h2 id="research-title">Research &amp; publications</h2><a class="section-link" href="{{ site.author.googlescholar }}">Google Scholar</a></div>
{% for paper in site.data.publications %}
<article class="paper" id="{{ paper.id }}"><button class="paper-preview" data-figure="{{ paper.image | relative_url }}" data-title="{{ paper.short_title }}" aria-label="Enlarge {{ paper.short_title }} figure"><img src="{{ paper.image | relative_url }}" alt="{{ paper.image_alt }}" width="600" height="400" loading="lazy"><span class="preview-caption">{{ paper.figure_caption }}<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 3H3v5m13-5h5v5M3 16v5h5m13-5v5h-5"/></svg></span></button>
<div class="paper-info"><p class="venue">{{ paper.venue }}</p><h3><a href="{{ paper.paper_url }}">{{ paper.title }}</a></h3><p class="authors">{% for author in paper.authors %}{% if author == site.author.name %}<strong>{{ author }}</strong>{% else %}{{ author }}{% endif %}{% unless forloop.last %}, {% endunless %}{% endfor %}</p><p class="paper-summary">{{ paper.summary }}</p><div class="paper-links"><a href="{{ paper.paper_url }}">Paper</a>{% assign project_url = paper.project | default: paper.website %}{% if project_url %}{% if project_url contains '://' %}<a href="{{ project_url }}">Project</a>{% else %}<a href="{{ project_url | relative_url }}">Project</a>{% endif %}{% endif %}{% if paper.arxiv %}<a href="{{ paper.arxiv }}">arXiv</a>{% endif %}{% if paper.code %}<a href="{{ paper.code }}">Code</a>{% endif %}<button type="button" data-citation="{{ paper.id }}">BibTeX</button><button type="button" data-figure="{{ paper.method_image | relative_url }}" data-title="{{ paper.short_title }} — Method">Method</button></div><p class="citation-detail">{{ paper.citation }}</p><template id="bib-{{ paper.id }}" data-download="{{ paper.bib_file | relative_url }}">{{ paper.bibtex | escape }}</template></div></article>
{% endfor %}
</section>

# 🎖 Honors and Awards
- *2026*: **National Scholarship for Graduate Students**.
- *2024*: **National Scholarship for Undergraduate Students**.
- **National Second Prize**, Ascend AI Track, Huawei ICT Competition.
- **Outstanding Graduate**, South China Normal University (Undergraduate).

# 📖 Education
- *2025–2028 (expected)*, **M.S. student**, School of Computer Science, South China Normal University. Advisor: Prof. Baoliang Chen.
- *2021–2025*, **Undergraduate**, School of Computer Science, South China Normal University.

