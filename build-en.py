#!/usr/bin/env python3
"""
Genera /en/index.html a partir de index.html (español).

Convenciones en index.html:
  data-en="..."         -> sustituye el contenido del elemento (admite HTML escapado)
  data-en-ATRIBUTO="..."-> sustituye ese atributo (alt, placeholder, content, href, aria-label…)
  data-only="es"        -> el elemento se elimina en la versión inglesa
  <template data-only="en"> -> su contenido se activa solo en la versión inglesa

Uso:  python3 build-en.py      (requiere: pip install beautifulsoup4)
"""
import re
from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent
SRC, OUT = ROOT / "index.html", ROOT / "en" / "index.html"
PATH_ATTRS = ("src", "href", "srcset", "imagesrcset", "data-src", "data-srcset", "data-full")
SKIP = re.compile(r"^(https?:|//|/|#|mailto:|tel:|data:|javascript:)")


def prefix(value, attr):
    if attr.endswith("srcset"):
        parts = []
        for item in value.split(","):
            item = item.strip()
            url, *rest = item.split(" ", 1)
            parts.append(" ".join([url if SKIP.match(url) else "../" + url] + rest))
        return ", ".join(parts)
    return value if SKIP.match(value) else "../" + value


html = SRC.read_text(encoding="utf-8")
html = re.sub(r"<!--.*?-->\s*", "", html, count=1, flags=re.S)  # quita el comentario de cabecera
html = re.sub(r"url\((?!['\"]?(?:https?:|data:|/))(['\"]?)", r"url(\1../", html)  # url() del CSS
soup = BeautifulSoup(html, "html.parser")

# 1) Rutas relativas -> ../
for el in soup.find_all(True):
    for a in PATH_ATTRS:
        if el.has_attr(a):
            el[a] = prefix(el[a], a)

# 2) Bloques solo-ES / solo-EN
for el in soup.select('[data-only="es"]'):
    el.decompose()
for tpl in soup.select('template[data-only="en"]'):
    tpl.unwrap()

# 3) Traducciones
for el in soup.find_all(True):
    for attr in list(el.attrs):
        if attr.startswith("data-en-"):
            el[attr[len("data-en-"):]] = el[attr]
            del el[attr]
    if el.has_attr("data-en"):
        new = el["data-en"]
        del el["data-en"]
        el.clear()
        el.append(BeautifulSoup(new, "html.parser"))

OUT.parent.mkdir(exist_ok=True)
OUT.write_text(str(soup), encoding="utf-8")
print(f"OK -> {OUT.relative_to(ROOT)}")
