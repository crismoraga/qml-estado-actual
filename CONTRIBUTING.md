# Cómo trabajamos

## Flujo

1. Cada tarea es un **issue** (milestones S1–S4). Antes de empezar, asígnatelo.
2. Una rama por issue: `git switch -c 12-notebook-kernel` (número del issue + nombre corto).
3. Commits pequeños y en español: `notebook 03: frontera de decisión del QSVC`.
4. Abre un **Pull Request** hacia `main` con `Closes #12` en la descripción. El otro integrante revisa y aprueba.
5. Nunca hagas push directo a `main` (salvo cambios triviales de docs acordados).

## Notebooks

- `nbstripout` está instalado como filtro de git: **los outputs no se suben**. Así se evitan los conflictos de merge.
- Lógica reutilizable → `src/qml_demo/`; los notebooks solo la llaman y grafican.
- Las figuras que van a las slides se guardan en `results/figures/` (esas sí se suben).

## Código

- `uv run pytest` en verde antes de abrir un PR.
- Si agregas una dependencia: `uv add paquete` (se actualizan `pyproject.toml` y `uv.lock`; súbelos).
- Si derivaste algo a mano (p. ej. ⟨Z⟩ = cos x), escribe un test que lo compruebe.

## QPU de IBM

- Presupuesto común: **≤ 5 min** de los 10 del Open Plan. Avisa en el issue antes de lanzar un job real.
- Todo job real se guarda con `save_job(...)` en `results/qpu_jobs/` y se sube.
- Nunca subas tokens: `.env` está en `.gitignore`.

## Documentos

- Cita el libro con sección y página: `(§4.3, p. 53)`.
- Lo que no está en el libro se cita a un paper de [`docs/referencias.md`](docs/referencias.md).
- Las afirmaciones sobre la industria necesitan una fuente primaria (ver [`docs/06_aplicaciones.md`](docs/06_aplicaciones.md)).
