# Informe de diagnóstico de registros administrativos misionales
## Agencia Nacional de Infraestructura — ANI

**Fecha del ejercicio:** 22 de septiembre de 2026 (corte del inventario)
**Marco aplicado:** Metodología de Diagnóstico de los Registros Administrativos para su aprovechamiento estadístico (DANE – DIRPEN, julio de 2018), Lineamientos para el proceso estadístico en el SEN v2.0 y criterios de la Política de Gestión de la Información Estadística (MIPG).
**Instrumento:** `matriz/2026_09_22_inventario_registros_administrativos_misionales.xlsx`
**Universo analizado:** 12 registros administrativos misionales, 30 acciones de fortalecimiento formuladas.

> **Advertencia de alcance.** Este informe es un **borrador técnico de experto** construido con evidencia documental pública de la ANI (fichas metodológicas y manuales de la OETR, informes de difusión y de rendición de cuentas, normograma del sector) y con los lineamientos del DANE. Las valoraciones de condiciones y atributos deben **validarse contra la documentación interna del área responsable** (Anexo A del DANE) antes de su formalización. Cada registro declara su nivel de certeza en la columna de observaciones del inventario.

---

## 1. Resultado general

| Indicador | Valor |
|---|---|
| Registros inventariados | 12 |
| Cumplimiento promedio de las 13 condiciones técnicas mínimas | **61,5 %** |
| Índice de Calidad Estadística promedio | **57,5 / 100** |
| Registros aptos para uso estadístico (IC ≥ 70) | 3 |
| Registros que requieren mejoras (40 ≤ IC < 70) | 8 |
| Registros no aptos (IC < 40) | 1 |
| Acciones de fortalecimiento formuladas | 30 |

**Lectura de conjunto.** La ANI tiene un registro de clase mundial (tráfico y recaudo, IC 91,7) que convive con un conjunto de registros de alta pertinencia y baja madurez técnica. El promedio de 57,5 no describe una entidad con problemas de captura de información —la información se produce y es abundante— sino una entidad que **no ha convertido sus datos de operación en registros diseñados para uso estadístico**. La brecha es de normalización, documentación y consolidación, no de generación del dato.

Ese diagnóstico tiene una consecuencia estratégica precisa: **las mejoras de mayor retorno son de bajo costo tecnológico**. Diccionarios de datos, catálogos de clasificaciones, fechas de corte y reglas de validación son intervenciones documentales y de proceso, no grandes desarrollos. La entidad no necesita un nuevo sistema de información; necesita gobernar estadísticamente el que ya tiene.

---

## 2. Matriz de resultados por registro

| ID | Registro | Cond. mínimas | IC | Nivel | IP | Prioridad | Intervención |
|---|---|---|---|---|---|---|---|
| RA-01 | Tráfico, tarifas y recaudo en peajes (SIAC 7 / ANIscopio) | 100 % | **91,7** | Apto | 73,3 | P2 | Consolidación |
| RA-02 | Contratos de concesión y APP (expediente contractual) | 46,2 % | 56,7 | Requiere mejoras | **76,5** | **P1** | Quick win |
| RA-03 | Inventario de estaciones de peaje y conteo | 84,6 % | 88,3 | Apto | 67,9 | P2 | Consolidación |
| RA-04 | Recaudo de peaje y contribuciones (FSV y sobretasas) | 76,9 % | 78,3 | Apto | 68,5 | P2 | Consolidación |
| RA-05 | Aforos y conteo vehicular | 38,5 % | 56,7 | Requiere mejoras | **75,0** | **P1** | Quick win |
| RA-06 | Gestión predial (adquisición y liberación de predios) | 46,2 % | 46,7 | Requiere mejoras | 72,4 | P2 | Quick win |
| RA-07 | Informes de interventoría y supervisión contractual | 46,2 % | 40,0 | Requiere mejoras | 65,5 | P2 | Proyecto estratégico |
| RA-08 | Banco de proyectos y proyectos en estructuración | 69,2 % | 61,7 | Requiere mejoras | 70,1 | P2 | Quick win |
| RA-09 | Siniestralidad vial en corredores concesionados | 61,5 % | 43,3 | Requiere mejoras | **75,0** | **P1** | Proyecto estratégico |
| RA-10 | Inventario de activos (red, puentes, túneles) | 53,8 % | 40,0 | Requiere mejoras | 68,5 | P2 | Quick win |
| RA-11 | Mano de obra local y retornos socioeconómicos | 46,2 % | 36,7 | No apto | 66,4 | P2 | Proyecto estratégico |
| RA-12 | Garantías, pólizas y compromisos contractuales | 69,2 % | 50,0 | Requiere mejoras | 58,2 | P3 | Mejora táctica |

**Cálculos.** IC = Σ (puntaje/3 × peso) × 100, con pesos 20/15/15/15/15/10/10 para los siete atributos. IP = 0,35·potencial + 0,15·demanda + 0,25·factibilidad + 0,25·(100 − IC). El detalle por atributo y por condición está en las hojas `2_Condiciones`, `3_Calidad` y `4_Priorizacion`.

---

## 3. Cartera priorizada: dónde poner el esfuerzo

### Prioridad 1 — Intervención inmediata

**RA-02 · Registro de contratos de concesión y APP (IP 76,5)**
Es el registro de mayor potencial estadístico de la Agencia: un marco de proyectos de infraestructura capaz de alimentar la medición de inversión comprometida, la distribución territorial del gasto y la composición modal del programa concesionado. Hoy es un expediente jurídico, no una base de datos: no tiene diccionario (C3, C10), no tiene periodicidad (C4), no usa clasificaciones (C5, C6) y no consolida avance físico y financiero. La intervención es de normalización documental y adopción de DIVIPOLA y de la clasificación modal del Ministerio de Transporte. **Es el quick win de mayor retorno**: alta factibilidad porque el dato ya existe en el expediente y en SECOP II.

**RA-05 · Aforos y conteo vehicular (IP 75,0)**
Registro de enorme valor estratégico —habilita la modelación de demanda para estructurar nuevos proyectos y permite contrastar el tráfico facturado en peajes— con la peor calidad técnica del inventario junto con RA-11: 38,5 % de condiciones mínimas. No hay clasificación vehicular única (C6), ni instructivo común (C8), ni herramienta única de captura (C9), ni base consolidada (C11-C13). Cada interventoría mide con su propio método y esa heterogeneidad se confunde con variación real del tráfico. **El riesgo mayor es de irreversibilidad**: la serie histórica vive en contratos de interventoría y se pierde al terminarlos.

**RA-09 · Siniestralidad vial en corredores concesionados (IP 75,0)**
El registro de mayor valor público del inventario, porque se refiere a la vida y la salud de los usuarios de la vía y responde a los ODS 3.6 y 11.2 y al Plan Nacional de Seguridad Vial. Su calidad es de 43,3: las definiciones de siniestro y de víctima no están armonizadas entre la interventoría, los organismos de tránsito y el sector salud; no se usa CIE-10; no hay control de subregistro; y no existe base consolidada. Se clasifica como **proyecto estratégico** porque su factibilidad depende de terceros (ANSV, tránsito, Medicina Legal) y exige convenio interinstitucional, no solo trabajo interno.

### Prioridad 2 — Plan de fortalecimiento

**RA-06 · Gestión predial (72,4).** La gestión predial es uno de los determinantes más frecuentes del atraso de los proyectos y hoy se documenta en fichas y actas, no en una base de datos. Migrar del expediente a una base estructurada con estados normalizados convierte un indicador hoy cualitativo en una herramienta de alerta temprana de cronograma. **RA-08 · Banco de proyectos (70,1).** Registro relativamente maduro cuya limitación es de homologación de estados con el banco nacional de proyectos y de trazabilidad de las estimaciones de costo; con ajustes acotados cruza el umbral de aptitud. **RA-04 · Recaudo y contribuciones (68,5).** Dato financiero confiable pero sin separación de conceptos, lo que impide aislar el recaudo propio de la concesión de la contribución al Fondo de Seguridad Vial. **RA-10 · Inventario de activos (68,5).** Alto valor para medir acervo de capital; su componente SIG ya existe y es el punto de partida. **RA-03 · Directorio de estaciones (67,9).** Aunque es el segundo mejor registro del inventario, su formalización como marco estadístico es la acción de mayor apalancamiento: habilita la explotación de RA-01, RA-04 y RA-05. **RA-11 · Mano de obra local (66,4).** Requiere clasificaciones estándar (CIUO-08, CINE-2011) y verificación contra seguridad social. **RA-07 · Informes de interventoría (65,5).** De bajo valor propio pero fuente indispensable de variables de ejecución para RA-02.

### Prioridad 3 — Mejora incremental

**RA-12 · Garantías y pólizas (58,2).** Registro con bajo potencial estadístico y alto valor de control. Su mejora se justifica por gestión del riesgo contractual —alertas de vencimiento— y no por producción estadística.

---

## 4. Hallazgos transversales

Estos patrones se repiten en la mayoría de los registros y son la causa raíz de la brecha agregada. Atenderlos por política institucional rinde más que doce intervenciones aisladas.

**4.1. Ausencia de diccionarios de datos (C10).** Únicamente RA-01 lo acredita. Sin diccionario no hay reproducibilidad: cada consulta depende de la lectura del documento original y dos analistas obtienen resultados distintos. Es la brecha más extendida y la más barata de cerrar.

**4.2. Periodicidad declarada sin calendario (C4, AT3).** La mayoría de los registros declara una frecuencia (mensual, trimestral, eventual) pero no tiene fecha de corte ni calendario publicado. Toda serie temporal se construye con rezagos heterogéneos y deja de ser comparable entre vigencias.

**4.3. Clasificaciones propias en lugar de estándares (C6, AT5).** Categorías vehiculares, estados prediales, tipologías de activos, amparos y ocupaciones se definen por contrato. El resultado es que la entidad puede describir cada proyecto pero **no puede agregar su propio universo**: no hay cifra institucional de kilómetros, predios, activos ni empleo comparable entre corredores.

**4.4. El expediente como sustituto de la base de datos (C11).** En RA-02, RA-06, RA-07 y RA-10 la unidad de archivo es el documento y no el registro. La información existe, es verificable y está completa, pero no es explotable: consolidarla exige trabajo manual y es propensa a error.

**4.5. Dependencia de terceros sin instrumento de control (AT6, AT7).** Donde el dato lo produce un concesionario o una interventoría —aforos, siniestralidad, mano de obra, tráfico—, la validación depende del reportante. Sin cruce contra una fuente independiente (recaudo electrónico, PILA, registros de tránsito), la entidad no puede estimar el error de su propio dato.

**4.6. Riesgo de pérdida de la serie histórica (C13).** Los registros alimentados por interventorías no tienen garantizada su conservación institucional al terminar los contratos. Es un riesgo de irreversibilidad que debe atenderse con independencia de las demás acciones.

---

## 5. Plan de acción recomendado (secuencia de implementación)

**Corto plazo (primer semestre).** Constituir el comité de registros administrativos con las áreas responsables; adoptar por acto administrativo la política interna de gestión estadística de registros; iniciar RA-02 y RA-05 con diccionario de datos y clasificación única; formalizar RA-03 como marco estadístico; suscribir el convenio con ANSV y Medicina Legal para RA-09.

**Mediano plazo (segundo semestre).** Consolidar bases únicas de RA-02, RA-05, RA-06 y RA-10; adoptar DIVIPOLA y clasificaciones estándar de forma transversal; implementar cortes trimestrales con calendario publicado; ejecutar el cruce de recaudo contra fuente transaccional en RA-01 y el cruce con PILA en RA-11.

**Largo plazo (siguiente vigencia).** Integrar RA-01, RA-03, RA-04 y RA-05 en un sistema de estadísticas de tráfico y recaudo con marco estadístico formal; publicar un tablero de siniestralidad por corredor; incorporar los registros fortalecidos al inventario del SEN y reportar el avance de la política de gestión de la información estadística en el FURAG.

---

## 6. Registros candidatos a uso estadístico oficial

Una vez ejecutadas las acciones de prioridad 1 y 2, tres registros tienen condiciones para incorporarse al inventario de operaciones estadísticas del SEN como fuente de estadística oficial o experimental:

| Registro | Uso estadístico habilitado | Requisito previo |
|---|---|---|
| RA-01 + RA-05 | Estadísticas de tráfico y recaudo con marco de estaciones y clasificación única | Clasificación vehicular homologada y base única de aforos |
| RA-02 + RA-08 | Marco de proyectos de infraestructura e indicadores de inversión | Diccionario, tabla maestra y homologación de estados |
| RA-09 | Indicador de siniestralidad en corredores concesionados (ODS 3.6) | Definiciones armonizadas y convenio interinstitucional |

---

## 7. Trazabilidad metodológica

| Elemento del informe | Hoja del libro | Instrumento DANE de referencia |
|---|---|---|
| Inventario y caracterización general | `1_Inventario` | Anexo A (listado de evidencias) y formulario de características técnicas |
| 13 condiciones técnicas mínimas | `2_Condiciones` | Anexo C, secciones de sustento normativo, diseño y procesamiento |
| Atributos de calidad estadística | `3_Calidad` | Ficha de revisión de calidad de la base de datos y criterios de calidad (DANE, 2012) |
| Priorización | `4_Priorizacion` | Criterios de identificación de potencial estadístico (Lineamientos SEN v2.0) |
| Plan de mejoramiento | `5_Plan_Mejora` | Etapa 3 de la metodología: conclusiones y recomendaciones |
| Tablero de resultados | `6_Resumen` | Consolidación del informe de diagnóstico |
| Diccionario del instrumento | `7_Diccionario` | Modelo de diccionario de datos (Anexo D) |
