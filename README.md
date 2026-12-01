# QML hoy: Machine Learning cuántico, de la teoría a una QPU real

Proyecto del curso de Computación Cuántica (base teórica: Rieffel & Polak, *Quantum Computing: A Gentle Introduction*, 2011).

**Objetivo:** explicar qué modelos de Machine Learning cuántico existen hoy, cómo funcionan, en qué principios del libro se apoyan, en qué se diferencian de los clásicos, sus ventajas y desventajas y sus aplicaciones reales, y cerrar con una **demo en vivo** en Qiskit e IBM Quantum.

> Postura: no buscamos "demostrar ventaja cuántica". Mostramos honestamente qué puede y qué no puede hacer el QML actual.

## Mapa del repositorio

| Carpeta | Contenido |
|---|---|
| [`docs/`](docs/) | Outline, glosario, mapa del libro, fichas de modelos, comparativas, aplicaciones, guion de la demo, cronograma, referencias |
| [`src/qml_demo/`](src/qml_demo/) | Código: circuitos, modelos (VQC y kernel), baselines clásicos, gráficos, ejecución en IBM |
| [`notebooks/`](notebooks/) | `00` smoke test · `01` intuición · `02` VQC vs clásico · `03` kernel · `04` ruido + QPU · `99` demo en vivo |
| [`results/`](results/) | Figuras, pesos entrenados (`.npz`) y jobs de la QPU (`.json`) |
| [`slides/`](slides/) | Presentación (Marp) |
| [`tests/`](tests/) | Tests que comprueban predicciones derivadas a mano |

**Empezar a leer por:** [`docs/00_outline.md`](docs/00_outline.md) → [`docs/07_guion_demo.md`](docs/07_guion_demo.md) → [`docs/08_cronograma.md`](docs/08_cronograma.md).

## Instalación (Windows, macOS o Linux)

Requisito: [uv](https://docs.astral.sh/uv/) (gestor de Python). Python 3.12 se instala solo.

```powershell
git clone https://github.com/crismoraga/qml-estado-actual.git
cd qml-estado-actual
uv sync
uv run nbstripout --install   # limpia los outputs de los notebooks al hacer commit
uv run pytest                 # deben pasar todos los tests
```

Abrir los notebooks (o seleccionar el `.venv` del proyecto como kernel en VS Code):

```powershell
uv run jupyter lab
```

## IBM Quantum (para el Acto 4)

1. Crear una cuenta en [quantum.cloud.ibm.com](https://quantum.cloud.ibm.com) (Open Plan: 10 min de QPU cada 28 días).
2. Copiar la API key y guardarla **una vez** en tu máquina:
   ```powershell
   uv run python -c "from qiskit_ibm_runtime import QiskitRuntimeService as S; S.save_account(channel='ibm_quantum_platform', token='TU_API_KEY', set_as_default=True)"
   ```
   Alternativa: copiar `.env.example` a `.env` y rellenar `IBM_QUANTUM_TOKEN`. **`.env` nunca se sube a git.**
3. Probar la conexión: `uv run python -m qml_demo.ibm --check`

**Regla:** nunca se entrena en la QPU. Solo se envían circuitos finales con θ* congelado (ver [`docs/07_guion_demo.md`](docs/07_guion_demo.md)).

## Estado

- [x] Andamiaje, documentos en borrador, entorno, tests
- [ ] `models.py`: implementar `expectation_to_proba` y `binary_loss` (decisión de diseño del equipo)
- [ ] Notebooks 02–04 y 99 (ver issues por semana)
- [ ] Aplicaciones verificadas con fuentes
- [ ] Slides y ensayo de la demo

## Equipo

Ver el reparto en [`docs/08_cronograma.md`](docs/08_cronograma.md) y las reglas de trabajo en [`CONTRIBUTING.md`](CONTRIBUTING.md).
