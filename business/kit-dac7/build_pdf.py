"""Build the Kit DAC7 PDF from guia-kit-dac7.md.  Run: python3 business/kit-dac7/build_pdf.py"""
import pathlib
import re

import markdown
from playwright.sync_api import sync_playwright

HERE = pathlib.Path(__file__).parent
SRC, OUT = HERE / "guia-kit-dac7.md", HERE / "out"

CSS = """
@page { size: A4; margin: 18mm 18mm 20mm 18mm; }
body { font-family: 'DejaVu Sans', Arial, sans-serif; font-size: 10.5pt; line-height: 1.5; color: #1d2a2e; }
.cover { height: 250mm; display: flex; flex-direction: column; justify-content: center; page-break-after: always; }
.brand { color: #1f4e5a; font-weight: bold; letter-spacing: .08em; text-transform: uppercase; font-size: 10pt; }
.cover h1 { font-size: 26pt; line-height: 1.15; margin: 8mm 0 5mm; color: #1f4e5a; }
.cover .sub { font-size: 13pt; color: #44585e; }
.cover .ver { margin-top: 18mm; font-size: 9pt; color: #6b7b80; }
h2 { color: #1f4e5a; font-size: 14pt; margin: 9mm 0 3mm; border-bottom: 2px solid #d9e6e8; padding-bottom: 1.5mm; page-break-after: avoid; }
table { border-collapse: collapse; width: 100%; margin: 3mm 0; font-size: 10pt; page-break-inside: avoid; }
th, td { border: 1px solid #c9d6d9; padding: 2mm 3mm; text-align: left; }
th { background: #1f4e5a; color: #fff; }
li { margin: 1mm 0; }
strong { color: #10343c; }
em { color: #555; }
"""


def main():
    text = SRC.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    meta = dict(line.split(": ", 1) for line in m.group(1).splitlines())
    body = markdown.markdown(m.group(2), extensions=["tables"])
    title = meta["title"].split(" · ", 1)[1]
    doc = f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<section class="cover"><div class="brand">Vende sin líos · Kit DAC7</div><h1>{title}</h1>
<div class="sub">{meta['subtitle']}</div><div class="ver">{meta['version']} · No es asesoramiento fiscal</div></section>
{body}</body></html>"""
    OUT.mkdir(exist_ok=True)
    (OUT / "kit-dac7.html").write_text(doc, encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        pg.set_content(doc, wait_until="load")
        pg.pdf(path=str(OUT / "Kit-DAC7-Vende-sin-lios.pdf"), format="A4", print_background=True,
               display_header_footer=True, header_template="<span></span>",
               footer_template='<div style="font-size:8px;color:#888;width:100%;text-align:center">'
                               'Vende sin líos · Kit DAC7 · <span class="pageNumber"></span>/<span class="totalPages"></span></div>',
               margin={"top": "18mm", "bottom": "20mm", "left": "18mm", "right": "18mm"})
        b.close()
    print("built", OUT / "Kit-DAC7-Vende-sin-lios.pdf")


if __name__ == "__main__":
    main()
