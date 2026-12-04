#!/usr/bin/env python3
"""Copy icons/<name>.png into style.css's .icon-<name> rules, so icons draw with the first frame.

Run after editing an icon: python3 tools/inline-icons.py (then raise style.css's ?v=)."""
import base64
import pathlib
import re
import sys

root = pathlib.Path(__file__).resolve().parent.parent
css_path = root / "style.css"
css = css_path.read_text()


def inline(match):
    name = match.group(1)
    data = base64.b64encode((root / "icons" / f"{name}.png").read_bytes()).decode()
    return f'.icon-{name} {{ background-image: url("data:image/png;base64,{data}"); }}'


new, count = re.subn(r'\.icon-([a-z-]+) \{ background-image: url\("data:image/png;base64,[A-Za-z0-9+/=]*"\); \}', inline, css)
if not count:
    sys.exit("no .icon-<name> rules found in style.css")
if new != css:
    css_path.write_text(new)
print(f"{count} icons {'updated' if new != css else 'already current'}")
