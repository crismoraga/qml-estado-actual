# 02 · Mapa concepto → libro

**Libro:** E. Rieffel & W. Polak, *Quantum Computing: A Gentle Introduction*, MIT Press, 2011.
**Conversión de páginas:** página del PDF = página del libro + 15 (p. ej. §13.2, p. 313 → PDF p. 328).

El libro es de 2011 y no trata el QML moderno (VQC, kernels, barren plateaus). La regla para el informe: **todo el modelo físico sale del libro; lo propio del QML se cita a papers** ([referencias.md](referencias.md)).

## Núcleo (lo que se usa sí o sí)

| Concepto en la charla | Sección | Pág. libro | Para qué lo usamos |
|---|---|---|---|
| Qubit, superposición | §2.2 Single Quantum Bits | 13 | Definir el "registro" del modelo |
| Medición de 1 qubit, probabilidades | §2.3 Single-Qubit Measurement | 16 | La salida del modelo es probabilística |
| Fase global vs relativa | §2.5.1 | 21 | Por qué la esfera de Bloch basta |
| **Esfera de Bloch** | §2.5.2 Geometric Views | 23 | Acto 1 de la demo; intuición del re-uploading |
| Espacio de n qubits (2ⁿ) | §3.1.3 | 34 | "Espacio de Hilbert grande" en la tabla clásico vs cuántico |
| Entrelazamiento | §3.2 Entangled States | 38 | Compuertas CZ en el ansatz multiqubit |
| Medición multiqubit | §3.3 | 41 | Costo global vs local |
| Proyectores para medición | §4.2 | 49 | Base formal de la medición |
| **Observables hermitianos y valor esperado** | §4.3 Hermitian Operator Formalism | 53 | ŷ = ⟨Z⟩; la salida del VQC |
| **Transformaciones unitarias** | §5.1 | 72 | El modelo es una unitaria U(x, θ) |
| No-cloning | §5.1.1 | 73 | Por qué no hay "backprop" sobre el estado cuántico |
| Compuertas de Pauli y Hadamard | §5.2.1–5.2.2 | 75–76 | Bloques del ansatz |
| CNOT y compuertas controladas | §5.2.4 | 77 | Entrelazamiento en el ansatz |
| **Descomposición de 1 qubit en rotaciones** | §5.4.1 | 84 | W(θ) = Rz·Ry·Rz: "las perillas" |
| Conjunto universal de compuertas | §5.5 | 91 | Por qué un ansatz puede aproximar mucho |
| Modelo de circuito estándar | §5.6 | 93 | Circuito = compuertas + medición |

## Apoyo (para comparación, ventajas y límites)

| Concepto | Sección | Pág. | Uso |
|---|---|---|---|
| Superposición y paralelismo cuántico | §7.1, §7.1.2 | 126, 128 | Por qué "evaluar en superposición" no basta (hay que medir) |
| Comentarios sobre el paralelismo | §7.6 | 146 | Contra el mito "evalúa todas las entradas a la vez" |
| Transformada de Fourier cuántica | §7.8 | 153 | Intuición de que el modelo es una serie de Fourier |
| Grover y su optimalidad | §9.1, §9.3 | 178, 188 | Speedups cuadráticos como techo en búsqueda |
| Estados mixtos / densidad | §10.1 | 206 | Describir el ruido |
| **Decoherencia** | §10.4.4 | 239 | Desventaja: el ruido degrada el modelo (Acto 3) |
| Corrección de errores (idea) | §11 (intro) | 245 | Por qué hoy no hay QML tolerante a fallos |
| **Quantum learning theory** | §13.1 | 313 | Ancla directa del libro sobre aprendizaje cuántico |
| **Límites de la computación cuántica** | §13.2 | 313 | Muchos speedups son solo polinomiales |
| Construcción de computadores cuánticos | §13.7 | 322 | Contexto del hardware NISQ |
| **Simulación de sistemas cuánticos** | §13.8 | 325 | Aplicación más natural: datos cuánticos |
| **¿De dónde viene el poder cuántico?** | §13.9 | 326 | Ni el entrelazamiento ni el paralelismo bastan como explicación |
| QM como generalización de la probabilidad | Ap. A.2 | 337 | Comparación con modelos probabilísticos clásicos |

## Fuera del libro (citar papers)

Data re-uploading, series de Fourier del modelo, kernels cuánticos, QCBM, regla parameter-shift, barren plateaus, costo local vs global, benchmarks vs clásico. Ver [referencias.md](referencias.md).
