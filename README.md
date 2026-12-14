# Inventario, diagnóstico y fortalecimiento de registros administrativos misionales — ANI

Diligenciamiento **del archivo de origen** «2026 09 22 Inventario de registros administrativos misionales.xlsx»
de la Agencia Nacional de Infraestructura, con el diagnóstico técnico y la priorización para fortalecimiento,
aplicando la metodología «Inventario, diagnóstico y fortalecimiento de RA» (ANI, noviembre de 2026) construida
sobre la Metodología de Diagnóstico de los Registros Administrativos del DANE (DIRPEN, 2018).

| Archivo | Qué es |
|---|---|
| `2026 09 22 Inventario de registros administrativos misionales.xlsx` | **Archivo diligenciado en sitio**: hoja de inventario con C18-C40 completados para 49 registros + hoja de diagnóstico + hoja de plan de fortalecimiento |
| `respaldo/2026 09 22 Inventario de registros administrativos misionales (original).xlsx` | Respaldo del original sin modificar |
| `docs/informe_diligenciamiento_archivo_origen.md` | Informe: qué se modificó, qué se preservó, hallazgos y resultados |
| `docs/metodologia_aplicada.md` | Correspondencia entre la metodología DANE y las hojas del libro |
| `2026 11 24 Presentación Invent, Diagnós y fortalec RA.pptx` | Presentación de la metodología (11 pasos, 3 fases) |
| `scripts/diligenciar_original.py` | Generador reproducible: parte del respaldo y diligencia el archivo de origen |
| `scripts/datos_inventario_ani.py` | Diligenciamiento experto: 49 registros caracterizados, diagnosticados y priorizados |
| `datos/inventario_extraido.json` | Extracción estructurada de las 332 filas del inventario |

## Qué se diligenció

**Dentro del archivo de origen, sin crear un libro paralelo:**

- **Columnas C18 a C40 (S a AO)** de la hoja `Inventario inicial RA` para **49 registros priorizados**: campos
  vacíos completados y campos que contradecían el contenido del registro, corregidos.
- **Hoja nueva `Diagnóstico RA (DANE)`**: 13 condiciones técnicas mínimas, indicadores de calidad, potencial de
  aprovechamiento, condiciones de uso, índice de priorización, ranking y conclusión por registro.
- **Hoja nueva `Plan de fortalecimiento RA`**: 25 acciones con producto verificable, responsable, plazo e indicador.
- **Listas desplegables** en los campos de dominio cerrado, para cerrar la heterogeneidad del levantamiento.

**Preservado sin alteración** (verificado celda por celda): tabla estructurada `Tabla1` (B14:AO347), 235 fórmulas
`TODAY()` de las columnas O a R, hoja `Instructivo`, encabezados, estilos, anchos y altos. **0 celdas alteradas
fuera de S..AO.** No se sobrescribieron los campos con nombre de persona (C25, C27, C28).

## Resultado en una línea

De **332 documentos revisados**, **158 son registros administrativos** y solo **58 tienen caracterización completa**:
la mitad del inventario está identificada pero no descrita. Se caracterizaron y diagnosticaron **49 registros**
(18 en condiciones de uso ALTO, 27 MEDIO, 4 BAJO), con **20 en Prioridad 1**, y se formularon **25 acciones** de
fortalecimiento.

## Metodología

Ruta de 11 pasos en tres fases: alistamiento e identificación · diagnóstico técnico · fortalecimiento y seguimiento.

- **13 condiciones técnicas mínimas** del DANE, valoradas 1/0 con regla estricta: sin evidencia documentada, la
  valoración es 0.
- **Criterios de potencial**: ODS, política pública intersectorial o territorial, e indicadores o agregados
  macroeconómicos.
- **Indicadores de calidad**: completitud, cobertura, consistencia y coherencia (Excelente ≥95 %, Buena 85-94 %,
  Aceptable 75-84 %, Deficiente <75 %).
- **Índice de priorización**: `IP = 0,40 · potencial + 0,20 · demanda + 0,20 · factibilidad + 0,20 · (100 − IC)`.
  Umbrales: P1 ≥ 74 · P2 66-73,9 · P3 58-65,9 · P4 < 58.

## Cómo regenerar

```bash
cp "respaldo/2026 09 22 Inventario de registros administrativos misionales (original).xlsx" \
   "2026 09 22 Inventario de registros administrativos misionales.xlsx"
python3 scripts/diligenciar_original.py
```

Para ajustar valoraciones, edite `scripts/datos_inventario_ani.py` (diccionarios `RA` y `RA_BREVES`) y vuelva a
ejecutar. El script es idempotente: parte del respaldo y reescribe el archivo de origen.

## Advertencia de alcance

Las valoraciones son un **borrador técnico de experto** sustentado en la matriz institucional y en documentación
pública de la ANI. Deben validarse con el área responsable de cada registro (Anexo A del DANE) y complementarse con
la ficha de revisión de calidad sobre las bases de datos reales antes de su formalización.
