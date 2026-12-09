# AI Aware media

Public image hosting for AI Aware posts (Buffer pulls images from raw.githubusercontent.com).

- `YYYY-MM-DD-week/` : one folder per week of posts, 1080x1350 PNG slides.
- `tools/carousel_template.py` : brand template. Navy #14213D, coral #FF6B5B, cream #F7F3EC, DM Sans.
  Edit the `C` dict (one entry per carousel, list of (theme, inner HTML) slides), run with Python Playwright, output goes to `out/`.
