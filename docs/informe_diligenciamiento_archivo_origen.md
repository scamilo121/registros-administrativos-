# Diligenciamiento del archivo original
## «2026 09 22 Inventario de registros administrativos misionales.xlsx»

**Entidad:** Agencia Nacional de Infraestructura — ANI
**Archivo diligenciado:** `2026 09 22 Inventario de registros administrativos misionales.xlsx` (el archivo de origen, modificado en sitio)
**Metodología aplicada:** «Inventario, diagnóstico y fortalecimiento de los registros administrativos misionales» (ANI, noviembre de 2026), ruta de 11 pasos en tres fases, sobre la Metodología de Diagnóstico de los Registros Administrativos del DANE (DIRPEN, 2018).
**Respaldo del original intacto:** `respaldo/2026 09 22 Inventario de registros administrativos misionales (original).xlsx`

---

## 1. Qué se modificó y qué se preservó

El diligenciamiento se hizo **dentro del archivo de origen**, sin crear un libro paralelo.

### Se diligenció
- **Columnas C18 a C40** (S a AO) de la hoja `Inventario inicial RA`, para **49 registros administrativos priorizados**. Se completaron los campos vacíos y se corrigieron los que contradecían el contenido del registro.
- Se agregaron **dos hojas nuevas** al mismo libro:
  - `Diagnóstico RA (DANE)` — 13 condiciones técnicas mínimas, indicadores de calidad, potencial de aprovechamiento, condiciones de uso, índice de priorización, ranking y conclusión por registro.
  - `Plan de fortalecimiento RA` — 25 acciones con producto verificable, responsable, plazo, recurso e indicador.
- Se incorporaron **listas desplegables** en las columnas de dominio cerrado (C18 área, C20 modo, C30 frecuencia, C31/C32/C35/C37/C38 SI/NO) para cerrar la heterogeneidad del levantamiento.

### Se preservó sin alteración
| Elemento | Verificación |
|---|---|
| Tabla estructurada `Tabla1` (B14:AO347) | Se mantiene la referencia y el autofiltro |
| Fórmulas `TODAY()` de las columnas O a R | 235 fórmulas intactas (días y meses transcurridos) |
| Hoja `Instructivo` | Sin cambios |
| Fila de encabezados (13-14) y convención de colores | Sin cambios |
| Estilos, anchos de columna y altos de fila | Sin cambios |
| Columnas A a R y AP a AW | **0 celdas alteradas** (verificado celda por celda contra el original) |
| Campos con nombre de persona (C25 vicepresidente, C27 director, C28 responsable) | No se sobrescribieron |

> Verificación automática ejecutada: 0 celdas alteradas fuera de S..AO; los 49 registros modificados corresponden exactamente al conjunto priorizado; el ranking es coherente con el índice de priorización.

---

## 2. Estado del inventario: el hallazgo que ordena todo lo demás

| Indicador | Valor |
|---|---|
| Documentos y registros revisados | 332 |
| Identificados como registro administrativo (RA = SI) | 158 |
| Documentos que no son RA | 170 |
| Con caracterización completa (≥12 de 14 campos) | 58 |
| Con caracterización parcial (5 a 11 campos) | 18 |
| **Sin caracterización (<5 campos)** | **82** |
| Completitud promedio de la caracterización | **48,1 %** |

**La mitad del inventario está identificada pero no descrita.** El paso 3 de la ruta metodológica está cumplido —los registros están inventariados—, pero el paso 6 (caracterización) apenas comienza. La consecuencia práctica es incómoda: cualquier priorización que se haga hoy sobre el inventario completo hereda ese sesgo, porque solo se puede diagnosticar lo que se ha descrito.

Por eso este diligenciamiento prioriza dos cosas a la vez: **completar la caracterización de los 49 registros con mayor potencial** y **dejar el diagnóstico y el plan listos** para que las áreas responsables puedan réplica el método sobre los 82 pendientes.

---

## 3. Hallazgos del levantamiento que conviene corregir

**3.1. La familia SIAC se levantó incompleta.** De los diez formatos SIAC de la matriz, solo cuatro se marcaron como RA y únicamente dos tienen caracterización. El **SIAC 7 —tráfico, tarifas y recaudo— no figura como registro**, aunque es la fuente de la Operación Estadística de Tráfico y Recaudo del modo carretero, la operación estadística más madura de la entidad. Es la omisión más costosa del inventario.

**3.2. Metadatos que se contradicen con el contenido.** El «Informe de Ejecución de Recursos Públicos» (#314) declaraba cobertura «NO», desagregación «NA» y uso estadístico «NA», cuando contiene valores de aportes y retribución por proyecto. Corregido en este diligenciamiento: es un registro de Prioridad 1 que estaba invisible por sus propios metadatos.

**3.3. Ningún registro acredita diccionario de datos** (condición C10 del DANE). Es la brecha más extendida y la más barata de cerrar: no requiere tecnología, requiere documentación.

**3.4. Catalogación heterogénea que distorsiona las cifras.** «Técnico» / «Tecnica» / «Tecnico»; «Aeropuertos» / «Aeroportuario» / «Aeroportuarios»; frecuencias como «Eventul», «Profesional técnico» o «Reversión». Agregar por área o por modo con esos valores produce cifras falsas. Se normalizaron en los 49 registros diligenciados y se fijaron listas desplegables para el resto.

**3.5. Campos usados para otro fin.** En el registro #3 el campo «nombre» contiene la URL del PDF; 34 registros tienen el objetivo diligenciado como «NO» y 204 como «NA»; 86 registros no tienen dependencia responsable.

---

## 4. Resultado del diagnóstico

49 registros caracterizados y diagnosticados. Distribución de condiciones de uso: **18 ALTO, 27 MEDIO, 4 BAJO**. Priorización: **20 en Prioridad 1, 10 en Prioridad 2, 19 en Prioridad 3**.

### Prioridad 1 — Intervención inmediata (IP ≥ 74)

| # | Registro | IC | IP | Uso |
|---|---|---|---|---|
| 290 | Informe mensual recaudo de peajes | 68,8 | **81,2** | ALTO |
| 314 | Informe de Ejecución de Recursos Públicos | 68,8 | **81,2** | MEDIO |
| 305 | Plan de Inversiones General – Puertos | 72,5 | **80,5** | MEDIO |
| 3 | Cálculo del diferencial de recaudo de peaje | 76,2 | **79,8** | MEDIO |
| 271 | Deudas reconocidas y probables a concesionarios | 76,2 | **79,8** | MEDIO |
| 9 | Reporte de información financiera de recaudo y explotación | 78,8 | **79,2** | ALTO |
| 4 | Informe mensual de ingresos – modo férreo | 82,5 | **78,5** | MEDIO |
| 10 | Conciliación FOSEVI | 82,5 | **78,5** | MEDIO |
| 277 | Inversión de capital privado – aeroportuario | 82,5 | **78,5** | ALTO |
| 289 | Inversión de capital privado – férreo | 82,5 | **78,5** | ALTO |
| 311 | Inversión de capital privado – portuario | 82,5 | **78,5** | ALTO |
| 24 | Reporte de información para el registro contable | 85,0 | **78,0** | MEDIO |
| 6 | Seguimiento y Disponibilidad Predial | 78,8 | **77,4** | ALTO |
| 38 | Áreas remanentes y predios sobrantes | 80,0 | **77,2** | MEDIO |
| 163 | SIAC 12 Presentación de tarifas en la estación | 68,8 | **76,6** | MEDIO |
| 274 | Sábana Predial (gestión predial del concesionario) | 85,0 | **76,2** | ALTO |
| 106 | Informe ejecutivo carretero | 72,5 | **75,9** | ALTO |
| 146 | Relación de accidentes en tramo | 72,5 | **75,9** | ALTO |
| 147 | Trazabilidad anual acumulada de accidentes | 72,5 | **75,9** | MEDIO |
| 301 | Informe mensual de Seguimiento al Proyecto | 72,5 | **75,9** | ALTO |

El patrón tiene explicación institucional: **la prioridad se concentra en el clúster financiero y en el predial**. Son las dos familias donde el dato ya existe, está digitalizado y tiene demanda externa verificable —control fiscal, seguimiento de inversión, programación de obra— y donde al mismo tiempo faltan los elementos documentales que lo harían explotable. Son *quick wins*: alta factibilidad, brecha acotada, retorno inmediato.

### Los tres registros de mayor valor estratégico

**#290 Recaudo de peajes.** Registro ancla de la estadística de peaje: mensual, con desagregación por estación y categoría vehicular, con base geográfica y con acceso externo ya declarado. Su brecha no es de captura sino de normalización: no está articulado con el SIAC 7 ni con la Operación Estadística de Tráfico y Recaudo, y no tiene diccionario. Es la intervención de mejor relación costo-beneficio del inventario.

**#163 SIAC 12 Tarifas.** Sin tarifa no hay control tarifario ni conciliación de recaudo: es condición habilitante de toda la estadística de peaje. Estaba completamente sin caracterizar (C21 a C40 vacíos). Es el caso puro del *registro invisible*: existe, se usa operativamente y no estaba documentado estadísticamente.

**#146 Relación de accidentes en tramo.** Núcleo del futuro registro de siniestralidad vial, junto con #147, #148 y #174. Responde a los ODS 3.6 y 11.2 y al Plan Nacional de Seguridad Vial. Se refiere a vidas humanas y es, a la vez, el registro con menor calidad técnica. Su factibilidad es media porque depende de terceros (ANSV, organismos de tránsito, Medicina Legal): exige convenio interinstitucional, no solo trabajo interno.

---

## 5. Cinco acciones transversales

Atender estos frentes por política institucional rinde más que cuarenta y nueve intervenciones aisladas:

1. **Completar la caracterización de los 82 registros sin describir.** Es la acción de mayor impacto: sin ella, la siguiente priorización hereda el mismo sesgo.
2. **Corregir el levantamiento de la familia SIAC e incorporar el SIAC 7.** Es el registro que sostiene la operación estadística más madura de la entidad.
3. **Adoptar un diccionario de datos mínimo común** para los registros priorizados: nombre de variable, definición, tipo, dominio y regla de validación (condición C10 del DANE, hoy no acreditada en ninguno).
4. **Mantener las listas cerradas y la normalización** de área temática, modo y frecuencia, para que la agregación institucional sea posible.
5. **Consolidar las familias fragmentadas**: predial (#274, #6, #38, #127, #159), activos (#30, #40, #43, #263, #261, #223), ambiental (#12, #13, #153, #220), inversión privada (#277, #289, #311) y accidentalidad (#146, #147, #148, #174). Cada familia produce hoy varias cifras del mismo hecho.

---

## 6. Cómo se calculó

**Índice de calidad (0-100).** Promedio de cuatro indicadores con la escala de la metodología ANI: Excelente = 100, Buena = 90, Aceptable = 80, Deficiente = 65, Sin información = 0.

**Potencial de aprovechamiento (0-3).** Suma de los tres criterios del DANE/ANI: responde a ODS o compromisos internacionales; atiende política pública intersectorial o territorial; permite indicadores o agregados macroeconómicos.

**Índice de priorización.**

```
IP = 0,40 · (potencial / 3 × 100) + 0,20 · demanda + 0,20 · factibilidad + 0,20 · (100 − IC)
```

**Umbrales.** Prioridad 1 ≥ 74 · Prioridad 2 66–73,9 · Prioridad 3 58–65,9 · Prioridad 4 < 58.

**Condiciones técnicas mínimas.** Valoración binaria: 1 = cumple con evidencia, 0 = no cumple o no hay evidencia documentada. La regla es deliberadamente estricta: una práctica no documentada vale 0, porque el aprovechamiento estadístico exige que el proceso sea reproducible por un tercero. Por eso ningún registro supera el 85 %: C5, C6, C8, C10, C12 y C13 no están acreditadas en la mayoría.

---

## 7. Advertencia de alcance

Este diligenciamiento es un **borrador técnico de experto** elaborado sobre la matriz institucional y la documentación pública de la ANI. Los indicadores de calidad, la demanda y la factibilidad son juicios técnicos sustentados, no mediciones instrumentales: deben validarse con el área responsable de cada registro antes de su formalización. La aplicación completa de los pasos 5 a 9 exige el acopio de evidencias (Anexo A del DANE) y la ficha de revisión de calidad de la base de datos sobre las bases reales, tarea de los GIT responsables con acompañamiento de la Vicepresidencia de Planeación, Riesgos y Entorno.

El respaldo del archivo original sin modificar está en `respaldo/`, de modo que cualquier valoración pueda revisarse contra el punto de partida. Si se requiere repetir el diligenciamiento, `scripts/diligenciar_original.py` es idempotente: parte del respaldo y vuelve a escribir sobre el archivo de origen.
