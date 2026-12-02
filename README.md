# QML hoy: Machine Learning cuántico, de la teoría a hardware IBM

[![CI](https://github.com/crismoraga/qml-estado-actual/actions/workflows/ci.yml/badge.svg)](https://github.com/crismoraga/qml-estado-actual/actions/workflows/ci.yml)

Proyecto del curso de Computación Cuántica · **Cristóbal Moraga y Karime Jarufe** · base teórica: Rieffel & Polak, *Quantum Computing: A Gentle Introduction* (2011).

Explicamos **qué modelos de Machine Learning cuántico existen hoy, cómo funcionan, en qué principios del libro se apoyan, en qué se diferencian de los clásicos, sus ventajas y desventajas y sus aplicaciones reales**, y lo demostramos en vivo con Qiskit e IBM Quantum.

> Postura: no "vendemos" ventaja cuántica. Mostramos con datos qué puede y qué no puede hacer el QML actual.

## Resultados en una mirada

| | *two moons* (accuracy en test) | Parámetros |
|---|---|---|
| Regresión logística | 0.93 | 3 |
| SVM (RBF) | 0.98 | — |
| MLP (16-16) | 1.00 | 337 |
| **VQC 1 qubit, L = 1 / 3 / 5** | **0.78 / 0.95 / 1.00** | 6 / 12 / 18 |
| QSVC (kernel cuántico) | 0.93 | — |

- La salida del VQC es una serie de Fourier: la frecuencia máxima es exactamente L.
- Con el ruido de un IBM Heron (FakeFez), el mapa de decisión coincide en un 99 % con el ideal.
- *Barren plateau*: la varianza del gradiente se divide por ~4 con cada qubit extra (costo global, circuito profundo).

![Acto 2](results/figures/acto2_fronteras_moons.png)

## Qué hay en el repositorio

| Entregable | Dónde |
|---|---|
| **Presentación** (31 slides) | [`slides/presentacion.pdf`](slides/presentacion.pdf) · [`slides/presentacion.html`](slides/presentacion.html) (offline, con notas) · fuentes en [`slides/deck/`](slides/deck/) |
| **Guion del orador** y **preguntas frecuentes** | [`docs/09_guion_presentacion.md`](docs/09_guion_presentacion.md) · [`docs/10_preguntas_frecuentes.md`](docs/10_preguntas_frecuentes.md) |
| **Informe escrito** | [`docs/informe.md`](docs/informe.md) |
| **Guion de la demo en vivo** (4 actos + plan B) | [`docs/07_guion_demo.md`](docs/07_guion_demo.md) |
| Outline con tiempos | [`docs/00_outline.md`](docs/00_outline.md) |
| Glosario · mapa concepto → libro | [`docs/01_glosario.md`](docs/01_glosario.md) · [`docs/02_mapa_libro.md`](docs/02_mapa_libro.md) |
| Fichas de modelos · clásico vs cuántico · ventajas/desventajas | [`docs/03`](docs/03_modelos_qml.md) · [`docs/04`](docs/04_clasico_vs_cuantico.md) · [`docs/05`](docs/05_ventajas_desventajas.md) |
| Aplicaciones reales verificadas | [`docs/06_aplicaciones.md`](docs/06_aplicaciones.md) |
| Cronograma y reparto | [`docs/08_cronograma.md`](docs/08_cronograma.md) |
| Código | [`src/qml_demo/`](src/qml_demo/) |
| Notebooks | [`notebooks/`](notebooks/): `00` entorno · `01` intuición · `02` VQC vs clásico · `03` kernel · `04` ruido y QPU · `05` barren plateau · **`99` demo en vivo** |
| Resultados | [`results/`](results/): figuras, pesos, jobs, `metrics.json` |

## Reproducir todo (≈ 2 min, sin cuenta IBM)

Requisito: [uv](https://docs.astral.sh/uv/getting-started/installation/). Python 3.12 se instala solo.

```powershell
git clone https://github.com/crismoraga/qml-estado-actual.git
cd qml-estado-actual
uv sync
uv run nbstripout --install
uv run pytest
uv run python scripts/reproducir.py
uv run python scripts/build_slides.py --pdf
```

Abrir los notebooks: `uv run jupyter lab` (o, en VS Code, elegir el kernel `.venv` del proyecto).

## IBM Quantum (opcional, para el Acto 4 en una QPU real)

Sin cuenta, todo funciona con `FakeFez`, una copia local del ruido de un procesador IBM Heron. Para usar hardware real:

1. Crear una cuenta gratuita (Open Plan: 10 min de QPU cada 28 días) en <https://quantum.cloud.ibm.com>.
2. Crear una **API key** y guardarla una vez:
   ```powershell
   uv run python -c "from qiskit_ibm_runtime import QiskitRuntimeService as S; S.save_account(channel='ibm_quantum_platform', token='TU_API_KEY', set_as_default=True)"
   ```
3. Probar: `uv run python -m qml_demo.ibm --check`
4. Ejecutar el Acto 4 real (≈ 1–2 min de QPU) con `uv run python scripts/reproducir.py --qpu`. Genera `results/qpu_jobs/acto4_grilla_10x10_qpu.json` y su figura. El notebook 99 la usa automáticamente.

**Regla de oro:** nunca se entrena en la QPU; solo se evalúan circuitos con θ* congelado.

## Colaborar

Ver [`CONTRIBUTING.md`](CONTRIBUTING.md): ramas por issue, PRs, outputs de los notebooks limpiados por `nbstripout`, presupuesto de QPU compartido.

Agregar a un compañero: *Settings → Collaborators → Add people*, o bien `gh api repos/crismoraga/qml-estado-actual/collaborators/USUARIO -X PUT`.
