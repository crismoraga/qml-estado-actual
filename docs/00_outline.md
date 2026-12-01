# 00 · Outline de la presentación

**Título de trabajo:** *QML hoy: qué son los modelos de Machine Learning cuántico, cómo funcionan y qué pueden (y no pueden) hacer*

**Duración objetivo:** 20–25 min de exposición + ~10 min de demo en vivo.
**Base teórica:** Rieffel & Polak, *Quantum Computing: A Gentle Introduction* (MIT Press, 2011). Todas las citas usan la **página del libro** (página del PDF = página del libro + 15).

**Idea fuerza (una frase para cerrar):** *un modelo cuántico de ML es un circuito con perillas (parámetros) que se ajustan como los pesos de una red neuronal; hoy es una herramienta de investigación prometedora, no un reemplazo del ML clásico.*

---

## Bloques

| # | Bloque | Min | Responsable | Documento de apoyo |
|---|---|---|---|---|
| 1 | Motivación | 2 | A | este archivo |
| 2 | Los 4 principios mínimos del libro | 5 | A | [02_mapa_libro.md](02_mapa_libro.md), [01_glosario.md](01_glosario.md) |
| 3 | Mapa de modelos QML | 4 | B | [03_modelos_qml.md](03_modelos_qml.md) |
| 4 | Cómo funciona un VQC, paso a paso | 4 | B | [03_modelos_qml.md](03_modelos_qml.md) §1 |
| 5 | Cuántico vs clásico | 2 | A | [04_clasico_vs_cuantico.md](04_clasico_vs_cuantico.md) |
| 6 | Ventajas, desventajas y mitos | 3 | A | [05_ventajas_desventajas.md](05_ventajas_desventajas.md) |
| 7 | Aplicaciones reales | 2 | B | [06_aplicaciones.md](06_aplicaciones.md) |
| 8 | **Demo en vivo (4 actos)** | 10 | A + B | [07_guion_demo.md](07_guion_demo.md) |
| 9 | Conclusión + preguntas | 2 | A + B | este archivo |

(A y B = los dos integrantes; reasignar en [08_cronograma.md](08_cronograma.md).)

---

## 1. Motivación (2 min)

- **ML clásico en una frase:** se elige una familia de funciones f(x; θ) y se ajustan los parámetros θ para minimizar un costo sobre datos de entrenamiento.
- **QML en una frase:** la misma idea, pero f(x; θ) se evalúa **preparando y midiendo un estado cuántico**.
- Pregunta guía de la charla: *¿qué gana y qué pierde un modelo si su "calculadora" es un circuito cuántico?*
- Ancla: el libro presenta la *quantum learning theory* como marco que une los algoritmos de Shor y Grover con el aprendizaje de conceptos (§13.1, p. 313).

## 2. Los 4 principios mínimos (5 min)

Solo lo que hace falta para entender la demo:

1. **Qubit y esfera de Bloch:** un qubit es un vector unitario a|0⟩ + b|1⟩; su estado (salvo fase global) es un punto de una esfera. (§2.2, p. 13; §2.5.2, p. 23)
2. **Varios qubits:** el espacio de n qubits es el producto tensorial, de dimensión 2ⁿ; hay estados entrelazados que no se escriben como producto. (§3.1.3, p. 34; §3.2, p. 38)
3. **Medición y valor esperado:** medir da resultados al azar con probabilidades |amplitud|²; el promedio de muchas mediciones de un observable O es ⟨ψ|O|ψ⟩. Con O = Z: ⟨Z⟩ = P(0) − P(1). (§2.3, p. 16; §4.3, p. 53)
4. **Compuertas = transformaciones unitarias:** las rotaciones Rx, Ry, Rz giran el punto en la esfera; cualquier compuerta de 1 qubit se descompone en rotaciones. (§5.1, p. 72; §5.2, p. 74; §5.4.1, p. 84)

**Mensaje:** un modelo QML es "rotar un estado según los datos y según parámetros, y luego medir".

## 3. Mapa de modelos QML (4 min)

- **Taxonomía por datos y algoritmo** (CC, CQ, QC, QQ): la primera letra dice si los datos son clásicos (C) o cuánticos (Q); la segunda, si el algoritmo corre en hardware clásico o cuántico. Esta charla trata **CQ** (datos clásicos, modelo cuántico), el caso más común hoy.
- **Cuatro familias** (fichas en [03_modelos_qml.md](03_modelos_qml.md)):
  1. **Circuitos variacionales (VQC / QNN)**, incluido *data re-uploading*.
  2. **Métodos de kernel cuántico (QSVC)**.
  3. **Modelos generativos (QCBM)**.
  4. **Algoritmos con speedup teórico** (HHL, variantes basadas en Grover): necesitan hardware tolerante a fallos y quedan como promesa a largo plazo.

## 4. Cómo funciona un VQC, paso a paso (4 min)

Diagrama del lazo híbrido cuántico-clásico:

```
 x ──► [ Codificar S(x) ] ──► [ Ansatz W(θ) ] ──► (repetir L veces) ──► [ Medir ⟨Z⟩ ] ──► ŷ
                                    ▲                                                   │
                                    │        θ ← θ − η ∇C (optimizador clásico)         │
                                    └────────── costo C(ŷ, y) + gradiente ◄─────────────┘
```

1. **Codificar:** los datos se convierten en ángulos de rotación.
2. **Ansatz:** rotaciones con parámetros entrenables (y CZ/CNOT si hay más de 1 qubit).
3. **Re-uploading:** repetir codificación + ansatz L veces; la salida es una serie de Fourier con frecuencias hasta L (Schuld et al., 2021).
4. **Medir:** se estima ⟨Z⟩ con N *shots*.
5. **Gradiente por parameter-shift:** ∂C/∂θₖ = ½[C(θₖ + π/2) − C(θₖ − π/2)]; cuesta **2 circuitos por parámetro**.
6. **Optimizador clásico** actualiza θ y se repite.

## 5. Cuántico vs clásico (2 min)

Tabla de 6 filas en [04_clasico_vs_cuantico.md](04_clasico_vs_cuantico.md).

## 6. Ventajas, desventajas y mitos (3 min)

Resumen en [05_ventajas_desventajas.md](05_ventajas_desventajas.md). Mensaje: el libro ya advierte que muchos speedups cuánticos son solo polinomiales (§13.2) y que no está claro de dónde viene el poder cuántico (§13.9); en QML se suman los *barren plateaus* y el ruido.

## 7. Aplicaciones reales (2 min)

En [06_aplicaciones.md](06_aplicaciones.md). Regla: **cada caso con su fuente y su madurez** (investigación / piloto / producción).

## 8. Demo en vivo (10 min)

Guion completo en [07_guion_demo.md](07_guion_demo.md):
1. Intuición en IBM Quantum Composer o Quirk.
2. Clásico vs cuántico en *two moons* (Qiskit, simulador).
3. Efecto del ruido (fake backend de IBM).
4. Inferencia en una QPU real de IBM.

## 9. Conclusión (2 min)

- QML = modelos parametrizados que usan superposición, interferencia y medición.
- Funcionan y se pueden entrenar a pequeña escala (lo vimos en una QPU real).
- **No** hay hoy ventaja demostrada sobre el ML clásico en datos clásicos típicos.
- El terreno más prometedor: **datos que ya son cuánticos** (química, materiales, sensores) (§13.8).
