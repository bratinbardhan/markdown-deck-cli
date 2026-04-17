THEMES = {
    "slate": {
        "bg": "#F4F6F8",
        "card": "#FFFFFF",
        "ink": "#1C2430",
        "muted": "#5C6B7A",
        "accent": "#2B59C3",
        "border": "#DCE2EA",
    },
    "ivory": {
        "bg": "#F9F6F0",
        "card": "#FFFFFF",
        "ink": "#22211E",
        "muted": "#6B675E",
        "accent": "#2C6E49",
        "border": "#E4DDD1",
    },
}


def build_css(theme_name="ivory"):
    t = THEMES.get(theme_name, THEMES["ivory"])
    return f"""
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      background: {t['bg']};
      color: {t['ink']};
      font-family: system-ui, -apple-system, sans-serif;
      display: grid;
      place-items: center;
      min-height: 100vh;
    }}
    .slide {{
      display: none;
      width: min(860px, 92vw);
      min-height: 480px;
      background: {t['card']};
      border: 1px solid {t['border']};
      border-radius: 14px;
      padding: 48px 54px;
    }}
    .slide.active {{ display: block; }}
    h1 {{ margin-top: 0; font-size: 2.2rem; color: {t['accent']}; }}
    h2 {{ margin-top: 0; font-size: 1.6rem; }}
    li {{ margin: 10px 0; font-size: 1.15rem; }}
    code {{ background: {t['bg']}; padding: 2px 6px; border-radius: 5px; }}
    blockquote {{ border-left: 3px solid {t['accent']}; margin: 16px 0; padding: 6px 16px; color: {t['muted']}; }}
    .hud {{ position: fixed; bottom: 18px; right: 24px; color: {t['muted']}; font-size: 0.9rem; }}
    @media print {{ .slide {{ display: block; page-break-after: always; border: none; }} .hud {{ display: none; }} }}
    """
