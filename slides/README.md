# Presentación

**Presentan:** Cristóbal Moraga y Karime Jarufe · 31 slides · ~25 min de exposición + ~10 min de demo en vivo.

| Formato | Archivo | Uso |
|---|---|---|
| **PDF** | [`presentacion.pdf`](presentacion.pdf) | Respaldo para imprimir o enviar |
| **HTML offline** | [`presentacion.html`](presentacion.html) | Presentar sin internet: `→` / `←` avanzar, `N` notas del orador, `F` pantalla completa |
| **Fuentes** | [`deck/`](deck/) | Una slide por archivo (`deck/slides/*.html`) + estilos compartidos (`deck/deck.css`) |
| **Guion del orador** | [`../docs/09_guion_presentacion.md`](../docs/09_guion_presentacion.md) | Qué decir en cada slide y quién la presenta (generado desde las notas) |
| **Preguntas frecuentes** | [`../docs/10_preguntas_frecuentes.md`](../docs/10_preguntas_frecuentes.md) | Preparación para la ronda de preguntas |

También existe una versión interactiva publicada como Artifact de Claude (editable en el navegador y exportable a PPTX o PDF). El enlace es privado hasta que su dueño lo comparta.

## Regenerar

```powershell
uv run python scripts/reproducir.py
```

```powershell
uv run python scripts/build_slides.py --pdf
```

El primero regenera las figuras; el segundo arma el HTML, el PDF (con Chrome o Edge) y el guion. Para cambiar una slide, edita su archivo en `deck/slides/` y vuelve a ejecutar el segundo comando.

## Estructura y reparto

| Bloque | Slides | Presenta |
|---|---|---|
| Apertura | 1–3 | Cristóbal |
| 01 · Fundamentos (libro §2–5) | 4–9 | Karime |
| 02 · Modelos QML | 10–16 | Cristóbal |
| 03 · Comparación + 04 · Aplicaciones | 17–21 | Karime |
| 05 · Demo en vivo (4 actos) | 22–27 | Actos 1 y 3: Karime · Actos 2 y 4: Cristóbal |
| 06 · Cierre | 28–31 | Ambos |

## Enlaces del Acto 1 (Quirk, no requiere cuenta)

En Quirk la compuerta `Y^t` rota con el tiempo t: hace de "dato x" que se mueve solo.

- **L = 1:** <https://algassert.com/quirk#circuit=%7B%22cols%22%3A%5B%5B%22Y%5Et%22%5D%2C%5B%22Z%5E%C2%BD%22%5D%2C%5B%22Bloch%22%5D%2C%5B%22Chance%22%5D%5D%7D>
- **L = 3:** <https://algassert.com/quirk#circuit=%7B%22cols%22%3A%5B%5B%22Y%5Et%22%5D%2C%5B%22X%5E%C2%BD%22%5D%2C%5B%22Y%5Et%22%5D%2C%5B%22X%5E%C2%BD%22%5D%2C%5B%22Y%5Et%22%5D%2C%5B%22Bloch%22%5D%2C%5B%22Chance%22%5D%5D%7D>

Alternativa oficial: [IBM Quantum Composer](https://quantum.cloud.ibm.com/composer) (requiere cuenta).

## Tras correr el Acto 4 en una QPU real

En `scripts/build_slides.py` (diccionario `BLOBS`), cambia `acto4_grilla_10x10_fake` por `acto4_grilla_10x10_qpu` y vuelve a ejecutar el script. En la versión interactiva, reemplaza la imagen de la slide 26 desde el editor. Actualiza también la respuesta correspondiente en `docs/10_preguntas_frecuentes.md`.
