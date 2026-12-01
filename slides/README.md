# Slides

- **Fuente:** [`presentacion.md`](presentacion.md) ([Marp](https://marp.app/): markdown versionable en git).
- **PDF listo:** [`presentacion.pdf`](presentacion.pdf).
- **Editar:** VS Code con la extensión *Marp for VS Code* (vista previa en vivo).
- **Regenerar PDF / PPTX:**
  ```powershell
  npx --yes @marp-team/marp-cli@latest slides/presentacion.md --pdf --allow-local-files -o slides/presentacion.pdf
  npx --yes @marp-team/marp-cli@latest slides/presentacion.md --pptx --allow-local-files -o slides/presentacion.pptx
  ```
- Las figuras se leen desde `../results/figures/` (regenerarlas con `uv run python scripts/reproducir.py`).
- Tras correr el Acto 4 en una QPU real, en la slide 17 reemplazar `acto4_grilla_10x10_fake.png` por `acto4_grilla_10x10_qpu.png`.

## Enlaces del Acto 1 (Quirk, no requiere cuenta)

En Quirk la compuerta `Y^t` rota con el tiempo t: hace de "dato x" que se mueve solo. Se ven la esfera de Bloch y la probabilidad de medir 1.

- **L = 1** (el dato entra una vez): <https://algassert.com/quirk#circuit=%7B%22cols%22%3A%5B%5B%22Y%5Et%22%5D%2C%5B%22Z%5E%C2%BD%22%5D%2C%5B%22Bloch%22%5D%2C%5B%22Chance%22%5D%5D%7D>
- **L = 3** (el dato entra 3 veces, con rotaciones fijas entre medio): <https://algassert.com/quirk#circuit=%7B%22cols%22%3A%5B%5B%22Y%5Et%22%5D%2C%5B%22X%5E%C2%BD%22%5D%2C%5B%22Y%5Et%22%5D%2C%5B%22X%5E%C2%BD%22%5D%2C%5B%22Y%5Et%22%5D%2C%5B%22Bloch%22%5D%2C%5B%22Chance%22%5D%5D%7D>

Qué mostrar: con L = 1 la probabilidad sube y baja **una** vez por ciclo; con L = 3 oscila más rápido y con más formas (más frecuencias). Es el Acto 1 del guion.

**Alternativa oficial:** [IBM Quantum Composer](https://quantum.cloud.ibm.com/composer) (requiere cuenta IBM): arrastrar `RY`, `RZ` y ver la esfera de Bloch ("Q-sphere / Bloch").
