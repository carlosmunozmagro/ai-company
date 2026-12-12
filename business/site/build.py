#!/usr/bin/env python3
"""Build the static site: business/site/src/*.md -> business/site/public/*.html

Run:  python3 business/site/build.py
Output folder `public/` is what the host serves (no build step needed on the host).
Front matter per page: title, description, updated (YYYY-MM-DD). Every .md except
sobre.md is listed as a guide on the home page.
A page with `draft: true` in its front matter is NOT built (so it can sit on main unpublished
until Carlos approves it). Remove the line to publish it.
"""
import html
import pathlib
import re
import shutil

import markdown

SITE_NAME = "Vende sin líos"
SITE_URL = "https://vendesinlios.carlosmunozmagro.workers.dev"  # change if the host/name changes (e.g. after renaming the workers.dev subdomain)
ROOT = pathlib.Path(__file__).parent
SRC, OUT = ROOT / "src", ROOT / "public"
DISCLAIMER = ("Información general, no asesoramiento fiscal ni legal. "
              "Comprueba tu caso con la Agencia Tributaria, la Seguridad Social o un gestor.")
MONTHS = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
          "septiembre", "octubre", "noviembre", "diciembre"]


def fecha(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} de {MONTHS[int(m) - 1]} de {y}"


def parse(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    meta = dict(line.split(": ", 1) for line in m.group(1).splitlines())
    body = markdown.markdown(m.group(2), extensions=["extra", "sane_lists"])
    # external links open in a new tab and don't pass referrer
    body = re.sub(r'<a href="(https?://[^"]+)"',
                  r'<a href="\1" target="_blank" rel="noopener noreferrer"', body)
    return meta, body


def page(title, description, body, slug, updated=None):
    full_title = title if slug == "index" else f"{title} · {SITE_NAME}"
    canonical = f"{SITE_URL}/" if slug == "index" else f"{SITE_URL}/{slug}"
    stamp = f'<p class="updated">Actualizado el {fecha(updated)}</p>' if updated else ""
    h1 = "" if slug == "index" else f"<h1>{html.escape(title)}</h1>"
    note = "" if slug == "index" else f'<p class="disclaimer">{DISCLAIMER}</p>'
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full_title)}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="canonical" href="{canonical}">
<link rel="stylesheet" href="/style.css">
</head>
<body>
<header class="top"><a href="/" class="brand">{SITE_NAME}</a><a href="/sobre">Sobre esta web</a></header>
<main>
{h1}
{stamp}
{note}
{body}
</main>
<footer>{SITE_NAME} · guías para vender por internet en España, con fuentes oficiales.<br>{DISCLAIMER}</footer>
</body>
</html>
"""


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    shutil.copy(ROOT / "style.css", OUT / "style.css")
    guides, slugs = [], ["index"]
    for path in sorted(SRC.glob("*.md")):
        meta, body = parse(path)
        if meta.get("draft", "").strip().lower() == "true":
            print(f"skipped draft {path.name}")
            continue
        slug = path.stem
        (OUT / f"{slug}.html").write_text(
            page(meta["title"], meta["description"], body, slug, meta.get("updated")),
            encoding="utf-8")
        slugs.append(slug)
        if slug != "sobre":
            guides.append((slug, meta))

    items = "\n".join(
        f'<li><a href="/{s}"><strong>{html.escape(m["title"])}</strong></a>'
        f'<span>{html.escape(m["description"])}</span></li>' for s, m in guides)
    home = f"""<h1>Vender por internet en España, sin líos</h1>
<p class="lead">Guías cortas y claras para quien vende en Etsy, Wallapop o Vinted, crea contenido o vende productos digitales. Cada dato lleva su fuente oficial.</p>
<h2>Guías</h2>
<ul class="guides">
{items}
</ul>"""
    (OUT / "index.html").write_text(
        page(SITE_NAME, "Guías claras, con fuentes oficiales, para vender por internet en España: "
             "autónomos, Hacienda, DAC7 e IVA.", home, "index"), encoding="utf-8")

    (OUT / "404.html").write_text(page("Página no encontrada", "Página no encontrada",
                                       '<p>Esta página no existe. <a href="/">Volver al inicio</a>.</p>',
                                       "404"), encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
    urls = "\n".join(f"  <url><loc>{SITE_URL}/{'' if s == 'index' else s}</loc></url>" for s in slugs)
    (OUT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')
    # Cloudflare Worker config inside public/ too, in case the Worker's root directory is set to
    # business/site/public. .assetsignore keeps these two files from being served.
    (OUT / "wrangler.jsonc").write_text(WRANGLER_PUBLIC)
    (OUT / ".assetsignore").write_text("wrangler.jsonc\n.assetsignore\n.wrangler\n")
    print(f"built {len(slugs)} pages into {OUT}")


WRANGLER_PUBLIC = """{
  "name": "vendesinlios",
  "compatibility_date": "2025-09-01",
  "workers_dev": true,
  "preview_urls": false,
  "assets": { "directory": ".", "not_found_handling": "404-page" }
}
"""


if __name__ == "__main__":
    main()
