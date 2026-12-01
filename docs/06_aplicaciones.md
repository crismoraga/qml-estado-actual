# 06 · Aplicaciones reales (POR VERIFICAR)

> ⚠️ **Este documento es una plantilla.** Cada fila es una *línea candidata* que hay que confirmar con una fuente primaria (paper, comunicado oficial) **antes** de ponerla en una slide. No se copian cifras de memoria. Responsable: semana 3 ([08_cronograma.md](08_cronograma.md)).

Escala de madurez: 🔬 investigación (simulación o paper) · 🧪 prototipo en hardware real · 🏭 producción.

Ancla del libro: §13.8 (p. 325): la aplicación más natural de un computador cuántico es simular y analizar sistemas cuánticos.

| Área | Qué se hace con QML | Tipo de datos | Madurez esperada | Fuente a confirmar | ✅ |
|---|---|---|---|---|---|
| Química y materiales | Clasificar fases de la materia o aprender propiedades de estados cuánticos | Cuánticos (QQ) | 🔬/🧪 | Huang et al. 2022 *Science* (aprendizaje a partir de experimentos cuánticos); Cong, Choi, Lukin 2019 (QCNN) | ☐ |
| Física de altas energías | Clasificar eventos de colisiones (señal vs fondo) con VQC/QSVC | Clásicos (CQ) | 🔬/🧪 | CERN openlab / Quantum Technology Initiative; Wu et al. 2021 (Higgs con QSVM) | ☐ |
| Finanzas | Pilotos de clasificación/predicción (riesgo, trading) con hardware IBM | Clásicos (CQ) | 🧪 (pilotos) | Anuncio HSBC + IBM sobre trading de bonos (2025): **verificar alcance real y si hubo ventaja** | ☐ |
| Farmacéutica | Modelos generativos y de propiedades moleculares | Mixtos | 🔬 | Buscar colaboraciones industria–IBM/Google con resultados publicados | ☐ |
| Detección de anomalías | Kernels cuánticos para datos de sensores o ciberseguridad | Clásicos (CQ) | 🔬 | Buscar paper con hardware real | ☐ |
| Sensores cuánticos | Procesar directamente la salida cuántica de un sensor | Cuánticos (QQ) | 🔬 | Huang et al. 2022; buscar revisiones recientes de *quantum sensing + ML* | ☐ |

## Cómo presentarlo (2 min)

1. Una slide con 3–4 casos ya verificados, cada uno con su sello de madurez.
2. Una frase de honestidad: *"Casi todo está en investigación o piloto; la promesa más sólida está en los datos cuánticos."*
3. Cita al libro §13.8.

## Checklist de verificación por caso

- [ ] Fuente primaria (DOI, arXiv o comunicado oficial), no blog de terceros.
- [ ] ¿Corrió en hardware real o solo en simulación?
- [ ] ¿Comparó contra un baseline clásico fuerte?
- [ ] ¿Afirma ventaja? ¿De qué tipo y con qué evidencia?
