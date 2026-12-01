# Informe: Machine Learning cuántico hoy. Modelos, principios, límites y una demostración en hardware IBM

**Curso:** Computación Cuántica · **Base teórica:** E. Rieffel & W. Polak, *Quantum Computing: A Gentle Introduction* (MIT Press, 2011)
**Reproducibilidad:** todas las cifras de este informe salen de `uv run python scripts/reproducir.py` (`results/metrics.json`).

---

## Resumen

Revisamos el estado actual del aprendizaje automático cuántico (QML): qué familias de modelos existen, cómo funcionan, en qué principios del libro se apoyan, cómo se comparan con el ML clásico y dónde se aplican hoy.

Lo ilustramos con un clasificador cuántico de **un solo qubit con *data re-uploading***, entrenado en simulador y evaluado en un backend con el ruido de un procesador IBM Heron.

Resultados principales:
- Con L = 5 capas y **18 parámetros**, el modelo alcanza un **100 %** de accuracy en test en *two moons*, igual que un perceptrón multicapa de 337 parámetros. Una SVM clásica logra resultados equivalentes, así que **no hay ventaja cuántica** en este problema.
- El número de frecuencias que el modelo puede representar está acotado exactamente por L, como predice la teoría.
- La varianza del gradiente de un circuito variacional profundo cae **~4 veces por cada qubit añadido** (*barren plateau*).
- La evidencia de ventaja real aparece hoy en problemas con **datos cuánticos**.

---

## 1. Introducción

Un modelo de *machine learning* es una familia de funciones f(x; θ) cuyos parámetros θ se ajustan para minimizar un costo sobre datos. En QML, f(x; θ) se calcula **preparando un estado cuántico que depende de x y de θ, y midiéndolo**.

El libro sitúa el aprendizaje cuántico dentro de la *quantum learning theory* (§13.1, p. 313). También advierte que muchos problemas solo admiten aceleraciones polinomiales (§13.2) y que el origen del poder cuántico no se entiende del todo (§13.9). Este informe adopta esa misma postura crítica.

## 2. Principios del libro que usa un modelo QML

| Principio | Uso en el modelo | Libro |
|---|---|---|
| Qubit como vector unitario en ℂ²; esfera de Bloch | El "registro" del modelo; las rotaciones mueven el estado | §2.2, §2.5.2 |
| Espacio de n qubits de dimensión 2ⁿ; entrelazamiento | Espacio de características; compuertas CZ/Rzz | §3.1.3, §3.2 |
| Medición, regla de Born y valor esperado ⟨ψ\|O\|ψ⟩ | La salida es ⟨Z⟩ = P(0) − P(1), estimada con *shots* | §2.3, §4.3 |
| Transformaciones unitarias; descomposición R_z R_y R_z | Los "pesos" son ángulos de rotación | §5.1, §5.4.1 |
| No-cloning | No se puede inspeccionar el estado intermedio: no hay *backprop* | §5.1.1 |
| Decoherencia | Fuente del ruido en hardware real | §10.4.4 |

## 3. Mapa de modelos

1. **Circuitos variacionales (VQC/QNN).** Codificación S(x) + ansatz W(θ) + medición; un optimizador clásico ajusta θ. Con *data re-uploading* (repetir S(x) L veces), incluso un qubit es un aproximador universal (Pérez-Salinas et al., 2020) y su salida es una serie de Fourier de grado L (Schuld, Sweke y Meyer, 2021).
2. **Kernels cuánticos (QSVC).** El circuito solo estima la similitud k(x, x') = |⟨φ(x)|φ(x')⟩|²; aprende una SVM clásica (Havlíček et al., 2019). El optimizador es convexo, pero el kernel se concentra exponencialmente con el número de qubits (Thanasilp et al., 2024).
3. **Modelos generativos (QCBM).** La distribución del modelo es la de Born, P(z) = |⟨z|U(θ)|0⟩|² (Benedetti et al., 2019).
4. **Algoritmos con speedup teórico** (HHL, variantes de Grover). Requieren tolerancia a fallos; algunos se "descuantizaron" (Tang, 2019).

## 4. Método

- **Datos:** *two moons* y *circles* (200 puntos, 30 % de test), escalados a [−π, π] porque entran como ángulos.
- **Modelo:** 1 qubit; W(θ₀)·[R_y(x₀)R_z(x₁)·W(θ_l)] repetido para l = 1…L; W = R_z R_y R_z; 3(L+1) parámetros.
- **Salida y costo:** P(clase 1) = (1 − ⟨Z⟩)/2 (regla de Born) y entropía cruzada binaria; L-BFGS-B sobre un simulador exacto.
- **Validación del simulador:** el simulador vectorizado en NumPy coincide con `Statevector` de Qiskit (error < 10⁻¹⁰). La regla *parameter-shift* coincide con diferencias finitas. Ambas cosas están cubiertas por tests.
- **Baselines clásicos:** regresión logística, SVM-RBF y MLP (16-16).
- **Kernel cuántico:** feature map de 2 qubits (H, R_z(x_i), R_zz(x₀x₁)) con 2 repeticiones y escala 0.25.
- **Ruido:** `FakeFez` (copia del modelo de ruido de un IBM Heron), `SamplerV2` y 1024 shots.
- **Barren plateau:** ansatz *hardware-efficient* (R_y, R_z + anillo de CZ), 200 θ aleatorios y Var[∂C/∂θ₀] para n = 2…8, con costo global (1 − P(0…0)) y local (1 − media de P(q_j = 0)).

## 5. Resultados

### 5.1 Expresividad (Acto 1)

La frecuencia máxima del espectro de ⟨Z⟩(x₀) es exactamente **1, 3 y 5** para L = 1, 3 y 5. Esto confirma la predicción de Fourier (`results/figures/acto1_fourier.png`).

### 5.2 Clásico vs cuántico (Acto 2)

| Modelo | *moons* | *circles* | Parámetros |
|---|---|---|---|
| Regresión logística | 0.93 | 0.48 | 3 |
| SVM (RBF) | 0.98 | 1.00 | — |
| MLP (16-16) | 1.00 | 1.00 | 337 |
| VQC 1 qubit, L = 1 | 0.78 | 0.83 | 6 |
| VQC 1 qubit, L = 3 | 0.95 | 1.00 | 12 |
| VQC 1 qubit, L = 5 | **1.00** | 0.95 | 18 |
| QSVC (kernel cuántico) | 0.93 | 1.00 | — |

Más capas dan fronteras más complejas (`acto2_fronteras_*.png`). En *circles*, L = 5 rinde algo menos que L = 3: más expresividad no siempre generaliza mejor.

### 5.3 Kernel cuántico

Sin escalar los datos, el QSVC obtiene 0.73 en *moons*; con escala 0.25 sube a 0.93. Con ángulos grandes los estados codificados son casi ortogonales, la matriz de kernel se acerca a la identidad y la SVM memoriza (`kernel_matrices.png`). Es la versión de 2 qubits del fenómeno de concentración.

### 5.4 Shots y ruido (Acto 3)

- Con 1 shot por punto la accuracy cae a ~0.92; con ≥ 256 shots se recupera el 100 % (`shots_accuracy.png`).
- En `FakeFez`, el error medio en ⟨Z⟩ es 0.017 y la accuracy sigue en 1.00. El circuito de 1 qubit no tiene compuertas de 2 qubits, que son la principal fuente de error en hardware actual.

### 5.5 Hardware IBM (Acto 4)

El mapa de decisión medido en una grilla de 10×10 (100 circuitos, 1024 shots) coincide con el del simulador ideal en el **99 %** de los puntos (`acto4_grilla_10x10_fake.png`). El mismo código corre en una QPU real con `scripts/reproducir.py --qpu`.

### 5.6 Barren plateau

Pendiente de log₁₀ Var[∂C/∂θ₀] por qubit:

| Configuración | Pendiente | Factor por qubit |
|---|---|---|
| Costo global, profundo (L = 5n) | −0.61 | ÷ 4.0 |
| Costo global, poco profundo (L = 2) | −0.50 | ÷ 3.2 |
| Costo local, poco profundo (L = 2) | −0.20 | ÷ 1.6 |

Esto concuerda con McClean et al. (2018) y Cerezo et al. (2021): los costos locales y los circuitos poco profundos retrasan el aplanamiento (`barren_plateau.png`).

## 6. Cuántico vs clásico: síntesis

| | Clásico | Cuántico |
|---|---|---|
| Salida | exacta | estimada con shots (~1/√N) |
| Gradiente | backprop, una pasada | 2 circuitos por parámetro |
| Paisaje | mínimos locales | *barren plateaus* |
| Ruido | redondeo | decoherencia y errores de compuerta |
| Fortaleza | escala, datos clásicos | compacidad, **datos cuánticos** |

## 7. Aplicaciones actuales (verificadas)

Detalle y fuentes en [`06_aplicaciones.md`](06_aplicaciones.md):
- Aprendizaje a partir de experimentos cuánticos con ventaja exponencial demostrada (Google, *Science* 2022).
- Reconocimiento de fases topológicas con una QCNN (ETH, *Nat. Commun.* 2022).
- Clasificación de eventos de Higgs en hardware IBM, con rendimiento similar al clásico (*PRR* 2021).
- Diseño de inhibidores de KRAS con un QCBM híbrido; su aporte cuántico se debate (*Nat. Biotech.* 2025).
- Piloto de trading de bonos de HSBC con IBM ("hasta 34 %", 2025).

Ninguno está en producción. Los resultados más sólidos usan datos cuánticos, en línea con §13.8.

## 8. Conclusiones

1. Un modelo QML es un circuito parametrizado entrenado por un optimizador clásico. Se entiende con cuatro ideas del libro: Bloch, unitarias, medición y valor esperado.
2. El *data re-uploading* da expresividad controlada (series de Fourier de grado L) con muy pocos parámetros.
3. En datos clásicos de juguete el QML **iguala, pero no supera**, a modelos clásicos simples, igual que en los benchmarks sistemáticos (Bowles et al., 2024).
4. Los límites prácticos son el costo de los shots, el ruido, la carga de datos y, sobre todo, los *barren plateaus*.
5. El terreno más prometedor son los datos de naturaleza cuántica.

## Referencias

Ver [`referencias.md`](referencias.md).
