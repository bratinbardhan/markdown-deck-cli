import html
import re


def split_slides(md_text):
    raw = re.split(r"(?m)^---\s*$", md_text.strip())
    return [chunk.strip() for chunk in raw if chunk.strip()]


def render_inline(text):
    safe = html.escape(text)
    safe = re.sub(r"`([^`]+)`", r"<code>\1</code>", safe)
    safe = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", safe)
    return safe


def render_slide(chunk):
    lines = chunk.splitlines()
    out = []
    in_list = False
    for line in lines:
        s = line.strip()
        if not s:
            continue
        if s.startswith("- ") or s.startswith("* "):
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"<li>{render_inline(s[2:])}</li>")
            continue
        if in_list:
            out.append("</ul>")
            in_list = False
        if s.startswith("# "):
            out.append(f"<h1>{render_inline(s[2:])}</h1>")
        elif s.startswith("> "):
            out.append(f"<blockquote>{render_inline(s[2:])}</blockquote>")
        elif s.startswith("### "):
            out.append(f"<h3>{render_inline(s[4:])}</h3>")
        elif s.startswith("## "):
            out.append(f"<h2>{render_inline(s[3:])}</h2>")
        else:
            out.append(f"<p>{render_inline(s)}</p>")
    if in_list:
        out.append("</ul>")
    return "\n".join(out)
