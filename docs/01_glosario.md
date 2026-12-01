# 01 · Glosario

Definiciones cortas y precisas. "§" = sección de Rieffel & Polak (2011). Las definiciones que no salen del libro llevan su paper.

## Fundamentos cuánticos (del libro)

| Término | Definición | Ref. |
|---|---|---|
| **Qubit** | Sistema cuántico cuyo estado es un vector unitario a\|0⟩ + b\|1⟩ en ℂ², con \|a\|² + \|b\|² = 1. | §2.2 |
| **Superposición** | Estado que es una combinación lineal de estados base. Ojo: depende de la base elegida (\|+⟩ es superposición en la base {\|0⟩,\|1⟩} pero no en la base {\|+⟩,\|−⟩}). | §2.2 |
| **Fase global / relativa** | Multiplicar todo el estado por e^{iφ} (fase global) no cambia nada medible; la fase *entre* componentes (relativa) sí. | §2.5.1 |
| **Esfera de Bloch** | Representación de un qubit (salvo fase global) como un punto de la esfera unitaria: \|ψ⟩ = cos(θ/2)\|0⟩ + e^{iφ} sin(θ/2)\|1⟩. | §2.5.2 |
| **Medición** | Al medir en la base {\|0⟩,\|1⟩} se obtiene 0 con prob. \|a\|² y 1 con prob. \|b\|²; el estado colapsa al resultado. | §2.3 |
| **Observable** | Operador hermitiano O; sus autovalores son los resultados posibles de la medición. | §4.3 |
| **Valor esperado** | Promedio de los resultados de medir O sobre \|ψ⟩: ⟨O⟩ = ⟨ψ\|O\|ψ⟩. Para Z: ⟨Z⟩ = P(0) − P(1) ∈ [−1, 1]. | §4.3 |
| **Producto tensorial** | Forma de combinar espacios de qubits: n qubits viven en un espacio de dimensión 2ⁿ. | §3.1.2–3.1.3 |
| **Entrelazamiento** | Estado de varios qubits que no se puede escribir como producto de estados individuales (p. ej. el estado de Bell (\|00⟩+\|11⟩)/√2). | §3.2 |
| **Transformación unitaria** | Operación U con U†U = I; es la única evolución permitida (reversible) entre mediciones. | §5.1 |
| **Compuertas de Pauli (X, Y, Z)** | Compuertas de 1 qubit básicas; X invierte el bit, Z invierte la fase. | §5.2.1 |
| **Hadamard (H)** | Lleva \|0⟩ → \|+⟩ y \|1⟩ → \|−⟩; crea superposición uniforme. | §5.2.2 |
| **Rotaciones Rx, Ry, Rz** | R_P(θ) = e^{−iθP/2}: giran el punto de Bloch un ángulo θ alrededor del eje P. Toda compuerta de 1 qubit es un producto de rotaciones. | §5.4.1 |
| **CNOT / CZ** | Compuertas de 2 qubits controladas; con las de 1 qubit forman un conjunto universal. | §5.2.4, §5.5 |
| **Circuito cuántico** | Secuencia de compuertas sobre qubits seguida de mediciones (modelo estándar). | §5.6 |
| **Decoherencia** | Pérdida de información cuántica por interacción con el entorno; el estado puro se vuelve mixto. | §10.4.4 |
| **Operador densidad** | Matriz ρ que describe estados mixtos (incertidumbre clásica sobre estados cuánticos). | §10.1 |

## Machine learning cuántico (de papers)

| Término | Definición | Ref. |
|---|---|---|
| **QML** | Uso de circuitos/algoritmos cuánticos para tareas de aprendizaje (clasificar, regresionar, generar). | Biamonte et al. 2017 |
| **Taxonomía CC/CQ/QC/QQ** | Letra 1 = datos clásicos o cuánticos; letra 2 = dispositivo de procesamiento clásico o cuántico. | Aïmeur et al. 2006; Schuld & Petruccione 2018 |
| **Codificación (feature map) S(x)** | Circuito que carga el dato clásico x en un estado cuántico, típicamente como ángulos de rotación. | Schuld & Petruccione 2018 |
| **Ansatz W(θ)** | Circuito con parámetros entrenables θ (los "pesos" del modelo). | Cerezo et al. 2021 (review) |
| **VQC / QNN** | *Variational Quantum Classifier / Quantum Neural Network*: S(x) + W(θ) + medición, entrenado con un optimizador clásico. | Cerezo et al. 2021 |
| **Data re-uploading** | Repetir la codificación S(x) intercalada con W(θ) L veces; aumenta la expresividad incluso con 1 qubit. | Pérez-Salinas et al. 2020 |
| **Serie de Fourier del modelo** | La salida de un VQC con L re-uploads es Σ_{ω=−L..L} c_ω(θ) e^{iωx}: un polinomio trigonométrico de grado L. | Schuld, Sweke, Meyer 2021 |
| **Kernel cuántico** | k(x, x') = \|⟨φ(x)\|φ(x')⟩\|²: similitud entre datos calculada como solapamiento de estados cuánticos; se usa en una SVM clásica (QSVC). | Havlíček et al. 2019 |
| **QCBM** | *Quantum Circuit Born Machine*: modelo generativo cuya distribución es P(z) = \|⟨z\|U(θ)\|0⟩\|² (regla de Born). | Benedetti et al. 2019 |
| **Modelo híbrido** | El circuito cuántico calcula ŷ; el entrenamiento (costo, optimizador) es clásico. | Cerezo et al. 2021 |
| **Shot** | Una ejecución + medición del circuito. Con N shots el error estadístico de ⟨Z⟩ es ~1/√N. | — |
| **Regla parameter-shift** | Gradiente exacto de un circuito: ∂C/∂θ = ½[C(θ+π/2) − C(θ−π/2)]; requiere 2 circuitos por parámetro. | Mitarai et al. 2018; Schuld et al. 2019 |
| **Expresividad** | Qué tan amplia es la familia de funciones/estados que el modelo puede representar. | Sim et al. 2019 |
| **Barren plateau** | Fenómeno por el que la varianza del gradiente decae exponencialmente con el número de qubits: el paisaje de costo se vuelve plano y no se puede entrenar. | McClean et al. 2018 |
| **Costo global vs local** | Global: mide los n qubits a la vez (sufre barren plateaus incluso con poca profundidad); local: promedia mediciones de 1 qubit (más entrenable). | Cerezo et al. 2021 |
| **NISQ** | *Noisy Intermediate-Scale Quantum*: hardware actual, con decenas a cientos de qubits ruidosos y sin corrección de errores. | Preskill 2018 |
| **QPU** | *Quantum Processing Unit*: el procesador cuántico físico (p. ej. un chip IBM Heron). | — |
| **Transpilación** | Reescribir un circuito al conjunto de compuertas nativas y a la conectividad del hardware real. | Qiskit docs |
| **Primitivas Sampler / Estimator** | API de Qiskit Runtime: Sampler devuelve conteos de bitstrings; Estimator devuelve valores esperados ⟨O⟩. | Qiskit docs |
