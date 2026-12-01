# 03 · Fichas de modelos QML

Cada ficha responde lo mismo: **qué es · cómo funciona · principios del libro · ejemplo · ventajas · desventajas · madurez**.

Madurez: 🔬 investigación · 🧪 prototipos en hardware real · 🏭 uso productivo (ningún modelo QML está hoy aquí).

---

## 1. Circuitos variacionales (VQC / QNN), con data re-uploading ⭐ (el de la demo)

**Qué es.** Un circuito con parámetros entrenables que actúa como un clasificador o regresor. Es el análogo cuántico de una red neuronal.

**Cómo funciona.**
1. Codificar el dato x en ángulos: S(x) = Rz(x₁)·Ry(x₂)… (o Rz(x) en 1D).
2. Aplicar el ansatz W(θ) = Rz(θ₁)Ry(θ₂)Rz(θ₃) por qubit (+ CZ entre vecinos si n > 1).
3. **Re-uploading:** repetir [S(x) → W(θ)] L veces.
4. Medir ⟨Z⟩ ∈ [−1, 1] → convertir a clase o probabilidad.
5. Calcular el costo y su gradiente (parameter-shift), y actualizar θ con un optimizador clásico.

Matemáticamente U(x, θ) = W_L(θ_L) S(x) ⋯ W_1(θ_1) S(x) W_0(θ_0), y la salida ⟨0|U†ZU|0⟩ = Σ_{|ω|≤L} c_ω(θ) e^{iωx} es una **serie de Fourier** de grado L (Schuld et al., 2021). Más capas → más frecuencias → fronteras de decisión más complejas.

**Principios del libro.** Bloch y rotaciones (§2.5.2, §5.4.1), valor esperado (§4.3), unitarias (§5.1), CNOT/CZ y entrelazamiento (§3.2, §5.2.4).

**Ejemplo.** 1 qubit clasifica *two moons* o un círculo (Pérez-Salinas et al., 2020). Hecho en iones atrapados (Dutta et al., 2021); en la demo, en IBM.

**Ventajas.** Pocos parámetros (3(L+1) en 1 qubit); corre en el hardware actual; flexible.
**Desventajas.** Barren plateaus al crecer n y la profundidad (McClean 2018; Holmes 2022); muchos circuitos por paso de gradiente; sensible al ruido.
**Madurez.** 🧪

---

## 2. Métodos de kernel cuántico (QSVC)

**Qué es.** Se usa el circuito solo para medir **similitud** entre datos; el aprendizaje lo hace una SVM clásica.

**Cómo funciona.**
1. Feature map: |φ(x)⟩ = U_Φ(x)|0⟩.
2. Kernel: k(x, x') = |⟨φ(x)|φ(x')⟩|², estimado en la QPU (circuito U_Φ(x')† U_Φ(x), probabilidad de medir |0…0⟩).
3. La matriz K (N×N) se pasa a `sklearn.svm.SVC(kernel="precomputed")`.

**Principios del libro.** Producto interno y medición (§2.3, §4.2); espacio 2ⁿ (§3.1.3).

**Ejemplo.** Havlíček et al. (2019), *Nature*: clasificación con kernel cuántico en hardware IBM de 2 qubits.

**Ventajas.** El entrenamiento es convexo (sin barren plateaus en el optimizador); teoría limpia; todo modelo cuántico lineal en el observable es un kernel (Schuld 2021, "Supervised quantum ML models are kernel methods").
**Desventajas.** Requiere O(N²) circuitos; *concentración exponencial del kernel*: con muchos qubits k(x, x') → 0 para todo x ≠ x' (Thanasilp et al., 2024).
**Madurez.** 🧪

---

## 3. Modelos generativos: Quantum Circuit Born Machine (QCBM)

**Qué es.** Un circuito que, al medirse, produce muestras de una distribución aprendida (genera datos nuevos).

**Cómo funciona.** P_θ(z) = |⟨z|U(θ)|0⟩|² (regla de Born); se ajusta θ para que P_θ se parezca a los datos (con MMD o KL estimadas por muestreo).

**Principios del libro.** Medición como muestreo de una distribución (§2.3, §3.3); QM como generalización de la probabilidad (Ap. A.2).

**Ejemplo.** Benedetti et al. (2019), *npj Quantum Information*: aprende distribuciones tipo "bars and stripes".

**Ventajas.** Muestreo nativo: la QPU genera muestras "gratis"; puede representar distribuciones difíciles de muestrear clásicamente.
**Desventajas.** Necesita muchos shots para evaluar el costo; también sufre barren plateaus.
**Madurez.** 🔬/🧪 · **Fuera del alcance de la demo**, solo se menciona.

---

## 4. Algoritmos de QML con speedup teórico (largo plazo)

**Qué es.** Algoritmos como HHL (sistemas lineales), *quantum recommendation systems* o búsqueda tipo Grover aplicada a ML, con aceleraciones probadas en teoría.

**Cómo funciona.** Suponen hardware **tolerante a fallos** y acceso a datos en superposición (qRAM).

**Principios del libro.** Grover y amplificación de amplitud (§9.1–9.2); QFT (§7.8); límites (§13.2).

**Ojo.** Varios speedups exponenciales se "descuantizaron": existen algoritmos clásicos inspirados en ellos con rendimiento comparable (Tang, 2019). Esto refuerza la idea de §13.2: muchas ganancias son menores de lo que parece.

**Madurez.** 🔬 · Solo como contexto.

---

## Resumen para la slide

| Familia | ¿Qué hace el circuito? | ¿Quién aprende? | ¿En la demo? |
|---|---|---|---|
| VQC / re-uploading | Calcula ŷ(x; θ) | Optimizador clásico ajusta θ | ✅ Actos 1–4 |
| Kernel / QSVC | Calcula similitud k(x, x') | SVM clásica | ✅ Acto 2 |
| QCBM | Genera muestras z ~ P_θ | Optimizador clásico ajusta θ | ❌ mención |
| HHL / Grover-ML | Subrutina algebraica | — | ❌ mención |
