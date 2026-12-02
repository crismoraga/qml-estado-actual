# 09 · Guion de la presentación

Generado automáticamente desde las notas del orador de cada slide (`scripts/build_slides.py`).
Para cambiar el guion, editar el `<aside>` de la slide en `slides/deck/slides/` y volver a ejecutar el script.

| # | Slide | Presenta |
|---|---|---|
| 1 | QML hoy | Cristóbal |
| 2 | Seis partes, de la teoría al hardware real | Cristóbal |
| 3 | ¿Qué gana y qué pierde un modelo de machine learning si su “calculadora” es un circuito cuántico? | Cristóbal |
| 4 | Machine learning en una diapositiva | Karime |
| 5 | Un qubit es un punto sobre una esfera | Karime |
| 6 | n qubits viven en un espacio de dimensión 2ⁿ | Karime |
| 7 | Medir da un resultado; promediamos con shots | Karime |
| 8 | Las compuertas son rotaciones: las “perillas” del modelo | Karime |
| 9 | Un modelo cuántico = codificar los datos como rotaciones, aplicar rotaciones entrenables, medir y ajustar. | Karime → Cristóbal |
| 10 | ¿Datos clásicos o cuánticos? ¿Procesador clásico o cuántico? | Cristóbal |
| 11 | Cuatro familias de modelos cuánticos | Cristóbal |
| 12 | El lazo híbrido: el circuito calcula, lo clásico aprende | Cristóbal |
| 13 | Un clasificador de un solo qubit (L = 2) | Cristóbal |
| 14 | Repetir el dato agrega frecuencias: el modelo es una serie de Fourier | Cristóbal |
| 15 | Sin backpropagation: el gradiente se mide con la regla parameter-shift | Cristóbal |
| 16 | El kernel cuántico solo mide parecidos, y la escala de los datos importa | Cristóbal |
| 17 | Cuántico vs clásico: otra familia de funciones, otro costo | Karime |
| 18 | Ventajas y desventajas, con evidencia | Karime |
| 19 | Cinco mitos frecuentes, y lo que dice el libro | Karime |
| 20 | Barren plateaus: el gradiente desaparece al crecer el circuito | Karime |
| 21 | Lo más sólido aparece con datos que ya son cuánticos | Karime |
| 22 | De la esfera de Bloch a un procesador IBM | Cristóbal y Karime |
| 23 | Ver cómo el dato mueve al qubit | Karime |
| 24 | Mismos datos, siete modelos, una frontera cada uno | Cristóbal |
| 25 | Shots y decoherencia: lo que cambia en un chip real | Karime |
| 26 | El modelo congelado, evaluado en un backend IBM | Cristóbal |
| 27 | Cuatro números para recordar | Cristóbal |
| 28 | Conclusiones | Karime |
| 29 | “El QML de hoy es como las redes neuronales de los 80: la idea funciona, el hardware aún no da la talla, y la pregunta abierta es en qué problemas vale la pena.” | Karime |
| 30 | ¿Preguntas? | ambos |
| 31 | Referencias principales | — |

## 1. QML hoy
*Presenta: Cristóbal*

Cristóbal abre. Saludo y presentación de ambos. Frase de entrada: “Hoy vamos a responder una pregunta simple: ¿qué pasa si la calculadora de un modelo de machine learning es un circuito cuántico?”. Anunciar que la charla termina con una demo en vivo que corre en simulador y en hardware de IBM. Duración total objetivo: 25 minutos de exposición + 10 de demo. El dibujo de la derecha es una esfera de Bloch: la vamos a usar como hilo conductor.

## 2. Seis partes, de la teoría al hardware real
*Presenta: Cristóbal*

Cristóbal. Recorrer rápido las seis partes. Remarcar el reparto: Karime explica la base física (libro) y la comparación; Cristóbal explica los modelos y conduce la demo. La demo está en el bloque 5 y es en vivo, con respaldo pregrabado. Tiempo total ≈ 34 min.

## 3. ¿Qué gana y qué pierde un modelo de machine learning si su “calculadora” es un circuito cuántico?
*Presenta: Cristóbal*

Cristóbal. Dejar la pregunta en el aire unos segundos. Adelantar la tesis honesta de la charla: no venimos a vender ventaja cuántica, sino a mostrar qué se puede y qué no se puede hacer hoy. El libro (sección 13.1) presenta la “quantum learning theory” como un marco que une Shor, Grover y el aprendizaje de conceptos. Paso a Karime para los fundamentos.

## 4. Machine learning en una diapositiva
*Presenta: Karime*

Karime. Recordar el esquema de cualquier modelo de ML: un modelo con parámetros, un costo y un optimizador. La idea clave para toda la charla: en QML se reemplaza SOLO la caja 1 por un circuito cuántico. Por eso se habla de modelos “híbridos”: la parte cuántica calcula, la parte clásica aprende. Para entender esa caja necesitamos cuatro principios del libro.

## 5. Un qubit es un punto sobre una esfera
*Presenta: Karime*

Karime. Un qubit no es “0 y 1 a la vez” en sentido mágico: es un vector unitario en ℂ² (sección 2.2). Como la fase global no se puede observar (2.5.1), todos los estados posibles caben en la superficie de una esfera: la esfera de Bloch (2.5.2). Polo norte = |0⟩, polo sur = |1⟩, ecuador = superposiciones 50/50. Mensaje para lo que viene: entrenar un modelo cuántico de 1 qubit consiste en mover este punto con rotaciones hasta que la medición dé la respuesta correcta.

## 6. n qubits viven en un espacio de dimensión 2ⁿ
*Presenta: Karime*

Karime. Al juntar qubits, el espacio crece como producto tensorial (3.1.2–3.1.3): n qubits necesitan 2^n amplitudes complejas. Con 50 qubits ya no cabe en un computador normal (10^15 amplitudes × 16 bytes ≈ 18 PB). Esto es lo que se suele llamar “espacio de características enorme” en QML. Pero ojo: tener ese espacio no significa poder leerlo; al medir solo obtenemos un resultado (lo vemos en el principio 3). El entrelazamiento (3.2): el estado de Bell no se separa en dos qubits; en nuestros circuitos aparece con compuertas CZ.

## 7. Medir da un resultado; promediamos con shots
*Presenta: Karime*

Karime. Medir un qubit da 0 o 1 con probabilidades |a|² y |b|² (regla de Born, 2.3), y el estado colapsa. Un observable es un operador hermitiano (4.3); su valor esperado ⟨ψ|O|ψ⟩ es el promedio de muchas mediciones. Con O = Z queda ⟨Z⟩ = P(0) − P(1), un número entre −1 y 1: esa es la salida de nuestro modelo. Consecuencia práctica: una QPU nunca entrega ⟨Z⟩ exacto, solo una estimación con N shots y error ~1/√N. Con 1024 shots el error es ~3 centésimas. Esto vuelve en el Acto 3 de la demo.

## 8. Las compuertas son rotaciones: las “perillas” del modelo
*Presenta: Karime*

Karime. Entre mediciones, un estado solo puede evolucionar por transformaciones unitarias (5.1): son reversibles y conservan la norma. Las compuertas que usamos son rotaciones: Ry mueve el punto entre los polos (cambia las probabilidades) y Rz gira alrededor del eje vertical (cambia la fase relativa). Resultado clave del libro (5.4.1): cualquier compuerta de 1 qubit se escribe como Rz·Ry·Rz, así que 3 ángulos bastan para cualquier rotación. Con CNOT/CZ forman un conjunto universal (5.5). Los ángulos de estas rotaciones son exactamente los “pesos” θ que se entrenan.

## 9. Un modelo cuántico = codificar los datos como rotaciones, aplicar rotaciones entrenables, medir y ajustar.
*Presenta: Karime → Cristóbal*

Karime cierra la parte de fundamentos con esta frase, que resume todo. Cada principio cumple un rol: el qubit es el registro, el espacio 2^n es donde se representan los datos, la medición da la salida y las rotaciones son los pesos. Pasa la palabra a Cristóbal para ver qué modelos concretos se construyen con estas piezas.

## 10. ¿Datos clásicos o cuánticos? ¿Procesador clásico o cuántico?
*Presenta: Cristóbal*

Cristóbal. Antes de los modelos, un mapa. QML no es una sola cosa: depende de si los datos son clásicos o cuánticos y de si el procesador es clásico o cuántico. Nuestra demo es CQ: datos clásicos (puntos 2D) procesados por un circuito cuántico. Adelantar la conclusión: las ventajas que hoy están demostradas aparecen en QQ, cuando los datos ya son cuánticos (por ejemplo, salidas de un experimento). Volveremos a esto en aplicaciones.

## 11. Cuatro familias de modelos cuánticos
*Presenta: Cristóbal*

Cristóbal. Cuatro familias. (1) Variacionales: el análogo cuántico de una red neuronal; es el que vamos a mostrar en la demo. (2) Kernels: el circuito solo calcula similitudes entre datos y la SVM clásica hace el resto; también lo mostramos. (3) Generativos: la medición es un muestreo, así que el circuito “genera” datos; lo mencionamos porque se usó en el caso farmacéutico de aplicaciones. (4) Algoritmos con speedup teórico como HHL: necesitan computadores tolerantes a fallos, que aún no existen, y algunos fueron igualados por algoritmos clásicos (Ewin Tang, 2019).

## 12. El lazo híbrido: el circuito calcula, lo clásico aprende
*Presenta: Cristóbal*

Cristóbal. Recorrer el lazo de izquierda a derecha. (1) Un dato x, un punto en el plano escalado a ángulos. (2) Se codifica como rotaciones Ry(x0) y Rz(x1). (3) Se aplican rotaciones con parámetros entrenables θ. Los pasos 2 y 3 se repiten L veces: eso es data re-uploading. (4) Se mide ⟨Z⟩ y se convierte en probabilidad de clase 1 con la regla de Born. (5) Se calcula el costo contra la etiqueta real. (6) Un optimizador clásico actualiza θ y se vuelve a empezar. Lo cuántico solo calcula; el aprendizaje es clásico.

## 13. Un clasificador de un solo qubit (L = 2)
*Presenta: Cristóbal*

Cristóbal. Este es el circuito real que usamos, dibujado por Qiskit. Primero un bloque entrenable, luego L repeticiones de [bloque de datos + bloque entrenable]. Las barras naranjas separan las capas. Con L = 5 el modelo tiene 18 parámetros. Detalle importante para el hardware: es un circuito de un solo qubit, sin compuertas de 2 qubits, que son la principal fuente de error en los chips actuales. Por eso es ideal para correr en una QPU real. La idea viene del paper de Pérez-Salinas y coautores (2020), que demostró que un solo qubit con re-uploading es un clasificador universal.

## 14. Repetir el dato agrega frecuencias: el modelo es una serie de Fourier
*Presenta: Cristóbal*

Cristóbal. La pregunta natural: ¿cómo un circuito lineal (unitario) aprende fronteras curvas? Respuesta de Schuld, Sweke y Meyer (2021): cada vez que el dato entra como rotación aporta frecuencias ±1; con L repeticiones la salida es una serie de Fourier de grado L. Las perillas θ eligen los coeficientes. En el gráfico: con L = 1 la curva es una sola onda; con L = 5 aparecen formas mucho más ricas. Lo verificamos numéricamente: el espectro se corta exactamente en L. Hay incluso un test automático en el repositorio que lo comprueba.

## 15. Sin backpropagation: el gradiente se mide con la regla parameter-shift
*Presenta: Cristóbal*

Cristóbal. En una red neuronal el gradiente sale casi gratis con backpropagation. En un circuito cuántico no: no podemos guardar los estados intermedios porque medir los destruye y el teorema de no-cloning (5.1.1) impide copiarlos. La solución es la regla parameter-shift: corremos el circuito dos veces, con el parámetro desplazado en ±π/2, y la diferencia da el gradiente exacto. El precio: 2 circuitos por parámetro y por dato. Con nuestro modelo de 18 parámetros y 140 datos de entrenamiento son 5 040 circuitos por paso. Por eso la regla de oro del proyecto: se entrena en simulador, nunca en la QPU.

## 16. El kernel cuántico solo mide parecidos, y la escala de los datos importa
*Presenta: Cristóbal*

Cristóbal. Segunda familia que probamos. El circuito no clasifica: solo calcula qué tan parecidos son dos datos como el solapamiento de sus estados cuánticos. Esa matriz se la damos a una SVM clásica. Lo interesante que encontramos: si los ángulos son muy grandes, los estados quedan casi ortogonales, la matriz se parece a la identidad (todos los puntos “distintos de todos”) y la SVM memoriza. Escalando los datos por 0.25 la accuracy sube de 0.73 a 0.93. Con más qubits este problema es exponencial: se llama concentración del kernel (Thanasilp et al., 2024).

## 17. Cuántico vs clásico: otra familia de funciones, otro costo
*Presenta: Karime*

Karime retoma. La tabla resume en qué se parecen y en qué no. Puntos a destacar: (1) la no linealidad no viene de activaciones: la evolución cuántica es lineal, y lo no lineal viene de cómo se codifica el dato y de la regla de Born; (2) la salida nunca es exacta, siempre es una estimación con shots; (3) el gradiente es caro (2 circuitos por parámetro) y (4) aparece un problema que el ML clásico no tiene: los barren plateaus, que veremos en dos slides. Mensaje: no es “una red neuronal más rápida”, es otra familia de funciones con otro costo.

## 18. Ventajas y desventajas, con evidencia
*Presenta: Karime*

Karime. Ventajas reales: los modelos son muy compactos (lo vemos en la demo: 18 parámetros contra 337 de la red neuronal); el espacio de representación crece como 2^n; y con datos que ya son cuánticos hay una ventaja demostrada en Science 2022. Desventajas: barren plateaus (siguiente slide), el ruido del hardware actual sin corrección de errores, el costo de medir muchas veces y de cargar los datos, y el resultado más importante de la literatura reciente: en datos clásicos típicos, los modelos cuánticos no superan a los clásicos bien ajustados (Bowles, Ahmed y Schuld, 2024).

## 19. Cinco mitos frecuentes, y lo que dice el libro
*Presenta: Karime*

Karime. Cinco frases que se escuchan seguido y su corrección. La más importante: “prueba todas las respuestas a la vez”. El libro (7.1.2 y 7.6) explica que la superposición existe, pero al medir obtenemos un solo resultado; la ventaja aparece solo cuando un algoritmo hace interferir las amplitudes a propósito. Y el libro mismo (13.2 y 13.9) advierte que muchas aceleraciones son solo polinomiales y que no está claro de dónde viene el poder cuántico.

## 20. Barren plateaus: el gradiente desaparece al crecer el circuito
*Presenta: Karime*

Karime. Esta es la desventaja más importante de los modelos variacionales, y la medimos nosotros mismos. Tomamos circuitos al azar de 2 a 8 qubits y medimos cuánto varía el gradiente. Con costo global y circuito profundo, la varianza se divide por ~4 con cada qubit: el paisaje de costo se vuelve plano, un “plateau” estéril. Extrapolando, con 50 qubits haría falta un número astronómico de mediciones para ver hacia dónde bajar. El arreglo que propone la literatura (Cerezo et al., 2021): costos locales y circuitos poco profundos, que en nuestro experimento caen solo ÷1.6 por qubit. Por eso los modelos útiles hoy son pequeños.

## 21. Lo más sólido aparece con datos que ya son cuánticos
*Presenta: Karime*

Karime. Cinco casos reales, todos verificados con fuente primaria. Los dos primeros usan datos cuánticos (QQ) y son los más sólidos: Google demostró en Science 2022 una ventaja exponencial al aprender de experimentos cuánticos. Los tres siguientes usan datos clásicos: el CERN obtuvo un rendimiento similar al clásico; el caso farmacéutico logró 2 moléculas activas de 15, pero el aporte cuántico se debate; y el de HSBC es un piloto industrial con un “hasta 34 %” que es el mejor caso, sin paper revisado por pares. Ninguno está en producción. Esto coincide con el libro (13.8): la aplicación más natural de un computador cuántico es estudiar sistemas cuánticos. Paso a Cristóbal para la demo.

## 22. De la esfera de Bloch a un procesador IBM
*Presenta: Cristóbal y Karime*

Cristóbal anuncia la demo. Cuatro actos, de lo más intuitivo a lo más real. Explicar la regla de oro: entrenar en hardware sería carísimo (5 040 circuitos por paso), así que entrenamos en el simulador y solo enviamos al procesador real el modelo ya entrenado. Todo lo que depende de la nube tiene un resultado pregrabado como respaldo. Abrir ahora el notebook 99 y la pestaña de Quirk. Reparto sugerido: Karime conduce los Actos 1 y 3 (intuición y ruido); Cristóbal los Actos 2 y 4 (código y hardware).

## 23. Ver cómo el dato mueve al qubit
*Presenta: Karime*

Karime. Cambiar de pantalla a Quirk (pestaña ya abierta con el enlace L = 1). Mostrar la esfera de Bloch: el punto da vueltas a medida que avanza el “dato”. La barra de probabilidad sube y baja una vez por ciclo: una frecuencia. Abrir el enlace L = 3: el mismo dato entra tres veces con rotaciones fijas entre medio, y la probabilidad oscila más rápido y con formas más complejas. Frase: “Cada vez que el dato vuelve a entrar, el modelo gana una frecuencia; eso es data re-uploading”. Si no hay internet: volver a la slide de la serie de Fourier. Tiempo: 2 minutos.

## 24. Mismos datos, siete modelos, una frontera cada uno
*Presenta: Cristóbal*

Cristóbal. En el notebook 99 ejecutar la celda del Acto 2 (o mostrar esta figura). Leer las fronteras: la regresión logística solo traza una recta; SVM y MLP siguen las lunas. El VQC con L = 1 dibuja una sola onda y falla (0.78); con L = 3 mejora (0.95) y con L = 5 llega a 1.00 con solo 18 parámetros, igual que la red de 337. Mensaje honesto: la SVM clásica hace lo mismo, más rápido y sin ruido. No hay ventaja cuántica aquí, y eso es lo que dice la literatura. Tiempo: 3 minutos.

## 25. Shots y decoherencia: lo que cambia en un chip real
*Presenta: Karime*

Karime. Dos fuentes de error. Izquierda, el muestreo: con 1 shot por punto la accuracy baja a 0.92; desde 256 shots se recupera el 100 %. Es el 1/√N del principio 3. Derecha, la decoherencia (10.4.4): evaluamos el mismo modelo con FakeFez, que copia el ruido real de un chip IBM Heron. Los puntos caen casi sobre la diagonal: error medio 0.017 y la accuracy sigue en 1.00. ¿Por qué tan robusto? Porque el circuito es de 1 qubit, sin compuertas de 2 qubits, que son la principal fuente de error. En vivo: ejecutar la celda del Acto 3 del notebook 99 (unos 10 segundos). Tiempo: 2 minutos.

## 26. El modelo congelado, evaluado en un backend IBM
*Presenta: Cristóbal*

Cristóbal. Izquierda, el resultado pregrabado: el mapa de decisión del modelo ya entrenado, medido punto por punto (100 circuitos, 1024 shots cada uno). Coincide con el simulador en el 99 % de la grilla. [Si ya se corrió en QPU real: reemplazar la imagen por results/figures/acto4_grilla_10x10_qpu.png y decir el nombre del procesador.] Derecha, en vivo: ejecutar la celda “Job en vivo” del notebook 99. Mostrar el backend elegido, el id del job y la predicción vs la etiqueta real de 16 puntos. Si la cola de IBM tarda, seguir con la siguiente slide y volver al final. Tiempo: 3 minutos.

## 27. Cuatro números para recordar
*Presenta: Cristóbal*

Cristóbal cierra la demo con cuatro números. 18 contra 337: el modelo cuántico es muy compacto. L igual a la frecuencia máxima: la teoría de Fourier se cumple exacto. 99 %: el modelo sobrevive al ruido de hardware real. ÷4: el límite que impide escalar estos modelos. Todo está en results/metrics.json y se regenera con un comando. Paso a Karime para las conclusiones.

## 28. Conclusiones
*Presenta: Karime*

Karime. Cinco conclusiones, una por parte de la charla. Las dos primeras son de comprensión: qué es un modelo QML y en qué principios se apoya. La tercera es lo que demostramos: funciona con el ruido realista de un chip IBM (FakeFez) y el mismo código corre en la QPU real. La cuarta es la postura honesta: hoy no supera al ML clásico en datos clásicos. La quinta mira hacia adelante: donde los datos ya son cuánticos, las ventajas sí están demostradas.

## 29. “El QML de hoy es como las redes neuronales de los 80: la idea funciona, el hardware aún no da la talla, y la pregunta abierta es en qué problemas vale la pena.”
*Presenta: Karime*

Karime. Frase de cierre (es nuestra, no una cita textual de otro autor). Dejarla unos segundos. Rematar con la respuesta del proyecto a la pregunta guía del inicio: el QML vale la pena donde los datos ya son cuánticos.

## 30. ¿Preguntas?
*Presenta: ambos*

Ambos. Agradecer y abrir preguntas. Preguntas probables y respuesta corta (más en docs/09_preguntas_frecuentes.md): ¿Hay ventaja cuántica en su demo? No, y no la buscamos; igualamos a modelos clásicos con muchos menos parámetros. ¿Por qué 1 qubit? Porque no tiene compuertas de 2 qubits (las más ruidosas) y la teoría de re-uploading dice que basta para aproximar funciones. ¿Por qué no entrenar en la QPU? Por costo: 5 040 circuitos por paso. ¿Qué es un barren plateau? Un paisaje de costo plano donde el gradiente es exponencialmente pequeño.

## 31. Referencias principales
*Presenta: —*

Slide de respaldo para preguntas. La lista completa, con DOIs, está en docs/referencias.md del repositorio.
