"""Renders images/*.png. Needs: pip install playwright && playwright install chromium"""
import html, json, pathlib
from playwright.sync_api import sync_playwright

root = pathlib.Path(__file__).resolve().parent.parent
pal = json.loads((root / 'src/palette.json').read_text())
NAMES = [('bg','Background'),('fg','Text'),('comment','Comment'),('red','Red'),('orange','Orange'),
         ('yellow','Yellow'),('green','Green'),('blue','Teal'),('ice','Ice'),('purple','Mauve')]

def palette_page():
    rows = ''
    for kind, p in pal.items():
        cells = ''.join(f'<div><i style="background:{p[k]}"></i><b>{n}</b><span>{p[k]}</span></div>' for k, n in NAMES)
        rows += f'<section style="background:{p["bg"]};color:{p["fg"]}"><h2>Predawn Ember {kind.title()}</h2><main>{cells}</main></section>'
    return f'''<style>body{{margin:0;width:1200px;font:14px monospace}}section{{padding:24px}}h2{{margin:0 0 16px}}
main{{display:grid;grid-template-columns:repeat(10,1fr);gap:10px}}i{{display:block;height:80px;border-radius:8px;border:1px solid #8886}}
b,span{{display:block;margin-top:6px}}</style>{rows}'''

def preview_page(p):
    s = lambda key, text, it=False: f'<span style="color:{p[key]}{";font-style:italic" if it else ""}">{html.escape(text)}</span>'
    k = lambda t: s('orange', t)
    lines = [
        s('comment', '// Sunrise over the terminal', True),
        f'{k("import")} {{ readFile }} {k("from")} {s("green", chr(39)+"node:fs/promises"+chr(39))};', '',
        f'{k("interface")} {s("blue","Theme")} {{', f'  {s("ice","name")}: {s("blue","string")};',
        f'  {s("ice","contrast")}: {s("blue","number")};', '}', '',
        f'{k("export async function")} {s("yellow","loadTheme")}({s("ice","path",True)}: {s("blue","string")}) {{',
        f'  {k("const")} raw = {k("await")} {s("yellow","readFile")}({s("ice","path",True)}, {s("green",chr(39)+"utf8"+chr(39))});',
        f'  {k("if")} (raw.length === {s("purple","0")}) {k("return")} {s("purple","null")};',
        f'  {k("return")} {s("blue","JSON")}.{s("yellow","parse")}(raw) {k("as")} {s("blue","Theme")};', '}']
    code = ''.join(f'<div><em>{i:>2}</em>{l or " "}</div>' for i, l in enumerate(lines, 1))
    return f'''<style>body{{margin:0;width:1200px;background:{p["bg"]};color:{p["fg"]};font:600 20px/1.7 'Source Code Pro',monospace}}
header{{background:{p["side"]};border-bottom:1px solid {p["border"]}}}header b{{display:inline-block;padding:10px 24px;background:{p["bg"]};border-top:2px solid {p["orange"]}}}
pre{{margin:0;padding:20px 0;font:inherit}}em{{display:inline-block;width:64px;margin-right:20px;text-align:right;font-style:normal;color:{p["faint"]}}}</style>
<header><b>theme.ts</b></header><pre>{code}</pre>'''

with sync_playwright() as pw:
    browser = pw.chromium.launch()
    def shot(content, name, width=1200, height=100, **kw):
        page = browser.new_page(viewport={'width': width, 'height': height})
        page.set_content(content)
        page.screenshot(path=str(root / 'images' / name), full_page=True, **kw)
        page.close()
    shot(f'<style>body{{margin:0}}svg{{display:block}}</style>{(root/"assets/icon.svg").read_text()}', 'icon.png', 256, 256, omit_background=True)
    shot(palette_page(), 'palette.png')
    for kind in pal: shot(preview_page(pal[kind]), f'preview-{kind}.png')
    browser.close()
