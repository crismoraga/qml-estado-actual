# 06 · Aplicaciones reales (verificadas)

Escala de madurez: 🔬 investigación (teoría o simulación) · 🧪 prototipo en hardware real · 🏭 producción. **Ningún caso de QML está hoy en producción.**

Ancla del libro: §13.8 (p. 325). La aplicación más natural de un computador cuántico es simular y analizar sistemas cuánticos. Por eso los resultados más sólidos son con **datos cuánticos**.

Fuentes revisadas en diciembre de 2026 (resúmenes, comunicados oficiales y páginas de los papers).

| # | Área | Qué se hizo | Modelo | Hardware | Madurez | Fuente |
|---|---|---|---|---|---|---|
| 1 | **Física / datos cuánticos** | Un agente cuántico aprende propiedades de sistemas físicos con *exponencialmente menos experimentos* que uno clásico. A tamaño 20, ~10.000 veces menos mediciones para el 70 % de precisión | Aprendizaje con memoria cuántica | Google Sycamore, hasta 40 qubits y 1300 compuertas | 🧪 (ventaja demostrada, pero en tareas de aprendizaje *sobre datos cuánticos*) | Huang et al., *Science* 376, 1182 (2022), doi:10.1126/science.abn7293 · [arXiv:2112.00778](https://arxiv.org/abs/2112.00778) |
| 2 | **Materia condensada** | Una red neuronal convolucional cuántica (QCNN) reconoce una fase topológica (SPT) con mayor fidelidad que medir directamente el parámetro de orden | QCNN (Cong, Choi, Lukin, 2019) | Procesador superconductor de 7 qubits (ETH Zürich) | 🧪 | Herrmann et al., *Nature Communications* 13 (2022), doi:10.1038/s41467-022-31679-5 |
| 3 | **Física de altas energías (CERN)** | Clasificar eventos ttH (Higgs + par de quarks top) vs fondo con un kernel cuántico. Con 15 qubits y 100 eventos, el hardware IBM se acerca al simulador ideal | QSVM / kernel cuántico | IBM, 15 qubits | 🔬/🧪 (prueba de principio; rendimiento similar al clásico) | Wu et al., *Phys. Rev. Research* 3, 033221 (2021) · [arXiv:2104.05059](https://arxiv.org/abs/2104.05059) |
| 4 | **Farmacéutica** | Un modelo generativo híbrido (QCBM como "prior" + LSTM clásica) propone inhibidores de KRAS: de 15 moléculas sintetizadas, 2 mostraron actividad experimental | QCBM + LSTM | Hardware cuántico en el entrenamiento (muestras por época) | 🧪 (el aporte cuántico frente al clásico se debate) | Ghazi Vakili et al., *Nature Biotechnology* (2025), doi:10.1038/s41587-024-02526-3 · [arXiv:2402.08210](https://arxiv.org/abs/2402.08210) |
| 5 | **Finanzas** | HSBC + IBM: un flujo híbrido cuántico-clásico mejoró **hasta 34 %** la predicción de si una orden de bonos corporativos europeos se ejecuta al precio cotizado, frente a técnicas clásicas comunes | Híbrido (features generadas en la QPU + modelo clásico) | IBM Quantum Heron | 🧪 (piloto; "hasta" es el mejor caso; sin paper revisado por pares al momento de la búsqueda) | [Comunicado HSBC (25-09-2025)](https://www.hsbc.com/news-and-views/news/media-releases/2025/hsbc-demonstrates-worlds-first-known-quantum-enabled-algorithmic-trading-with-ibm) · [Blog IBM](https://www.ibm.com/quantum/blog/hsbc-algorithmic-bond-trading) |

## Cómo presentarlo (2 min, 1 slide)

1. Una fila por caso: **área · qué hizo · sello de madurez**.
2. Mensaje: *"Las ventajas demostradas aparecen con **datos cuánticos** (casos 1–2). Con datos clásicos (casos 3–5) hay pilotos prometedores, pero sin ventaja clara y general."* Esto coincide con Bowles et al. (2024) y con el libro (§13.2, §13.8).
3. Matices honestos:
   - Caso 4: el aporte del QCBM frente a un modelo clásico equivalente se discute en comentarios posteriores.
   - Caso 5: es un resultado de la industria, con un "hasta 34 %" frente a métodos "comunes", no frente al mejor clásico posible.

## Checklist de verificación (completado)

- [x] Fuente primaria (DOI, arXiv o comunicado oficial)
- [x] Indicado si corrió en hardware real
- [x] Indicado si hubo comparación con lo clásico y su resultado
- [x] Matices y críticas anotados
