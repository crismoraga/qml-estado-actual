# 05 · Ventajas, desventajas y mitos

Postura del proyecto: **honesta y basada en evidencia**. No buscamos demostrar ventaja cuántica sino explicar qué se sabe hoy.

## Ventajas (reales o potenciales)

1. **Modelos compactos.** Un solo qubit con L capas de re-uploading aproxima funciones como una serie de Fourier de grado L con solo 3(L+1) parámetros (Pérez-Salinas 2020; Schuld 2021). *Lo mostramos en el Acto 2.*
2. **Datos cuánticos.** Si los datos ya son estados cuánticos (salidas de un experimento o de un sensor, moléculas), el modelo cuántico los procesa sin tener que medirlos y reconstruirlos, algo exponencialmente costoso (Huang et al., 2022, *Science*). Conecta con §13.8: simular sistemas cuánticos es la aplicación más natural.
3. **Espacio de características enorme.** n qubits → espacio de dimensión 2ⁿ (§3.1.3): permite kernels que, en ciertos problemas *construidos a propósito*, son difíciles de calcular clásicamente (Liu, Arunachalam, Temme, 2021).
4. **Muestreo nativo** (modelos generativos): la medición *es* un muestreo de la distribución del modelo.

## Desventajas (lo que limita hoy)

1. **Barren plateaus.** Al crecer n o la profundidad, el gradiente se vuelve exponencialmente pequeño y no se puede entrenar (McClean 2018). Mientras más expresivo el circuito, más plano el paisaje (Holmes 2022). *Gráfico opcional en la demo.*
2. **Ruido (NISQ).** La decoherencia (§10.4.4) y los errores de compuerta degradan la salida; sin corrección de errores (§11–12) la profundidad útil es baja. *Acto 3.*
3. **Costo del muestreo.** Cada valor esperado requiere miles de shots; cada gradiente, 2 circuitos por parámetro.
4. **Cuello de botella de la carga de datos.** Cargar datos clásicos grandes en estados cuánticos es caro y puede comerse cualquier ventaja.
5. **Benchmarks.** En estudios sistemáticos sobre datos clásicos, los modelos QML no superan a modelos clásicos bien ajustados (Bowles, Ahmed, Schuld, 2024).
6. **Descuantización.** Algunos speedups teóricos tienen algoritmos clásicos equivalentes (Tang 2019).

## Mitos frecuentes y su corrección

| Mito | Realidad | Ancla |
|---|---|---|
| "El computador cuántico prueba todas las respuestas a la vez" | La superposición existe, pero al medir se obtiene **un** resultado; la ventaja exige interferencia diseñada | §7.1.2, §7.6 |
| "QML ya le gana al ML clásico" | No hay evidencia en datos clásicos típicos | Bowles 2024 |
| "Más qubits = mejor modelo" | Más qubits suele significar más barren plateaus y más ruido | McClean 2018 |
| "El poder viene del entrelazamiento" | No basta: hay ventajas sin entrelazamiento y estados muy entrelazados simulables clásicamente | §13.9 |
| "Ventaja cuántica = exponencial" | Muchos problemas admiten como máximo speedups polinomiales | §13.2, §9.3 |

## Frase de cierre sugerida

> "El QML de hoy es como las redes neuronales de los 80: la idea funciona a pequeña escala, el hardware aún no da la talla, y la pregunta abierta es *en qué problemas* vale la pena."
