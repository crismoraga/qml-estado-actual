# 08 · Cronograma (4 semanas) y reparto

## Estado actual

✅ **Hecho:** documentos, código, tests y CI, los 7 notebooks, figuras reproducibles, aplicaciones verificadas, presentación de 31 slides (PDF, HTML offline e interactiva) con guion por presentador, preguntas frecuentes e informe.
⏳ **Pendiente (requiere personas o una cuenta):** crear la cuenta IBM y correr el Acto 4 en una QPU real (`scripts/reproducir.py --qpu`), invitar al compañero, repartir los bloques de la exposición y hacer dos ensayos cronometrados.

El plan de abajo queda como guía para estudiar y ensayar: cada integrante debe poder explicar cualquier slide.

**A** = Karime Jarufe (fundamentos, comparación, aplicaciones) · **B** = Cristóbal Moraga (modelos, código, demo e IBM). Ambos revisan el trabajo del otro vía Pull Request. Cada tarea tiene su issue en GitHub (milestones S1–S4).

## Semana 1 — Fundamentos y entorno

| Tarea | Quién | Entregable |
|---|---|---|
| Leer §2.2–2.5, §3.1–3.2, §4.3, §5.1–5.4 y completar el mapa del libro | A | `docs/02_mapa_libro.md` revisado |
| Redactar los bloques 1–2 del outline en formato slide | A | borrador en `slides/` |
| Entorno: `uv sync`, tests en verde, cuenta IBM creada | A + B | ambos corren `00_smoke_test` |
| Completar `models.py` (predicción + costo) y tests | B | `uv run pytest` verde |
| Acto 1: circuitos en Quirk/Composer (L = 1, 3) | B | enlaces en `slides/` |

## Semana 2 — Modelos y Acto 2

| Tarea | Quién | Entregable |
|---|---|---|
| Fichas de modelos y diagrama del lazo híbrido | A | `docs/03_modelos_qml.md` final |
| Tabla clásico vs cuántico + ventajas/desventajas | A | `docs/04`, `docs/05` final |
| Notebook 02: VQC (L = 1, 3, 5) vs clásicos en *two moons* | B | figuras en `results/figures/` |
| Notebook 03: QSVC con kernel cuántico | B | figura + accuracy |

## Semana 3 — Ruido, QPU y aplicaciones

| Tarea | Quién | Entregable |
|---|---|---|
| Verificar aplicaciones reales con fuentes primarias | A | `docs/06_aplicaciones.md` con ✅ |
| Notebook 04: fake backend + ejecución real en QPU (job grande) | B | `results/qpu_jobs/*.json` |
| (Opcional) Gráfico de barren plateau | B | `results/figures/barren_plateau.png` |

## Semana 4 — Presentación y ensayo

| Tarea | Quién | Entregable |
|---|---|---|
| Slides finales (HTML/PDF + versión interactiva) | A | `slides/deck/` → `scripts/build_slides.py --pdf` |
| Notebook 99 de demo limpio, con los 4 actos | B | `notebooks/99_demo_en_vivo.ipynb` |
| 2 ensayos completos cronometrados + plan B sin internet | A + B | checklist de `docs/07` marcado |

## Presupuesto de QPU (Open Plan: 10 min / 28 días)

| Uso | Estimado |
|---|---|
| Prueba de conexión (1 circuito) | < 10 s |
| Job grande Acto 4 (≈ 100 circuitos de 1 qubit) | ~1–2 min |
| Job en vivo (≈ 16 circuitos) | < 30 s |
| Reserva para repetir | ~3 min |
| **Total** | **≤ 5 min** |
