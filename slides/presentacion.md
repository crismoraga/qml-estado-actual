---
marp: true
theme: default
paginate: true
math: katex
size: 16:9
style: |
  section { font-size: 26px; }
  h1 { color: #1f3b73; }
  h2 { color: #1f3b73; }
  table { font-size: 20px; }
  .small { font-size: 18px; color: #555; }
  img[alt~="center"] { display: block; margin: 0 auto; }
---

<!-- _paginate: false -->

# QML hoy
## Modelos de Machine Learning cuántico: qué son, cómo funcionan y qué pueden (y no pueden) hacer

Computación Cuántica · Proyecto final
Base teórica: Rieffel & Polak, *Quantum Computing: A Gentle Introduction* (2011)

---

## La pregunta de hoy

- **ML clásico:** elegir una familia de funciones $f(x;\theta)$ y ajustar $\theta$ para minimizar un costo.
- **ML cuántico (QML):** la misma idea, pero $f(x;\theta)$ se calcula **preparando y midiendo un estado cuántico**.

> ¿Qué gana y qué pierde un modelo si su "calculadora" es un circuito cuántico?

<span class="small">El libro presenta la *quantum learning theory* como marco que une Shor, Grover y el aprendizaje de conceptos (§13.1, p. 313).</span>

---

## Agenda

1. Los 4 principios del libro que necesitamos
2. Mapa de modelos QML
3. Cómo funciona un clasificador cuántico, paso a paso
4. Cuántico vs clásico
5. Ventajas, desventajas y mitos
6. Aplicaciones reales
7. **Demo en vivo** (simulador → ruido → hardware IBM)

---

## Principio 1 · El qubit y la esfera de Bloch (§2.2, §2.5.2)

$$|\psi\rangle = \cos\tfrac{\theta}{2}|0\rangle + e^{i\varphi}\sin\tfrac{\theta}{2}|1\rangle$$

- Un qubit es un vector unitario de $\mathbb{C}^2$; salvo una fase global, es **un punto de una esfera**.
- Las compuertas de 1 qubit **giran** ese punto.

## Principio 2 · Muchos qubits (§3.1.3, §3.2)

- $n$ qubits viven en un espacio de dimensión $2^n$ (producto tensorial).
- Hay estados **entrelazados**, como $\tfrac{1}{\sqrt2}(|00\rangle+|11\rangle)$, que no se escriben como producto.

---

## Principio 3 · Medir y valor esperado (§2.3, §4.3)

- Medir da $0$ con probabilidad $|a|^2$ y $1$ con $|b|^2$ (**regla de Born**); el estado colapsa.
- Repetimos el circuito $N$ veces (*shots*) y promediamos:
  $$\langle Z\rangle = P(0) - P(1) \in [-1,1], \qquad \text{error} \sim 1/\sqrt{N}$$

## Principio 4 · Compuertas = transformaciones unitarias (§5.1, §5.4.1)

- $R_y(\alpha)$, $R_z(\alpha)$: rotaciones; **toda** compuerta de 1 qubit es $R_z R_y R_z$.
- Con CNOT/CZ forman un conjunto universal (§5.5).

**➜ Un modelo QML = rotar un estado según los datos y según parámetros, y luego medir.**

---

## Mapa de modelos QML

| Familia | ¿Qué hace el circuito? | ¿Quién aprende? | Madurez |
|---|---|---|---|
| **VQC / QNN** (+ data re-uploading) | calcula $\hat y(x;\theta)$ | optimizador clásico ajusta $\theta$ | 🧪 hardware |
| **Kernel cuántico (QSVC)** | mide similitud $k(x,x')=\lvert\langle\phi(x)\vert\phi(x')\rangle\rvert^2$ | una SVM clásica | 🧪 hardware |
| **Generativos (QCBM)** | genera muestras $z\sim\lvert\langle z\vert U(\theta)\vert0\rangle\rvert^2$ | optimizador clásico | 🔬/🧪 |
| **Speedup teórico** (HHL, Grover-ML) | subrutinas algebraicas | — | 🔬 requiere tolerancia a fallos |

<span class="small">Taxonomía por datos/algoritmo: CC · **CQ** (esta charla: datos clásicos, modelo cuántico) · QC · QQ.</span>

---

## Cómo funciona un VQC: el lazo híbrido

```
 x ─► [ S(x): codificar ] ─► [ W(θ): rotaciones entrenables ] ─► (×L) ─► medir ⟨Z⟩ ─► ŷ
                                    ▲                                                │
                                    └──── θ ← θ − η∇C   (optimizador CLÁSICO) ◄──────┘
```

1. **Codificar** el dato como ángulos: $R_y(x_0)R_z(x_1)$
2. **Ansatz**: $W(\theta)=R_z R_y R_z$ (+ CZ si hay más qubits)
3. **Re-uploading**: repetir L veces
4. **Medir**: $P(\text{clase }1) = \tfrac{1-\langle Z\rangle}{2}$ (regla de Born)
5. **Gradiente** por *parameter-shift*: $\partial_k C = \tfrac12[C(\theta_k+\tfrac\pi2)-C(\theta_k-\tfrac\pi2)]$ → **2 circuitos por parámetro**

---

## Por qué funciona el re-uploading: es una serie de Fourier

$$f_\theta(x)=\langle Z\rangle=\sum_{\omega=-L}^{L} c_\omega(\theta)\,e^{i\omega x}$$

![w:1000 center](../results/figures/acto1_fourier.png)

<span class="small">Schuld, Sweke y Meyer (2021). Comprobado: la frecuencia máxima observada es exactamente L = 1, 3, 5.</span>

---

## Cuántico vs clásico

| | ML clásico | QML |
|---|---|---|
| Espacio | $\mathbb{R}^d$ en memoria | Hilbert $2^n$ (§3.1.3), existe solo mientras corre el circuito |
| No linealidad | activaciones (ReLU) | codificación trigonométrica + regla de Born |
| Salida | número exacto | estimación con *shots* (error $\sim 1/\sqrt N$) |
| Gradiente | backprop (1 pasada) | parameter-shift (2 circuitos/parámetro); no-cloning (§5.1.1) |
| Paisaje | mínimos locales | ***barren plateaus*** |
| Ruido | redondeo | decoherencia (§10.4.4), errores de compuerta |
| Escala | 10⁹ parámetros | decenas de qubits útiles |

---

## Ventajas y desventajas

**Ventajas**
- Modelos **compactos**: 1 qubit, 18 parámetros (vs 337 de un MLP pequeño)
- Espacio de características de dimensión $2^n$
- **Datos cuánticos**: ventaja exponencial demostrada en aprender de experimentos (Huang et al., *Science* 2022)

**Desventajas**
- ***Barren plateaus***: el gradiente se anula exponencialmente con $n$ (McClean 2018)
- Ruido NISQ, costo de *shots*, carga de datos lenta
- En datos clásicos típicos **no superan** a buenos modelos clásicos (Bowles, Ahmed, Schuld 2024)

---

## Mitos

| Mito | Realidad |
|---|---|
| "Prueba todas las respuestas a la vez" | Al medir se obtiene **un** resultado; la ventaja exige interferencia diseñada (§7.1.2, §7.6) |
| "El QML ya le gana al ML clásico" | No hay evidencia en datos clásicos típicos (Bowles 2024) |
| "Más qubits = mejor modelo" | Más qubits ⇒ más *barren plateaus* y más ruido |
| "El poder viene del entrelazamiento" | No basta como explicación (§13.9) |
| "Ventaja cuántica = exponencial" | Muchos problemas admiten como máximo speedups polinomiales (§13.2) |

---

## Aplicaciones reales (verificadas)

| Área | Qué se hizo | Madurez |
|---|---|---|
| Física (Google, *Science* 2022) | Aprender de experimentos cuánticos con exponencialmente menos mediciones, 40 qubits | 🧪 ventaja demostrada |
| Materia condensada (ETH, *Nat. Commun.* 2022) | QCNN reconoce una fase topológica en 7 qubits | 🧪 |
| CERN (*PRR* 2021) | Kernel cuántico para eventos de Higgs, 15 qubits IBM | 🔬/🧪 ≈ clásico |
| Farmacéutica (*Nat. Biotech.* 2025) | QCBM + LSTM proponen inhibidores de KRAS; 2 de 15 activos en laboratorio | 🧪 debatido |
| Finanzas (HSBC + IBM, 2025) | "Hasta 34 %" mejor predicción de ejecución de bonos | 🧪 piloto |

**➜ Lo más sólido: datos que ya son cuánticos (§13.8).**

---

<!-- _class: lead -->

# Demo en vivo

1. Intuición en Quirk / IBM Composer
2. Clásico vs cuántico (simulador)
3. El ruido (copia de un chip IBM)
4. Hardware IBM

---

## Acto 2 · Clásico vs cuántico en *two moons*

![h:500 center](../results/figures/acto2_fronteras_moons.png)

<span class="small">L = 1 no alcanza (una sola frecuencia); L = 5 llega a 100 %, igual que el MLP y similar a la SVM. Sin ventaja cuántica, y está bien decirlo.</span>

---

## Kernel cuántico: el escalado importa

![w:950 center](../results/figures/kernel_matrices.png)

<span class="small">Ángulos grandes ⇒ estados casi ortogonales ⇒ kernel ≈ identidad ⇒ la SVM memoriza. Con escala 0.25: accuracy 0.73 → 0.93. Con más qubits esto se vuelve exponencial (Thanasilp et al. 2024).</span>

---

## Acto 3 · Shots y ruido

![w:520](../results/figures/shots_accuracy.png) ![w:420](../results/figures/acto3_ruido.png)

<span class="small">Con 1 shot la accuracy baja a ~92 %; con ≥256 shots se recupera. El circuito de 1 qubit no tiene compuertas de 2 qubits, así que es muy robusto al ruido de FakeFez (error medio en ⟨Z⟩ ≈ 0.017).</span>

---

## Acto 4 · Mapa de decisión medido en hardware IBM

![h:470 center](../results/figures/acto4_grilla_10x10_fake.png)

<span class="small">100 circuitos de 1 qubit · θ* entrenado en simulador · 1024 shots · coincide en el 99 % de la grilla con el ideal.</span>

---

## Extra · *Barren plateau*: por qué no hay VQCs de 100 qubits

![h:460 center](../results/figures/barren_plateau.png)

<span class="small">Con costo global y circuito profundo la varianza del gradiente se divide por ~4 con **cada qubit**; con costo local y poca profundidad cae mucho más lento (Cerezo et al. 2021).</span>

---

## Conclusiones

1. Un modelo QML es un **circuito con perillas**: codificar → rotar → medir → ajustar con un optimizador clásico.
2. Se apoya en lo básico del libro: Bloch, unitarias, medición y valor esperado.
3. **Funciona** a pequeña escala, incluso en hardware real.
4. **No hay hoy ventaja** en datos clásicos típicos: ruido, *shots*, carga de datos y *barren plateaus*.
5. Su terreno natural: **datos cuánticos** (química, materiales, sensores).

> *El QML hoy es como las redes neuronales de los 80: la idea funciona, el hardware aún no da la talla, y la pregunta abierta es en qué problemas vale la pena.*

---

<!-- _paginate: false -->

# ¿Preguntas?

**Repositorio:** código, notebooks y figuras reproducibles con
`uv sync && uv run python scripts/reproducir.py`

<span class="small">Referencias completas en `docs/referencias.md`.</span>
