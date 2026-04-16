import argparse
import os
from parser import render_slide, split_slides
from template import build_html
from themes import build_css


def compile_deck(src_path, out_path, title, theme):
    with open(src_path, encoding="utf-8") as f:
        md = f.read()
    chunks = split_slides(md)
    slides_html = [render_slide(c) for c in chunks]
    html_out = build_html(slides_html, title=title, css=build_css(theme))
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html_out)
    print(f"Built {out_path} ({len(slides_html)} slides)")


def main():
    ap = argparse.ArgumentParser(description="Compile Markdown into an HTML slide deck.")
    ap.add_argument("input", help="Source Markdown file")
    ap.add_argument("-o", "--output", help="Output HTML path")
    ap.add_argument("--title", default=None, help="HTML page title")
    ap.add_argument("--theme", default="ivory", choices=["ivory", "slate"])
    args = ap.parse_args()

    if not os.path.isfile(args.input):
        raise SystemExit(f'Input file not found: {args.input}')
    out = args.output or (os.path.splitext(args.input)[0] + ".html")
    title = args.title or os.path.splitext(os.path.basename(args.input))[0]
    compile_deck(args.input, out, title, args.theme)


if __name__ == "__main__":
    main()
