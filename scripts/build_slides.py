"""Construye la presentación offline a partir de slides/deck/.

    uv run python scripts/build_slides.py          # HTML + guion del orador
    uv run python scripts/build_slides.py --pdf    # + PDF con Chrome/Edge headless

Salidas:
  slides/presentacion.html       presentación offline (← → para avanzar, N = notas, F = pantalla completa)
  slides/presentacion.pdf        una página por slide (con --pdf)
  docs/09_guion_presentacion.md  guion del orador generado desde las notas de cada slide

Las fuentes del deck (slides/deck/) son las mismas de la versión interactiva publicada;
las figuras se leen desde results/figures/ (regenerarlas con scripts/reproducir.py).
"""

from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DECK = ROOT / "slides" / "deck"
OUT_HTML = ROOT / "slides" / "presentacion.html"
OUT_PDF = ROOT / "slides" / "presentacion.pdf"
OUT_GUION = ROOT / "docs" / "09_guion_presentacion.md"

# id de asset en la versión publicada → figura local
BLOBS = {
    "558cb97ce6d6c471bdce477929f2e546": "acto1_fourier",
    "aed236fa85d279c2022ab44cc299852c": "acto2_fronteras_moons",
    "01265d446d04e2c6641258dd459c7be6": "acto2_fronteras_circles",
    "c042e99d16862beddf4c8cba6a900b43": "acto2_entrenamiento_moons",
    "695f271cb0e295b51e29a83f1afc0357": "acto3_ruido",
    "ef898201b89913be2a750d62936cf7cb": "acto4_grilla_10x10_fake",
    "05273abafc674c9dae75fdff920222de": "barren_plateau",
    "ab5b27572620d8b6012d901147caa26e": "kernel_matrices",
    "53e708da1c81dda6ef9f72154bed54b2": "shots_accuracy",
    "7bfaf1e87a65a28be613122110644912": "circuito_reupload_L2",
}

BASE_CSS = """
* { margin: 0 }
html, body { background: #0B1222; }
body { font: 32px/1.2 sans-serif; }
body > section { width: 1920px; height: 1080px; overflow: hidden; box-sizing: border-box; position: relative; isolation: isolate; }
h1 { font-size: 96px; font-weight: 600 } h2 { font-size: 64px; font-weight: 600 } h3 { font-size: 44px; font-weight: 600 }
table { width: 100%; border-collapse: separate; border-spacing: 0; border: solid #0003; border-width: 2px 0 0 2px }
th, td { padding: .35em .6em; text-align: left; border: solid #0003; border-width: 0 2px 2px 0 }
.dark table, .dark th, .dark td { border-color: #fff3 }
x-shape, x-icon, x-embed, x-connector { display: block }
aside { display: none }
/* modo presentación */
body.present > section { position: absolute; left: 50%; top: 50%; transform-origin: center; display: none !important; }
body.present > section.on { display: flex !important; }
#notes { position: fixed; left: 0; right: 0; bottom: 0; max-height: 30vh; overflow: auto; background: #111c; color: #eee;
  font: 18px/1.4 system-ui, sans-serif; padding: 12px 20px; display: none; z-index: 10 }
#notes.on { display: block }
#hud { position: fixed; right: 12px; top: 8px; color: #8A97AE; font: 14px system-ui, sans-serif; z-index: 10 }
@media print {
  @page { size: 1920px 1080px; margin: 0 }
  html, body { background: none }
  body > section, body.present > section { display: flex !important; position: relative !important; transform: none !important; left: 0 !important; top: 0 !important; page-break-after: always; break-after: page }
  #notes, #hud { display: none !important }
  * { animation: none !important; transition: none !important }
}
"""

VIEWER_JS = """
const S=[...document.querySelectorAll('body > section')];let i=0;
const notes=document.getElementById('notes'),hud=document.getElementById('hud');
function fit(){const k=Math.min(innerWidth/1920,innerHeight/1080);S.forEach(s=>s.style.transform=`translate(-50%,-50%) scale(${k})`)}
function show(n){i=Math.max(0,Math.min(S.length-1,n));S.forEach((s,j)=>s.classList.toggle('on',j===i));
 const a=S[i].querySelector('aside');notes.textContent=a?a.textContent:'(sin notas)';hud.textContent=`${i+1} / ${S.length} · ← → · N notas · F pantalla completa`;
 history.replaceState(null,'','#'+(i+1))}
document.body.classList.add('present');fit();addEventListener('resize',fit);
addEventListener('keydown',e=>{if(['ArrowRight','PageDown',' '].includes(e.key))show(i+1);if(['ArrowLeft','PageUp'].includes(e.key))show(i-1);
 if(e.key==='n'||e.key==='N')notes.classList.toggle('on');if(e.key==='f'||e.key==='F')document.documentElement.requestFullscreen?.();
 if(e.key==='Home')show(0);if(e.key==='End')show(S.length-1)});
addEventListener('click',e=>{if(e.target.closest('#notes'))return;show(i+(e.clientX>innerWidth/2?1:-1))});
show((parseInt(location.hash.slice(1))||1)-1);
"""


def connector_to_svg(m: re.Match) -> str:
    """<x-connector> es propio del formato de slides; offline se dibuja como una línea SVG."""
    attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', m.group(1)))
    x1, y1, x2, y2 = (float(attrs[k]) for k in ("x1", "y1", "x2", "y2"))
    style = attrs.get("style", "")
    color = (re.search(r"color:\s*(#[0-9A-Fa-f]{3,8})", style) or [None, "#46536A"])[1]
    width = float((re.search(r"border-width:\s*(\d+)", style) or [None, "2"])[1])
    head = attrs.get("head", "end") != "none"
    pad = 6 * width
    left, top = min(x1, x2) - pad, min(y1, y2) - pad
    w, h = abs(x2 - x1) + 2 * pad, abs(y2 - y1) + 2 * pad
    marker = (f'<defs><marker id="h{id(m)}" orient="auto" markerWidth="4" markerHeight="4" refX="2" refY="2">'
              f'<path d="M0 0 L4 2 L0 4 Z" fill="{color}"/></marker></defs>') if head else ""
    end = f' marker-end="url(#h{id(m)})"' if head else ""
    return (f'<svg style="position:absolute; left:{left}px; top:{top}px" width="{w}" height="{h}">{marker}'
            f'<line x1="{x1 - left}" y1="{y1 - top}" x2="{x2 - left}" y2="{y2 - top}" stroke="{color}" '
            f'stroke-width="{width}" stroke-linecap="round"{end}/></svg>')


def load_deck():
    index = json.loads((DECK / "deck.json").read_text(encoding="utf-8"))
    css = (DECK / "deck.css").read_text(encoding="utf-8")
    slides = []
    for sid in index["order"]:
        s = (DECK / "slides" / f"{sid}.html").read_text(encoding="utf-8")
        for blob, name in BLOBS.items():
            s = s.replace(f"/_blob/{blob}", f"../results/figures/{name}.png")
        s = re.sub(r"<x-connector([^>]*)></x-connector>", connector_to_svg, s)
        slides.append((sid, s))
    return index, css, slides


def build_html(index, css, slides) -> None:
    links = "".join(f'<link rel="stylesheet" href="{f["href"]}">' for f in index["faces"].values() if "href" in f)
    body = "\n".join(s for _, s in slides)
    OUT_HTML.write_text(
        f"<!doctype html><html lang='es'><head><meta charset='utf-8'><title>{html.escape(index['title'])}</title>"
        f"{links}<style>{BASE_CSS}\n{css}</style></head><body>{body}"
        f"<div id='notes'></div><div id='hud'></div><script>{VIEWER_JS}</script></body></html>",
        encoding="utf-8",
    )


def build_guion(index, slides) -> None:
    lines = [
        "# 09 · Guion de la presentación",
        "",
        "Generado automáticamente desde las notas del orador de cada slide (`scripts/build_slides.py`).",
        "Para cambiar el guion, editar el `<aside>` de la slide en `slides/deck/slides/` y volver a ejecutar el script.",
        "",
        "| # | Slide | Presenta |",
        "|---|---|---|",
    ]
    detail = []
    for n, (sid, s) in enumerate(slides, 1):
        title = re.search(r"<h[12][^>]*>(.*?)</h[12]>", s, re.S)
        title = re.sub(r"<[^>]+>", "", title.group(1)).strip() if title else sid
        who = re.search(r"Presentan?: ([^<]+)</p>", s)
        note = re.search(r"<aside>(.*?)</aside>", s, re.S)
        note = html.unescape(note.group(1).strip()) if note else ""
        first = re.match(r"(Cristóbal|Karime|Ambos)", note)
        who = who.group(1).strip() if who else (first.group(1) if first else "—")
        lines.append(f"| {n} | {html.unescape(title)} | {html.unescape(who)} |")
        detail += [f"## {n}. {html.unescape(title)}", f"*Presenta: {html.unescape(who)}*", "", note, ""]
    OUT_GUION.write_text("\n".join(lines + [""] + detail), encoding="utf-8")


def find_browser() -> str | None:
    for c in (r"C:\Program Files\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
              r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
              "google-chrome", "chromium", "chromium-browser", "microsoft-edge"):
        if Path(c).exists() or shutil.which(c):
            return c
    return None


def build_pdf() -> None:
    browser = find_browser()
    if not browser:
        print("  (sin Chrome/Edge: se omite el PDF; se puede imprimir presentacion.html a PDF desde el navegador)")
        return
    subprocess.run([browser, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                    "--virtual-time-budget=8000", f"--print-to-pdf={OUT_PDF}", OUT_HTML.as_uri()],
                   check=True, capture_output=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", action="store_true")
    args = ap.parse_args()
    index, css, slides = load_deck()
    build_html(index, css, slides)
    build_guion(index, slides)
    print(f"✓ {OUT_HTML.relative_to(ROOT)} ({len(slides)} slides)")
    print(f"✓ {OUT_GUION.relative_to(ROOT)}")
    if args.pdf:
        build_pdf()
        if OUT_PDF.exists():
            print(f"✓ {OUT_PDF.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
