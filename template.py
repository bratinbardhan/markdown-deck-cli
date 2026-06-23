import html


def build_html(slides_html, title, css):
    sections = []
    for idx, body in enumerate(slides_html):
        cls = "slide active" if idx == 0 else "slide"
        sections.append(f'<section class="{cls}">\n{body}\n</section>')
    joined = "\n".join(sections)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{html.escape(title)}</title>
  <style>{css}</style>
</head>
<body>
  {joined}
  <div class="hud" id="hud">1 / {len(slides_html)}</div>
  <script>
    const slides = [...document.querySelectorAll(".slide")];
    const hud = document.getElementById("hud");
    let idx = Math.max(0, (parseInt(location.hash.slice(1), 10) || 1) - 1);
    if (idx > 0 && idx < slides.length) {{ slides[0].classList.remove("active"); slides[idx].classList.add("active"); hud.textContent = (idx + 1) + " / " + slides.length; }}
    function show(n) {{
      idx = Math.max(0, Math.min(slides.length - 1, n));
      slides.forEach((s, i) => s.classList.toggle("active", i === idx));
      hud.textContent = (idx + 1) + " / " + slides.length;
      history.replaceState(null, "", "#" + (idx + 1));
    }}
    document.body.addEventListener("dblclick", () => show(idx + 1));
    document.addEventListener("keydown", (e) => {{
      if (e.key === "ArrowRight" || e.key === " ") show(idx + 1);
      if (e.key === "ArrowLeft") show(idx - 1);
      if (e.key === "Home") show(0);
      if (e.key === "End") show(slides.length - 1);
    }});
  </script>
</body>
</html>
"""
