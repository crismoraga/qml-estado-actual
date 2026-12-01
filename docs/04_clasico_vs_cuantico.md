# 04 · ML clásico vs ML cuántico

| Dimensión | ML clásico (redes neuronales, SVM) | QML (VQC / kernels) | Ancla |
|---|---|---|---|
| **Dónde viven los datos** | Vectores en ℝᵈ, en memoria | Estados en un espacio de dimensión 2ⁿ, que existen solo mientras corre el circuito | §3.1.3 |
| **De dónde sale la no linealidad** | Funciones de activación (ReLU, sigmoide) | La evolución es *lineal* (unitaria); la no linealidad viene de codificar x en ángulos (senos/cosenos), del re-uploading y de la regla de Born (\|·\|²) | §5.1, §2.3 |
| **Cómo se lee la salida** | Se lee el número directamente (determinista) | Hay que **medir muchas veces** (shots); error ~1/√N | §2.3, §4.3 |
| **Gradientes** | Backpropagation: ~1 pasada hacia atrás para *todos* los parámetros | Parameter-shift: **2 circuitos por parámetro**; no se puede "mirar dentro" del circuito (medir colapsa; no-cloning) | §5.1.1 |
| **Paisaje de optimización** | Mínimos locales y puntos silla, manejables con SGD | *Barren plateaus*: el gradiente se anula exponencialmente con n | McClean 2018 |
| **Ruido** | Solo redondeo de punto flotante | Shots + decoherencia (T1, T2) + error de compuertas y de lectura | §10.4.4 |
| **Carga de datos (I/O)** | GPU: millones de datos por segundo | Cada dato = un circuito distinto; cargar mucha información es caro | — |
| **Escala actual** | Miles de millones de parámetros | Decenas de qubits útiles, decenas a cientos de parámetros | §13.7 |
| **Madurez del software** | PyTorch, scikit-learn, etc. | Qiskit, PennyLane; APIs que cambian rápido | — |

**Mensaje para la slide:** el modelo cuántico **no es "una red neuronal más rápida"**: es otra familia de funciones (series de Fourier sobre un espacio de Hilbert) con un costo de evaluación y de entrenamiento muy distinto.

## Equivalencias útiles para explicar

| Clásico | Cuántico |
|---|---|
| Peso w | Ángulo de rotación θ |
| Capa | Bloque [codificación S(x) + ansatz W(θ)] |
| Activación | Codificación trigonométrica + medición |
| Salida softmax/sigmoide | Probabilidad de medir \|0⟩ o ⟨Z⟩ |
| Backprop | Parameter-shift |
| Batch en GPU | Lote de circuitos enviados juntos (PUBs de un `SamplerV2`) |
