import html
import re


def split_slides(md_text):
    raw = re.split(r"(?m)^---\s*$", md_text.strip())
    return [chunk.strip() for chunk in raw if chunk.strip()]


def render_inline(text):
    return html.escape(text)


def render_slide(chunk):
    lines = chunk.splitlines()
    out = []
    for line in lines:
        s = line.strip()
        if not s:
            continue
        if s.startswith("# "):
            out.append(f"<h1>{render_inline(s[2:])}</h1>")
        elif s.startswith("## "):
            out.append(f"<h2>{render_inline(s[3:])}</h2>")
        else:
            out.append(f"<p>{render_inline(s)}</p>")
    return "\n".join(out)
