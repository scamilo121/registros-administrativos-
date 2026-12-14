# Metodología aplicada al diligenciamiento

Instrumentos:

- `2026 09 22 Inventario de registros administrativos misionales.xlsx` — **libro diligenciado**. Conserva la hoja
  institucional de inventario (con las columnas C18-C40 completadas) y añade las hojas `Diagnóstico RA (DANE)` y
  `Plan de fortalecimiento RA`.
- `matriz/2026_09_22_inventario_registros_administrativos_misionales.xlsx` — matriz metodológica de trabajo
  (8 hojas: instrucciones, inventario, condiciones, calidad, priorización, plan, resumen y diccionario). Es el
  andamiaje de cálculo; **no es el entregable**.

Este documento explica **cómo** se traduce la Metodología de Diagnóstico de los Registros
Administrativos del DANE (DIRPEN, julio de 2018) al libro Excel, de modo que cada celda
diligenciada tenga trazabilidad metodológica y pueda defenderse en una mesa técnica o en una
auditoría del Sistema Estadístico Nacional (SEN).

---

## 1. Correspondencia etapa metodológica ↔ hoja del libro

| Etapa DANE | Actividades de la metodología | Hoja del libro diligenciado |
|---|---|---|
| **1. Identificación de necesidades** | Establecer la necesidad de información, determinar el registro que la suple, contactar al responsable, elaborar plan de trabajo y acopiar evidencias (Anexo A) | `Inventario inicial RA` |
| **2. Caracterización del registro** | Características técnicas (Anexo C, 60 preguntas), ficha de revisión de calidad de la base de datos, verificación de utilidad estadística y consolidación de fortalezas y oportunidades de mejora | `Diagnóstico RA (DANE)` |
| **3. Conclusiones y recomendaciones** | Informe de diagnóstico, socialización, plan de mejoramiento y seguimiento | `Diagnóstico RA (DANE)` (ranking e intervención) y `Plan de fortalecimiento RA` |

La hoja `Instructivo` del libro de origen conserva las reglas de diligenciamiento y escalas de la
entidad; no se modificó. Las definiciones, dominios y fuentes de verificación de cada campo siguen
disponibles en `7_Diccionario` de la matriz de trabajo. Ninguno de estos apoyos sustituye los
formatos del DANE: los operacionalizan en una sola matriz auditable.

---

## 2. Las 13 condiciones técnicas mínimas (`2_Condiciones`)

El DANE exige **10 condiciones en el componente de diseño** y **3 en el de procesamiento**.
Cada una se valora de forma binaria: **1 = cumple con evidencia**, **0 = no cumple o no existe
evidencia**. La regla es deliberadamente estricta: una práctica no documentada se registra como
0, porque el aprovechamiento estadístico exige que el proceso sea reproducible por un tercero.

| Código | Condición mínima | Componente | Evidencia típica que la sustenta |
|---|---|---|---|
| C1 | Fundamento normativo que garantice continuidad | Diseño | Ley, decreto, resolución, acto administrativo de creación |
| C2 | Objetivo del registro documentado | Diseño | Manual del registro, ficha técnica |
| C3 | Variables definidas para el objetivo misional | Diseño | Formulario, listado de variables |
| C4 | Periodicidad de recolección definida | Diseño | Procedimiento, calendario |
| C5 | Marco teórico y conceptual | Diseño | Glosario, documento conceptual |
| C6 | Clasificaciones y nomenclaturas estándar | Diseño | Uso de DIVIPOLA, CIIU, CIE, CINE, CIUO |
| C7 | Instrumento y técnica de recolección | Diseño | Formulario, guía de campo |
| C8 | Instructivo de diligenciamiento | Diseño | Manual instructivo |
| C9 | Herramienta tecnológica de soporte | Diseño | Ficha del aplicativo, arquitectura |
| C10 | Diccionario de datos con reglas de validación | Diseño | Diccionario (modelo DANE) |
| C11 | Base de datos única consolidada y modelo relacional | Procesamiento | Modelo entidad-relación, esquema |
| C12 | Proceso de validación y consistencia documentado | Procesamiento | Procedimiento, bitácora de validación |
| C13 | Estrategias contra pérdida/alteración y copia de seguridad | Procesamiento | Política de respaldo, control de accesos |

**Lectura del resultado:** ≥ 85 % de cumplimiento indica un registro técnicamente maduro, cuya
brecha está en el uso (difusión, metadatos, explotación). Entre 60 % y 85 % hay brechas puntuales
que se cierran con documentación. Por debajo de 60 % el registro requiere rediseño antes de
pensar en uso estadístico, porque su debilidad es estructural y no cosmética.

---

## 3. Los atributos de calidad (`3_Calidad`)

El DANE evalúa el **proceso** con credibilidad, oportunidad–puntualidad, accesibilidad–
interpretabilidad y pertinencia–relevancia; y la **base de datos** con coherencia, precisión–
exactitud y exhaustividad–completitud. El libro los operacionaliza en siete atributos con
escala 0–3 y pesos diferenciados según su incidencia sobre la calidad del dato estadístico:

| Código | Atributo | Peso | Qué se verifica en la práctica |
|---|---|---|---|
| AT1 | Pertinencia / relevancia | 20 % | Alineación con la misión y con necesidades reales de información |
| AT2 | Credibilidad | 15 % | Estandarización del proceso, transparencia metodológica |
| AT3 | Oportunidad y puntualidad | 15 % | Rezago entre período de referencia y disponibilidad del dato |
| AT4 | Accesibilidad e interpretabilidad | 15 % | Metadatos, documentación, medios de consulta |
| AT5 | Coherencia | 15 % | Consistencia interna, temporal y con otras fuentes; clasificaciones |
| AT6 | Precisión / exactitud | 10 % | Reglas de validación, control de errores, depuración |
| AT7 | Exhaustividad / completitud | 10 % | Faltantes por variable, sub y sobrecobertura de la población objetivo |

**Índice de Calidad Estadística (IC)** = Σ (puntaje / 3 × peso) × 100.

| IC | Nivel de aprovechamiento | Implicación |
|---|---|---|
| ≥ 70 | Apto para uso estadístico | Puede alimentar estadística oficial, marcos o contrastes con ajustes menores |
| 40 – 69,9 | Requiere mejoras | Admite estadística experimental mientras se ejecuta el plan |
| < 40 | No apto | Mejoras urgentes; su uso comprometería la calidad de las cifras |

---

## 4. Modelo de priorización (`4_Priorizacion`)

La metodología DANE identifica el potencial estadístico por criterios (compromisos
internacionales, política pública intersectorial o territorial, indicadores y agregados
macroeconómicos, sistemas de información sectoriales). Para convertir esos criterios en una
decisión de gerencia se usa un índice compuesto:

```
IP = 0,35 · Potencial + 0,15 · Demanda + 0,25 · Factibilidad + 0,25 · (100 − IC)
```

Las ponderaciones responden a un principio de política pública: **priorizar lo que más valor
genera y que además es viable de mejorar**. El potencial pesa más porque un registro con alto
valor pero baja madurez justifica inversión; la brecha de calidad evita dos errores frecuentes,
priorizar registros ya maduros (no necesitan el esfuerzo) o registros inviables (no lo admiten).

| IP | Nivel de prioridad | Tratamiento recomendado |
|---|---|---|
| ≥ 75 | Prioridad 1 — Intervención inmediata | Plan de choque con metas trimestrales |
| 60 – 74,9 | Prioridad 2 — Plan de fortalecimiento | Incluir en el plan de acción anual |
| 45 – 59,9 | Prioridad 3 — Mejora incremental | Ajustes documentales y de metadatos |
| < 45 | Prioridad 4 — Seguimiento | Monitoreo periódico sin inversión específica |

**Cuadrante estratégico** (potencial × factibilidad): *quick win* (alto potencial y alta
factibilidad) es la cartera de entrada porque produce resultados visibles con esfuerzo acotado;
*proyecto estratégico* (alto potencial, baja factibilidad) requiere gestión de recursos y
voluntad política; *mejora táctica* y *monitoreo* completan la matriz.

---

## 5. Estándar de redacción del diagnóstico

Cada registro recibe un diagnóstico redactado con esta estructura, para que sea comparable entre
registros y verificable por un tercero:

1. **Caracterización** — qué es el registro, sobre qué unidad de observación opera, qué variables
   capta y con qué norma se sostiene.
2. **Fortalezas** — condiciones y atributos que ya cumplen, con la evidencia que lo sustenta.
3. **Oportunidades de mejora** — brecha concreta, causa raíz y efecto sobre la calidad del dato.
4. **Conclusión de aprovechamiento** — nivel (apto, requiere mejoras, no apto) con su justificación.
5. **Recomendaciones** — acciones de fortalecimiento con producto, responsable, plazo e indicador.

Criterios de calidad del texto: se nombra la condición o el atributo afectado (C1–C13, AT1–AT7);
no se usan adjetivos sin evidencia («buena calidad», «información completa»); toda afirmación se
puede rastrear a un documento o a una prueba sobre la base de datos.
