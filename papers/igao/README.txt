IGAO project website - revision 3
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

Start here
  index.html: paper overview and scientific results
  iqa.html: 20 cross-IQA examples
  attention.html: 12 image-and-attention examples

Local preview
  In this directory run:
    python -m http.server 8000
  Visit http://localhost:8000
  The site is buildless and also works on ordinary static HTTPS hosting.

GitHub Pages
  Push the directory contents to the desired repository using Git.
  Select the repository branch and root directory in Settings > Pages.
  .nojekyll is included. No package installation, API key or remote font is needed.
  Preparing this directory did not create or publish an online repository.

Scientific content
  Quality metrics: main paper Table 2.
  GenEval overall accuracy: main paper Table 4.
  MS COCO fidelity: main paper Table 3.
  Stage ablation: main paper Table 6, SD1.4 with IPCE-specific AAMP.
  Resource usage: supplement Table S14, 512x512 on NVIDIA RTX 3090.
  Values are reported in absolute units, with comparison conditions and sources.
  IGAO and the corresponding IQA-specific AAMP are identified separately.

Experiment assets
  All display images are derived from supplied experiments and paper figures.
  IQA photos are lossless WebP crops of the native 256x256 comparison panels.
  Final attention-case photos are 512x512 display-optimized WebP copies.
  Heatmaps retain their source normalization, palette and difference colorbars.
  No contrast enhancement or replacement experimental output is generated.
  The PDF is requested only after the Paper & Supplement link is opened.
  Thumbnails and current-case assets are loaded on demand.

Attention capture semantics
  Main SD1.4 attention uses viridis; internal initialization uses coolwarm.
  The other selected attention archive uses coolwarm.
  Signed deltas retain the original red-increase / blue-decrease convention.
  Initial iteration deltas reference global R0 I0, including resampling rounds.
  Main before/after and denoising deltas reference Before Init.
  Selected initialization rounds are navigation choices based on visible change,
  not assertions about the optimizer's chosen candidate.
  The two saved t=961 captures are retained as separate ordinal observations.
  t=821 or t=857 is the last saved attention in the corresponding archive,
  not the final denoising step. The final-image pair is labelled separately.
  No baseline decoded frame is presented as an optimized frame.

Authors and links
  Authors have plain names and affiliations only.
  Baoliang Chen is marked as the corresponding author.
  No personal-profile, unverified code-repository, or arXiv links are added.
  The supplied PDF remains available at assets/paper/IGAO.pdf.

Files for editing
  tools/prepare_v3.py: v3 assets, page structure and supplied citation
  tools/prepare_assets_v2.py: legacy v2 source selection (retained for provenance)
  tools/build_pages.py and tools/build_assets.py: convenience entry points
  assets/site.css, assets/revision.css and assets/revision-v3.css: presentation
  assets/site.js, assets/revision.js and assets/revision-v3.js: interactions
  assets/results.js: numerical result values
  tools/asset_manifest.json: selected source IDs and hashes
  tools/results_provenance.json: numerical sources

Asset rebuilding requires Pillow, PyMuPDF and the supplied original datasets.
Update the local paths and the new-output-directory assertion before rebuilding
on another computer. The numerical tables are editable in assets/results.js.
