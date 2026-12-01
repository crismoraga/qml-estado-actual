# 07 · Guion de la demo en vivo (~10 min)

**Regla de oro:** **nunca se entrena en la QPU.** Se entrena en el simulador; a la QPU solo van circuitos finales con θ* congelado. Todo lo que dependa de la nube tiene un **resultado pregrabado**.

Notebook de la presentación: `notebooks/99_demo_en_vivo.ipynb` (debe estar **ya ejecutado** antes de empezar).

---

## Acto 1 — Intuición en la esfera de Bloch (2 min) · QPU: 0

**Plataforma:** [IBM Quantum Composer](https://quantum.cloud.ibm.com/composer) (oficial) o [Quirk](https://algassert.com/quirk) (respaldo, funciona sin internet si se guarda la página).

1. Circuito de 1 qubit: `Ry(x)` → `Rz(θ₁) Ry(θ₂)`. Mostrar la esfera de Bloch y P(0).
2. Variar x: el punto recorre la esfera, P(0) sube y baja como un coseno (**1 frecuencia**).
3. Repetir el bloque 3 veces (L = 3): con el mismo recorrido de x, P(0) oscila más (**más frecuencias**).
4. Frase: *"Cada repetición de los datos le agrega una frecuencia al modelo; eso es el data re-uploading."*

Preparar antes: los enlaces de Quirk de L = 1 y L = 3 guardados en `slides/` (la URL de Quirk codifica el circuito).

## Acto 2 — Clásico vs cuántico (3 min) · QPU: 0

**Plataforma:** notebook (Qiskit `Statevector`, sin ruido).

1. Dataset *two moons* (escalado a [−π, π]).
2. Fronteras de decisión lado a lado: regresión logística | SVM-RBF | VQC L = 1 | VQC L = 3 | VQC L = 5 | QSVC.
3. Tabla de accuracy en test.
4. Mensaje: *"El modelo cuántico de 1 qubit aprende fronteras no lineales; la SVM clásica también, y más barata. No hay magia: hay otra familia de funciones."*

## Acto 3 — El ruido (1.5 min) · QPU: 0

**Plataforma:** `AerSimulator.from_backend(FakeBackend)` (copia del ruido de un chip IBM real, sin cuenta).

1. El mismo θ* evaluado con ruido realista y 1024 shots.
2. Accuracy ideal vs con ruido; frontera "borrosa".
3. Mensaje: *"Esto es la decoherencia del capítulo 10 en acción."*

## Acto 4 — QPU real de IBM (3 min) · QPU: ~1–2 min (pregrabado) + segundos (en vivo)

**Plataforma:** IBM Quantum Platform, `SamplerV2`, Open Plan.

1. **Pregrabado (días antes):** grilla de ≈ 100 puntos (10×10) evaluada en la QPU → `results/qpu_jobs/<job_id>.json`. Se muestra el mapa de decisión medido vs simulado.
2. **En vivo:** enviar un job pequeño (≈ 16 puntos de test, 1 qubit, 0 compuertas de 2 qubits, 1024 shots). Mostrar la transpilación, el envío, la cola y el resultado.
3. Si la cola tarda: seguir con el job pregrabado y volver al final.
4. Mensaje: *"Esto corrió en un procesador cuántico real."*

## Extra opcional — Barren plateau (1 min) · QPU: 0

Gráfico precalculado: Var[∂C/∂θ] vs n (2…8 qubits), escala log, costo global vs local. Mensaje: *"Mientras más grande el circuito, más plano el paisaje: por eso nadie entrena VQCs de 100 qubits."*

---

## Checklist previo (día anterior)

- [ ] `uv sync` en el computador de la presentación; `uv run pytest` en verde.
- [ ] `notebooks/99_demo_en_vivo.ipynb` ejecutado completo y guardado **con outputs** en una copia aparte (`99_demo_en_vivo_EJECUTADO.ipynb`, fuera de git o en una rama `demo`).
- [ ] Token IBM guardado (`QiskitRuntimeService.save_account`) y probado con `uv run python -m qml_demo.ibm --check`.
- [ ] Job grande pregrabado en `results/qpu_jobs/` + snapshot de la calibración (T1, T2, errores).
- [ ] Minutos de QPU restantes verificados en IBM Quantum Platform (Open Plan: 10 min por ventana de 28 días).
- [ ] Enlaces de Quirk/Composer abiertos en pestañas.
- [ ] Plan B probado **sin internet**.

## Plan B (en orden)

1. Falla la cola de IBM → mostrar el job pregrabado.
2. Falla internet → Acto 4 con fake backend + capturas del job real.
3. Falla el kernel de Jupyter → copia ejecutada del notebook / PDF exportado.
