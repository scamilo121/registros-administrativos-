# Inventario y diagnóstico de registros administrativos misionales — 2026

Instrumento para diligenciar el inventario de registros administrativos misionales de la entidad
y producir, sobre la misma matriz, el diagnóstico de aprovechamiento estadístico y la
priorización de los registros que deben ser fortalecidos.

**Archivo principal:** `matriz/2026_09_22_inventario_registros_administrativos_misionales.xlsx`
**Metodología aplicada:** `docs/metodologia_aplicada.md`
**Generador reproducible:** `scripts/build_matriz.py` (`python3 scripts/build_matriz.py`)

## Marco de referencia

Metodología de Diagnóstico de los Registros Administrativos para su aprovechamiento estadístico
(DANE – DIRPEN, julio de 2018), Lineamientos para el proceso estadístico en el Sistema
Estadístico Nacional v2.0 (DSO-020-LIN-04) y criterios de la Política de Gestión de la
Información Estadística en el marco de MIPG.

## Estructura del libro

| Hoja | Contenido | Qué se diligencia |
|---|---|---|
| `0_Instrucciones` | Rutas metodológicas, escalas, reglas y nomenclatura | Solo lectura |
| `1_Inventario` | Etapa 1: identificación de necesidades y caracterización general (19 campos) | Una fila por registro |
| `2_Condiciones` | Etapa 2: 13 condiciones técnicas mínimas (1/0) + % automático | Columnas C a O |
| `3_Calidad` | Etapa 2: 7 atributos de calidad (0-3) + índice automático | Columnas C a I |
| `4_Priorizacion` | Etapa 3: potencial, demanda, factibilidad + IP, ranking y cuadrante | Columnas C, D, E y L |
| `5_Plan_Mejora` | Etapa 3: plan de mejoramiento, una fila por hallazgo (60 filas) | Todas |
| `6_Resumen` | Tablero de resultados y top 10 priorizados | Automático |
| `7_Diccionario` | Definición, dominio y fuente de verificación de cada campo | Solo lectura |

## Cómo diligenciarlo

1. Registre cada registro administrativo misional en `1_Inventario` (ID `RA-01` en adelante).
   El nombre se replica automáticamente en las hojas 2, 3 y 4: no digite nombres allí.
2. Para cada registro, acopie la evidencia (Anexo A del DANE) y valore las 13 condiciones en
   `2_Condiciones`. Sin evidencia, la valoración es 0.
3. Valore los siete atributos de calidad en `3_Calidad` con la escala 0–3 y justifique el
   puntaje en la columna `L`.
4. En `4_Priorizacion` asigne potencial, demanda y factibilidad (enteros 0–100) y redacte la
   justificación. El índice, el ranking, la prioridad y el cuadrante se calculan solos.
5. Formule en `5_Plan_Mejora` una acción por hallazgo, con producto verificable, responsable,
   fechas, recurso e indicador.
6. Revise `6_Resumen` para el tablero y el top 10.

> Regla de oro: un diagnóstico sin evidencia verificable no es un diagnóstico, es una opinión.
> Cada valoración debe poder rastrearse a un documento, un aplicativo o una prueba sobre la base
> de datos.

## Escalas y umbrales

- Condiciones mínimas: `1` cumple con evidencia / `0` no cumple o sin evidencia.
- Atributos de calidad: `0` no cumple · `1` parcial sin documentar · `2` cumple con vacíos ·
  `3` cumple plenamente documentado.
- Índice de Calidad (0-100): ≥ 70 apto · 40–69,9 requiere mejoras · < 40 no apto.
- Índice de Priorización (0-100): ≥ 75 P1 · 60–74,9 P2 · 45–59,9 P3 · < 45 P4.

## Nota sobre archivos fuente

El repositorio se recibió solo con el `README.md`; el Excel original
«2026 09 22 inventario de registros administrativos misionales» y la presentación de la
metodología no estaban incluidos. Este libro reproduce la estructura metodológica para que el
diligenciamiento se haga sobre un instrumento controlado; cuando se adjunten los archivos
originales, el contenido se mapea sobre sus hojas y columnas exactas.
