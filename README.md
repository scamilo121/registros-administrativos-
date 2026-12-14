# Inventario, diagnóstico y fortalecimiento de registros administrativos misionales — ANI

Diligenciamiento de la matriz institucional **«2026 09 22 Inventario de registros administrativos misionales»**
de la Agencia Nacional de Infraestructura, con el diagnóstico técnico y la priorización para fortalecimiento.

| Archivo | Qué contiene |
|---|---|
| `entregables/2026_11_Inventario_Diagnostico_Fortalecimiento_RA_ANI_diligenciado.xlsx` | **Entregable principal**: libro de 9 hojas con inventario normalizado, caracterización C18-C40, diagnóstico técnico, priorización, plan de mejora y anexos narrativos |
| `docs/informe_diligenciamiento_ANI.md` | Informe ejecutivo: estado del inventario, hallazgos, resultados y acciones transversales |
| `docs/metodologia_aplicada.md` | Correspondencia entre la metodología DANE y las hojas del libro |
| `2026 09 22 Inventario de registros administrativos misionales.xlsx` | Matriz institucional original (fuente) |
| `2026 11 24 Presentación Invent, Diagnós y fortalec RA.pptx` | Presentación de la metodología (11 pasos, 3 fases) |
| `datos/inventario_extraido.json` | Extracción estructurada de las 332 filas de la matriz original |
| `scripts/datos_inventario_ani.py` | Diligenciamiento experto: 49 registros caracterizados, diagnosticados y priorizados |
| `scripts/build_entregable_ani.py` | Generador reproducible del entregable |

## Resultado en una línea

De **332 documentos revisados**, **158 son registros administrativos** y solo **58 tienen caracterización completa**:
la mitad del inventario está identificado pero no descrito. Se priorizaron y diagnosticaron **49 registros**, con
**18 en condiciones de uso ALTO**, 27 MEDIO y 4 BAJO, y **25 acciones de fortalecimiento** formuladas.

## Metodología

«Inventario, diagnóstico y fortalecimiento de los registros administrativos misionales de la ANI» (noviembre de
2026): ruta de 11 pasos en tres fases (alistamiento e identificación · diagnóstico técnico · fortalecimiento y
seguimiento), construida sobre la Metodología de Diagnóstico de los Registros Administrativos del DANE (DIRPEN, 2018).

- **13 condiciones técnicas mínimas** del DANE, valoradas 1/0 con regla estricta: sin evidencia documentada, la
  valoración es 0.
- **Criterios de potencial**: ODS, política pública intersectorial o territorial, e indicadores o agregados
  macroeconómicos.
- **Indicadores de calidad**: completitud, cobertura, consistencia y coherencia, con escala Excelente ≥95 %,
  Buena 85-94 %, Aceptable 75-84 %, Deficiente <75 %.
- **Índice de priorización**: `IP = 0,40 · potencial + 0,20 · demanda + 0,20 · factibilidad + 0,20 · (100 − IC)`.
  Umbrales: P1 ≥ 74 · P2 66-73,9 · P3 58-65,9 · P4 < 58.

## Estructura del entregable

| Hoja | Contenido |
|---|---|
| `0_Resumen` | KPIs del inventario, del diagnóstico y hallazgos principales |
| `1_Inventario_normalizado` | 332 filas auditadas, con el «#» original como llave y categorías normalizadas |
| `2_Caracterizacion` | Campos C18 a C40 diligenciados para los 49 registros priorizados |
| `3_Diagnostico_tecnico` | 13 condiciones DANE + indicadores de calidad + potencial + condiciones de uso |
| `4_Priorizacion` | Índice de priorización, ranking, nivel y tipo de intervención |
| `5_Plan_mejora` | 25 acciones con producto, responsable, plazo, recurso e indicador |
| `6_Plan_trabajo_2027` | Los 11 pasos de la metodología con fechas y responsables |
| `7_Diccionario` | Diccionario de los campos C1 a C40 con dominio admitido |
| `8_Anexos_diagnostico` | Diagnóstico narrativo por registro: caracterización, fortalezas, oportunidades, conclusión y recomendaciones |

## Cómo regenerar

```bash
python3 scripts/build_entregable_ani.py
```

Para ajustar valoraciones, edite `scripts/datos_inventario_ani.py` (diccionario `RA` y `RA_BREVES`) y vuelva a
ejecutar el generador. El índice de priorización y el ranking se recalculan dentro del archivo.

## Advertencia de alcance

Las valoraciones son un **borrador técnico de experto** sustentado en la matriz institucional y en documentación
pública de la ANI. Deben validarse con el área responsable de cada registro (Anexo A del DANE) y complementarse con
la ficha de revisión de calidad sobre las bases de datos reales antes de su formalización.
