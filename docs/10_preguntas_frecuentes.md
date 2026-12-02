# 10 · Preguntas frecuentes (preparación para la defensa)

Respuestas cortas para el bloque de preguntas. Entre paréntesis, la slide o el documento que la respalda.

## Sobre el proyecto

**¿Encontraron ventaja cuántica?**
No, y no la buscamos. El VQC de 1 qubit iguala a una red neuronal (1.00 de accuracy) con 18 parámetros contra 337, pero una SVM clásica logra lo mismo, más rápido y sin ruido. Esto coincide con Bowles, Ahmed y Schuld (2024). (Slides 24 y 27)

**¿Por qué un solo qubit?**
Por dos razones:
- La teoría de *data re-uploading* (Pérez-Salinas 2020) muestra que basta para aproximar funciones.
- No necesita compuertas de 2 qubits, que son la mayor fuente de error en el hardware actual. Por eso el modelo sobrevive casi intacto al ruido de FakeFez (error medio 0.017 en ⟨Z⟩). (Slides 13 y 25)

**¿Por qué no entrenan en la QPU?**
Por costo. Cada paso de gradiente con parameter-shift necesita 2 × 18 × 140 = 5 040 circuitos, y el Open Plan da 10 minutos cada 28 días. Por eso se entrena en el simulador y se envía al hardware solo el modelo congelado, como en Dutta et al. (2021). (Slide 15)

**¿Corrió en hardware real?**
Los resultados del repositorio usan FakeFez, una copia local del modelo de ruido de un IBM Heron. El mismo código corre en la QPU real con `scripts/reproducir.py --qpu` cuando hay cuenta; el notebook 99 lo intenta en vivo y, si no puede, usa FakeFez automáticamente. *(Actualizar esta respuesta si ya se ejecutó en la QPU real.)*

**¿Qué tan reproducible es?**
Totalmente. Las semillas son fijas y `uv run python scripts/reproducir.py` regenera todas las figuras y `results/metrics.json` en unos 90 segundos. Además, los tests verifican predicciones derivadas a mano: ⟨Z⟩ = cos x, el grado de Fourier ≤ L y que parameter-shift coincide con diferencias finitas.

## Sobre la teoría

**¿De dónde sale la no linealidad si la mecánica cuántica es lineal?**
La evolución unitaria es lineal en el estado (§5.1). Lo no lineal en el dato x aparece por dos vías:
- el dato entra como ángulo de rotación (senos y cosenos);
- al medir se aplica la regla de Born (|·|²).

**¿Por qué el modelo es una serie de Fourier?**
Cada rotación Rz(x) o Ry(x) aporta fases e^(±ix/2). Al repetir L veces, las frecuencias posibles son los enteros entre −L y L. Lo comprobamos: la frecuencia máxima medida fue exactamente L. (Slide 14)

**¿Qué es un barren plateau?**
Es un paisaje de costo casi plano: la varianza del gradiente decae exponencialmente con el número de qubits, así que el optimizador no sabe hacia dónde moverse. En nuestra simulación cae ~4 veces por cada qubit con costo global. Se mitiga con costos locales y circuitos poco profundos (Cerezo 2021). (Slide 20)

**¿El poder cuántico viene del entrelazamiento?**
No basta como explicación. El libro (§13.9) muestra que hay estados muy entrelazados que se pueden simular clásicamente, y también ventajas que no usan entrelazamiento.

**¿Qué diferencia hay entre un VQC y un kernel cuántico?**
- **VQC:** el circuito calcula la predicción y se entrenan sus ángulos.
- **Kernel:** el circuito solo calcula similitudes |⟨φ(x)|φ(x′)⟩|²; quien aprende es una SVM clásica, con un entrenamiento convexo.

Schuld (2021) muestra que ambos están relacionados: todo modelo lineal en el observable es un método de kernel.

**¿Por qué el kernel mejoró al escalar los datos?**
Con ángulos grandes, los estados de datos distintos quedan casi ortogonales y la matriz de kernel se acerca a la identidad: la SVM memoriza. Escalando ×0.25, la accuracy pasa de 0.73 a 0.93. Con más qubits este efecto es exponencial (*concentración del kernel*, Thanasilp 2024). (Slide 16)

## Sobre aplicaciones

**¿Dónde sí hay ventaja demostrada?**
En aprender a partir de datos cuánticos. Huang et al. (*Science*, 2022) mostraron, con hasta 40 qubits de Google, que se necesitan exponencialmente menos experimentos. (Slide 21)

**¿Y el caso de HSBC?**
Es un piloto industrial anunciado en un comunicado (2025) con una mejora de "hasta 34 %" frente a técnicas clásicas comunes. Es el mejor caso y no hay paper revisado por pares al momento de nuestra búsqueda; lo presentamos como piloto. (Slide 21)
