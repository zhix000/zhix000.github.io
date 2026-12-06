"""Create a standalone paper project page without overwriting existing work."""
from pathlib import Path
import argparse
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]

def create_paper_page(slug):
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
        raise ValueError("Use lowercase letters, digits, and single hyphens, e.g. ma-clip.")
    source = ROOT / "docs/templates/paper-page"
    if not source.is_dir():
        raise FileNotFoundError(f"Template is missing: {source}")
    papers = (ROOT / "papers").resolve()
    target = papers / slug
    if not target.resolve().is_relative_to(papers):
        raise ValueError("The project path must stay inside papers/.")
    if target.exists():
        raise FileExistsError(f"Already exists; no files were changed: {target}")
    papers.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source, target)
    return target

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slug", help="Project directory name, e.g. ma-clip")
    args = parser.parse_args()
    try:
        target = create_paper_page(args.slug)
    except (ValueError, OSError) as error:
        parser.exit(1, f"Error: {error}\n")
    print(f"Created: {target}")
    print("Replace the template text, resource links, figures, and BibTeX.")
    print(f'Add to the matching entry in _data/publications.yml: project: "/papers/{args.slug}/"')
    print("Preview: python tools/build_preview.py --serve")

if __name__ == "__main__":
    main()
