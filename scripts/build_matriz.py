#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Construye la matriz de inventario y diagnóstico de registros administrativos
misionales, conforme a la Metodología de Diagnóstico de Registros
Administrativos para su aprovechamiento estadístico (DANE - DIRPEN, julio 2018)
y a los lineamientos del proceso estadístico del SEN (v2.0).

Salidas:
  matriz/2026_09_22_inventario_registros_administrativos_misionales.xlsx
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from datos_ani import REGISTROS

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import ColorScaleRule, CellIsRule, FormulaRule
from openpyxl.worksheet.table import Table, TableStyleInfo

# ---------------------------------------------------------------- paleta ----
AZUL = "1F3864"      # encabezado principal
AZUL_M = "2E5496"
GRIS = "D9E2F3"
GRIS_C = "F2F5FB"
VERDE = "E2EFDA"
AMARILLO = "FFF2CC"
ROJO = "FCE4E4"
NARANJA = "FBE5D6"
BLANCO = "FFFFFF"

THIN = Side(style="thin", color="B4C6E7")
BORDE = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)

FUENTE = "Calibri"
N_FILAS = 30          # filas de datos por hoja (RA-01 .. RA-30)
PRIMERA = 5           # primera fila de datos
ULTIMA = PRIMERA + N_FILAS - 1

wb = Workbook()

# ------------------------------------------------------------- utilidades ---


def titulo(ws, texto, subtitulo, ancho):
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=ancho)
    c = ws.cell(row=1, column=1, value=texto)
    c.font = Font(name=FUENTE, size=13, bold=True, color=BLANCO)
    c.fill = PatternFill("solid", fgColor=AZUL)
    c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    ws.row_dimensions[1].height = 26

    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=ancho)
    c = ws.cell(row=2, column=2 - 1, value=subtitulo)
    c.font = Font(name=FUENTE, size=9, italic=True, color="404040")
    c.fill = PatternFill("solid", fgColor=GRIS)
    c.alignment = Alignment(horizontal="left", vertical="center", indent=1, wrap_text=False)
    ws.row_dimensions[2].height = 18


def encabezados(ws, fila, cols, alturas=42):
    for i, (texto, ancho) in enumerate(cols, start=1):
        c = ws.cell(row=fila, column=i, value=texto)
        c.font = Font(name=FUENTE, size=9, bold=True, color=BLANCO)
        c.fill = PatternFill("solid", fgColor=AZUL_M)
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = BORDE
        ws.column_dimensions[get_column_letter(i)].width = ancho
    ws.row_dimensions[fila].height = alturas


def estilo_datos(ws, filas, cols, altura=30):
    for f in range(filas[0], filas[1] + 1):
        ws.row_dimensions[f].height = altura
        for c in range(1, cols + 1):
            cel = ws.cell(row=f, column=c)
            cel.border = BORDE
            cel.font = Font(name=FUENTE, size=9)
            cel.alignment = Alignment(vertical="top", wrap_text=True,
                                      horizontal=cel.alignment.horizontal or "left")
            if (f - filas[0]) % 2 == 1:
                cel.fill = PatternFill("solid", fgColor=GRIS_C)


def banda(ws, fila, cols, texto, color=GRIS, size=9, bold=True):
    ws.merge_cells(start_row=fila, start_column=1, end_row=fila, end_column=cols)
    c = ws.cell(row=fila, column=1, value=texto)
    c.font = Font(name=FUENTE, size=size, bold=bold, color=AZUL)
    c.fill = PatternFill("solid", fgColor=color)
    c.alignment = Alignment(horizontal="left", vertical="center", indent=1)
    for i in range(1, cols + 1):
        ws.cell(row=fila, column=i).fill = PatternFill("solid", fgColor=color)


def ids(ws, col=1):
    for i in range(N_FILAS):
        c = ws.cell(row=PRIMERA + i, column=col, value=f"RA-{i + 1:02d}")
        c.alignment = Alignment(horizontal="center", vertical="top")
        c.font = Font(name=FUENTE, size=9, bold=True)


def nombre_ref(ws, col=2, hoja_origen="1_Inventario"):
    """Nombre del registro traído del inventario por ID (se mantiene sincronizado)."""
    for i in range(N_FILAS):
        f = PRIMERA + i
        ws.cell(row=f, column=col).value = (
            f"=IFERROR(IF(INDEX('{hoja_origen}'!$B:$B,"
            f"MATCH($A{f},'{hoja_origen}'!$A:$A,0))=\"\",\"\","
            f"INDEX('{hoja_origen}'!$B:$B,MATCH($A{f},'{hoja_origen}'!$A:$A,0))),\"\")"
        )


# =========================================================== 0_INSTRUCCIONES
ws = wb.active
ws.title = "0_Instrucciones"
ws.sheet_view.showGridLines = False
ws.column_dimensions["A"].width = 3
ws.column_dimensions["B"].width = 34
ws.column_dimensions["C"].width = 108

ws.merge_cells("B2:C2")
c = ws["B2"]
c.value = "INVENTARIO Y DIAGNÓSTICO DE REGISTROS ADMINISTRATIVOS MISIONALES — 2026"
c.font = Font(name=FUENTE, size=16, bold=True, color=AZUL)
c.alignment = Alignment(vertical="center")
ws.row_dimensions[2].height = 30

ws.merge_cells("B3:C3")
c = ws["B3"]
c.value = ("Instrumento construido sobre la Metodología de Diagnóstico de los Registros Administrativos para "
           "su aprovechamiento estadístico (DANE – DIRPEN, julio de 2018), los Lineamientos para el proceso "
           "estadístico en el SEN v2.0 y los criterios de la Política de Gestión de la Información Estadística (MIPG).")
c.font = Font(name=FUENTE, size=10, italic=True, color="404040")
c.alignment = Alignment(wrap_text=True, vertical="top")
ws.row_dimensions[3].height = 44

bloques = [
    ("1. PROPÓSITO DEL INSTRUMENTO",
     "Identificar, caracterizar y diagnosticar los registros administrativos misionales de la entidad; "
     "determinar su nivel de aprovechamiento estadístico frente a las condiciones técnicas mínimas del DANE; "
     "y priorizar —con criterios explícitos, ponderados y auditables— los registros más propicios para ser "
     "fortalecidos y convertidos en fuente de estadística oficial."),
    ("2. RUTA METODOLÓGICA (3 ETAPAS DANE)",
     "Etapa 1 · Identificación de necesidades → hoja 1_Inventario (necesidad de información, registro que la "
     "suple, responsable y uso estadístico previsto).\n"
     "Etapa 2 · Caracterización del registro → hoja 2_Condiciones (13 condiciones técnicas mínimas, Anexo C del "
     "formulario de características técnicas) y hoja 3_Calidad (6 atributos de calidad estadística + "
     "exhaustividad/completitud, ficha de revisión de calidad de la base de datos).\n"
     "Etapa 3 · Conclusiones y recomendaciones → hoja 4_Priorizacion (índice de priorización), hoja 5_Plan_Mejora "
     "(plan de mejoramiento por registro) y hoja 6_Resumen (tablero de resultados)."),
    ("3. ESCALA DE VALORACIÓN DE ATRIBUTOS (hoja 3_Calidad)",
     "0 = No cumple / no existe evidencia documentada.\n"
     "1 = Cumple parcialmente: la práctica existe pero no está documentada, es informal o es discontinua.\n"
     "2 = Cumple en gran parte: existe y está documentado, con vacíos puntuales.\n"
     "3 = Cumple plenamente: documentado, estandarizado, verificado y con evidencia disponible."),
    ("4. CLASIFICACIÓN DEL NIVEL DE APROVECHAMIENTO (hoja 3_Calidad)",
     "70 % – 100 % · Apto para uso estadístico: puede alimentar estadística oficial, marcos estadísticos o "
     "contrastes, con ajustes menores.\n"
     "40 % – 69,9 % · Requiere mejoras: admite estadística experimental mientras se ejecuta el plan de "
     "fortalecimiento.\n"
     "0 % – 39,9 % · No apto: se requieren mejoras urgentes; su uso comprometería la calidad de las cifras.\n"
     "(Escala de referencia adaptada de la metodología DANE/ONE para aprovechamiento estadístico.)"),
    ("5. MODELO DE PRIORIZACIÓN (hoja 4_Priorizacion)",
     "Índice de Priorización (IP) = 35 % Potencial + 15 % Demanda + 25 % Factibilidad + 25 % Brecha de calidad.\n"
     "· Potencial (0-100): capacidad del registro de responder necesidades de política pública, ODS, "
     "indicadores macroeconómicos, marcos estadísticos o desagregación territorial.\n"
     "· Demanda (0-100): usuarios internos/externos, obligación legal de reporte, compromisos internacionales.\n"
     "· Factibilidad (0-100): existencia de base de datos digital, respaldo del área responsable, recursos "
     "técnicos y competencias disponibles para ejecutar la mejora.\n"
     "· Brecha de calidad (0-100) = 100 − Índice de Calidad. Premia los registros que, siendo valiosos, "
     "todavía tienen margen real de mejora.\n\n"
     "IP ≥ 75 → Prioridad 1 (intervención inmediata).  60–74,9 → Prioridad 2 (plan de fortalecimiento).  "
     "45–59,9 → Prioridad 3 (mejora incremental).  < 45 → Prioridad 4 (seguimiento).\n\n"
     "Cuadrante estratégico: Potencial ≥ 60 y Factibilidad ≥ 60 → «Quick win» (fortalecer primero: máximo "
     "retorno con esfuerzo acotado). Potencial ≥ 60 y Factibilidad < 60 → «Proyecto estratégico» (requiere "
     "gestión de recursos y voluntad política). Potencial < 60 y Factibilidad ≥ 60 → «Mejora táctica». "
     "Ambos < 60 → «Monitoreo»."),
    ("6. REGLAS DE DILIGENCIAMIENTO",
     "· Una fila por registro administrativo; el identificador RA-xx no debe modificarse porque articula todas "
     "las hojas.\n"
     "· No se consideran registros administrativos: informes, boletines, anuarios, memorias, cuentas públicas "
     "ni recopilaciones (son productos, no registros).\n"
     "· Cada afirmación del diagnóstico debe poder sustentarse en una evidencia (norma, manual, diccionario de "
     "datos, modelo de base de datos, acta, aplicativo). Si no hay evidencia, la valoración es 0.\n"
     "· Las celdas con fórmula (cumplimiento, índices, ranking, nivel, cuadrante) no se diligencian a mano.\n"
     "· Los campos con lista desplegable sólo admiten los valores definidos; no sobrescriba la validación."),
    ("7. CONVENCIONES Y NOMENCLATURA",
     "· Clasificaciones de referencia: DIVIPOLA para territorio; CIIU Rev. 4 A.C. para actividad económica;\n"
     "  CIUO-08 para ocupación; CINE-2011 para educación; CIE-10/CIE-11 para salud; Clasificación de sexo y\n"
     "  enfoque diferencial del DANE; CIIU y CPC para bienes y servicios.\n"
     "· Variables de desagregación priorizadas por el PEN: sexo, edad y territorio (mínimo exigible).\n"
     "· Todo dato personal debe declarar el tratamiento conforme a la Ley 1581 de 2012 y el Decreto 1377 de 2013."),
]

fila = 5
for t, cuerpo in bloques:
    ws.merge_cells(start_row=fila, start_column=2, end_row=fila, end_column=3)
    c = ws.cell(row=fila, column=2, value=t)
    c.font = Font(name=FUENTE, size=10, bold=True, color=BLANCO)
    c.fill = PatternFill("solid", fgColor=AZUL_M)
    c.alignment = Alignment(vertical="center", indent=1)
    ws.row_dimensions[fila].height = 20
    fila += 1

    ws.merge_cells(start_row=fila, start_column=2, end_row=fila, end_column=3)
    c = ws.cell(row=fila, column=2, value=cuerpo)
    c.font = Font(name=FUENTE, size=9.5, color="1A1A1A")
    c.alignment = Alignment(wrap_text=True, vertical="top", indent=1)
    lineas = cuerpo.count("\n") + 1
    ws.row_dimensions[fila].height = min(150, 13 * lineas + 14 + (len(cuerpo) // 150) * 12)
    fila += 2

ws.merge_cells(start_row=fila, start_column=2, end_row=fila, end_column=3)
c = ws.cell(row=fila, column=2,
            value=("Fuentes: DANE, Metodología de Diagnóstico de los Registros Administrativos para su "
                   "aprovechamiento estadístico (julio 2018); DANE, Lineamientos para el proceso estadístico "
                   "en el SEN v2.0 (DSO-020-LIN-04); DANE, Plan de Fortalecimiento de Registros Administrativos; "
                   "DANE, Evaluación y certificación de la calidad estadística (2012); Ley 1712 de 2014; "
                   "Ley 1581 de 2012; CONPES 3918 de 2018."))
c.font = Font(name=FUENTE, size=8, italic=True, color="595959")
c.alignment = Alignment(wrap_text=True, vertical="top", indent=1)
ws.row_dimensions[fila].height = 40

# =============================================================== 1_INVENTARIO
ws = wb.create_sheet("1_Inventario")
ws.sheet_view.showGridLines = False
COLS_INV = [
    ("ID", 7),
    ("Nombre del registro administrativo", 30),
    ("Entidad responsable", 20),
    ("Dependencia / área responsable", 20),
    ("Proceso misional asociado", 20),
    ("Objetivo del registro\n(¿para qué se diseñó?)", 34),
    ("Fundamento normativo\n(ley, decreto, resolución, acto)", 26),
    ("Unidad de observación\n(persona, hogar, empresa, predio, trámite)", 20),
    ("Variables principales captadas", 30),
    ("Periodicidad de recolección", 14),
    ("Cobertura geográfica", 15),
    ("Instrumento y medio de recolección", 20),
    ("Sistema de información / herramienta tecnológica", 22),
    ("Uso estadístico actual", 16),
    ("Tema / sector", 15),
    ("Tipo de uso estadístico potencial", 26),
    ("Demanda que satisface\n(política pública, ODS, indicador, acuerdo)", 30),
    ("Responsable técnico\n(nombre – cargo)", 20),
    ("Observaciones del analista", 30),
]
num = len(COLS_INV)
titulo(ws, "1. INVENTARIO DE REGISTROS ADMINISTRATIVOS MISIONALES",
       "Etapa 1 · Identificación de necesidades. Una fila por registro. Diligencie desde la evidencia documental del registro (norma, manual, ficha técnica, diccionario de datos).", num)
encabezados(ws, PRIMERA - 1, COLS_INV, alturas=58)
ids(ws)
estilo_datos(ws, (PRIMERA, ULTIMA), num, altura=32)

lista_uso = DataValidation(type="list",
                           formula1='"Marco o directorio estadístico,Producción de estadística derivada,Contraste de información,Completitud de variables,Seguimiento de política pública,No tiene uso estadístico"',
                           allow_blank=True)
lista_per = DataValidation(type="list",
                           formula1='"Continua (tiempo real),Diaria,Semanal,Mensual,Trimestral,Semestral,Anual,Eventual / por demanda"',
                           allow_blank=True)
lista_cob = DataValidation(type="list",
                           formula1='"Nacional,Departamental,Distrital / municipal,Centro poblado / rural,Local / institucional"',
                           allow_blank=True)
for dv, rango in ((lista_uso, f"N{PRIMERA}:N{ULTIMA}"),
                  (lista_uso, f"P{PRIMERA}:P{ULTIMA}"),
                  (lista_per, f"J{PRIMERA}:J{ULTIMA}"),
                  (lista_cob, f"K{PRIMERA}:K{ULTIMA}")):
    ws.add_data_validation(dv)
    dv.add(rango)

ws.freeze_panes = f"C{PRIMERA}"
ws.auto_filter.ref = f"A{PRIMERA - 1}:{get_column_letter(num)}{ULTIMA}"

# =============================================================== 2_CONDICIONES
ws = wb.create_sheet("2_Condiciones")
ws.sheet_view.showGridLines = False
COND = [
    ("C1", "Fundamento normativo que garantice la continuidad del registro"),
    ("C2", "Objetivo del registro documentado (para qué se diseñó y sobre qué fuentes)"),
    ("C3", "Variables definidas que permiten cumplir el objetivo misional"),
    ("C4", "Periodicidad de recolección de la información definida"),
    ("C5", "Marco teórico que sustenta conceptos y referentes del registro"),
    ("C6", "Estándares nacionales/internacionales de clasificación y nomenclatura"),
    ("C7", "Instrumento (formulario) y técnica de recolección definidos"),
    ("C8", "Instructivo de diligenciamiento del formulario"),
    ("C9", "Herramienta tecnológica que soporta recolección y procesamiento"),
    ("C10", "Diccionario de datos con especificaciones y reglas de validación"),
    ("C11", "Base de datos única consolidada (con modelo relacional si aplica)"),
    ("C12", "Proceso documentado de validación y consistencia de la base de datos"),
    ("C13", "Estrategias contra pérdida/alteración y copia de seguridad de la base"),
]
COLS_COND = [("ID", 7), ("Nombre del registro", 30)]
COLS_COND += [(f"{k}\n{v}", 15) for k, v in COND]
COLS_COND += [("% Cumplimiento\ncondiciones mínimas", 14), ("Nivel de madurez técnica", 20)]
num = len(COLS_COND)

titulo(ws, "2. CONDICIONES TÉCNICAS MÍNIMAS PARA EL APROVECHAMIENTO ESTADÍSTICO",
       "Etapa 2 · Caracterización. 13 condiciones mínimas del DANE (10 de diseño + 3 de procesamiento). 1 = cumple con evidencia · 0 = no cumple o no hay evidencia. No diligenciar las columnas con fórmula.", num)
encabezados(ws, PRIMERA - 1, COLS_COND, alturas=76)
ids(ws)
nombre_ref(ws)
estilo_datos(ws, (PRIMERA, ULTIMA), num, altura=30)

dv01 = DataValidation(type="list", formula1='"1,0"', allow_blank=True,
                      error="Use 1 (cumple) o 0 (no cumple).", errorTitle="Valor no válido")
ws.add_data_validation(dv01)
dv01.add(f"C{PRIMERA}:O{ULTIMA}")

dv_export = DataValidation(type="list", formula1='"Exportable,No exportable,Exportable con reserva"', allow_blank=True)
ws.add_data_validation(dv_export)

for i in range(N_FILAS):
    f = PRIMERA + i
    c = ws.cell(row=f, column=16, value=f'=IF(COUNT(C{f}:O{f})=0,"",AVERAGE(C{f}:O{f}))')
    c.number_format = "0%"
    c.alignment = Alignment(horizontal="center", vertical="center")
    c.font = Font(name=FUENTE, size=10, bold=True)
    c2 = ws.cell(row=f, column=17,
                 value=(f'=IF(P{f}="","",IF(P{f}>=0.85,"Alta — listo para uso estadístico",'
                        f'IF(P{f}>=0.6,"Media — brechas puntuales","Baja — requiere rediseño")))'))
    c2.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    c2.font = Font(name=FUENTE, size=9)

ws.conditional_formatting.add(
    f"P{PRIMERA}:P{ULTIMA}",
    ColorScaleRule(start_type="num", start_value=0, start_color="F8696B",
                   mid_type="num", mid_value=0.6, mid_color="FFEB84",
                   end_type="num", end_value=1, end_color="63BE7B"))
ws.freeze_panes = f"C{PRIMERA}"
ws.auto_filter.ref = f"A{PRIMERA - 1}:{get_column_letter(num)}{ULTIMA}"

# =================================================================== 3_CALIDAD
ws = wb.create_sheet("3_Calidad")
ws.sheet_view.showGridLines = False
ATRIB = [
    ("AT1", "Pertinencia / relevancia\n(20 %)", "Grado en que el registro responde a necesidades reales de información y a la misión institucional"),
    ("AT2", "Credibilidad\n(15 %)", "Confianza en el proceso: estándares, políticas y prácticas objetivas en diseño, recolección, almacenamiento, procesamiento y difusión"),
    ("AT3", "Oportunidad y puntualidad\n(15 %)", "Tiempo entre el período de referencia y la disponibilidad del dato; cumplimiento de calendarios"),
    ("AT4", "Accesibilidad e interpretabilidad\n(15 %)", "Disponibilidad de datos, metadatos, metodologías y servicios de apoyo al usuario"),
    ("AT5", "Coherencia\n(15 %)", "Consistencia interna, entre bases de datos, en el tiempo y con otros conjuntos (clasificaciones compatibles)"),
    ("AT6", "Precisión / exactitud\n(10 %)", "Grado en que los datos describen correctamente las características que deben medir; control de fuentes de error"),
    ("AT7", "Exhaustividad / completitud\n(10 %)", "Cobertura de unidades y variables; ausencia de faltantes y de sub/sobrecobertura frente a la población objetivo"),
]
COLS_CAL = [("ID", 7), ("Nombre del registro", 28)]
COLS_CAL += [(f"{k}\n{v}", 22) for k, v, _ in ATRIB]
COLS_CAL += [("Índice de Calidad\nEstadística (0-100)", 14), ("Nivel de aprovechamiento estadístico", 26), ("Justificación / evidencia del puntaje", 46)]
num = len(COLS_CAL)

titulo(ws, "3. EVALUACIÓN DE ATRIBUTOS DE CALIDAD ESTADÍSTICA",
       "Etapa 2 · Caracterización. Escala 0-3: 0 no cumple / 1 parcial sin documentar / 2 cumple con vacíos / 3 cumple plenamente documentado. Los pesos relativos son los del modelo de priorización de este instrumento.", num)
encabezados(ws, PRIMERA - 1, COLS_CAL, alturas=86)
ids(ws)
nombre_ref(ws)
estilo_datos(ws, (PRIMERA, ULTIMA), num, altura=30)

dv03 = DataValidation(type="list", formula1='"0,1,2,3"', allow_blank=True,
                      error="Valore entre 0 y 3.", errorTitle="Valor no válido")
ws.add_data_validation(dv03)
dv03.add(f"C{PRIMERA}:I{ULTIMA}")

for i in range(N_FILAS):
    f = PRIMERA + i
    c = ws.cell(row=f, column=10,
                value=(f'=IF(COUNT(C{f}:I{f})=0,"",ROUND(SUMPRODUCT(C{f}:I{f}/3,'
                       f'{{0.2,0.15,0.15,0.15,0.15,0.1,0.1}})*100,1))'))
    c.number_format = "0.0"
    c.alignment = Alignment(horizontal="center", vertical="center")
    c.font = Font(name=FUENTE, size=10, bold=True)
    c2 = ws.cell(row=f, column=11,
                 value=(f'=IF(J{f}="","",IF(J{f}>=70,"Apto para uso estadístico",'
                        f'IF(J{f}>=40,"Requiere mejoras — estadística experimental",'
                        f'"No apto — mejoras urgentes")))'))
    c2.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    c2.font = Font(name=FUENTE, size=9, bold=True)

ws.conditional_formatting.add(
    f"J{PRIMERA}:J{ULTIMA}",
    ColorScaleRule(start_type="num", start_value=0, start_color="F8696B",
                   mid_type="num", mid_value=50, mid_color="FFEB84",
                   end_type="num", end_value=100, end_color="63BE7B"))
ws.conditional_formatting.add(
    f"K{PRIMERA}:K{ULTIMA}",
    CellIsRule(operator="equal", formula=[f'$K{PRIMERA}="No apto — mejoras urgentes"'],
               fill=PatternFill("solid", fgColor=ROJO)))
ws.freeze_panes = f"C{PRIMERA}"
ws.auto_filter.ref = f"A{PRIMERA - 1}:{get_column_letter(num)}{ULTIMA}"

# ============================================================== 4_PRIORIZACION
ws = wb.create_sheet("4_Priorizacion")
ws.sheet_view.showGridLines = False
COLS_PRI = [
    ("ID", 7),
    ("Nombre del registro", 28),
    ("Potencial de uso estadístico\n(0-100)", 15),
    ("Demanda externa / institucional\n(0-100)", 15),
    ("Factibilidad de mejora\n(0-100)", 15),
    ("Índice de Calidad\n(0-100)", 12),
    ("Brecha de calidad\n(100 − IC)", 12),
    ("Índice de Priorización\n(0-100)", 13),
    ("Ranking", 8),
    ("Nivel de prioridad", 26),
    ("Tipo de intervención sugerida", 30),
    ("Justificación de la priorización", 46),
]
num = len(COLS_PRI)
titulo(ws, "4. PRIORIZACIÓN DE REGISTROS PARA FORTALECIMIENTO",
       "Etapa 3 · Conclusiones. IP = 35 % Potencial + 15 % Demanda + 25 % Factibilidad + 25 % Brecha de calidad. Diligencie sólo las columnas C, D, E y L; el resto se calcula automáticamente.", num)
encabezados(ws, PRIMERA - 1, COLS_PRI, alturas=58)
ids(ws)
nombre_ref(ws)
estilo_datos(ws, (PRIMERA, ULTIMA), num, altura=30)

dv100 = DataValidation(type="whole", operator="between", formula1="0", formula2="100",
                       allow_blank=True, error="Ingrese un valor entero entre 0 y 100.",
                       errorTitle="Fuera de rango")
ws.add_data_validation(dv100)
dv100.add(f"C{PRIMERA}:E{ULTIMA}")

for i in range(N_FILAS):
    f = PRIMERA + i
    ws.cell(row=f, column=6,
            value=f'=IFERROR(IF(INDEX(\'3_Calidad\'!$J:$J,MATCH($A{f},\'3_Calidad\'!$A:$A,0))="","",INDEX(\'3_Calidad\'!$J:$J,MATCH($A{f},\'3_Calidad\'!$A:$A,0))),"")'
            ).number_format = "0.0"
    ws.cell(row=f, column=7, value=f'=IF($F{f}="","",ROUND(100-$F{f},1))').number_format = "0.0"
    ws.cell(row=f, column=8,
            value=f'=IF(OR($C{f}="",$D{f}="",$E{f}="",$F{f}=""),"",ROUND(0.35*$C{f}+0.15*$D{f}+0.25*$E{f}+0.25*(100-$F{f}),1))'
            ).number_format = "0.0"
    ws.cell(row=f, column=9, value=f'=IF($H{f}="","",RANK($H{f},$H${PRIMERA}:$H${ULTIMA}))')
    ws.cell(row=f, column=10,
            value=(f'=IF($H{f}="","",IF($H{f}>=75,"Prioridad 1 — Intervención inmediata",'
                   f'IF($H{f}>=60,"Prioridad 2 — Plan de fortalecimiento",'
                   f'IF($H{f}>=45,"Prioridad 3 — Mejora incremental","Prioridad 4 — Seguimiento"))))'))
    ws.cell(row=f, column=11,
            value=(f'=IF(OR($C{f}="",$E{f}="",$F{f}=""),"",'
                   f'IF($F{f}>=70,"Consolidación — brechas puntuales",'
                   f'IF(AND($C{f}>=60,$E{f}>=60),"Quick win — fortalecer primero",'
                   f'IF(AND($C{f}>=60,$E{f}<60),"Proyecto estratégico",'
                   f'IF(AND($C{f}<60,$E{f}>=60),"Mejora táctica","Monitoreo")))))'))
    for col in (6, 7, 8, 9):
        cel = ws.cell(row=f, column=col)
        cel.alignment = Alignment(horizontal="center", vertical="center")
        cel.font = Font(name=FUENTE, size=10, bold=(col == 8))
    for col in (10, 11):
        cel = ws.cell(row=f, column=col)
        cel.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cel.font = Font(name=FUENTE, size=9, bold=True)

ws.conditional_formatting.add(
    f"H{PRIMERA}:H{ULTIMA}",
    ColorScaleRule(start_type="num", start_value=30, start_color="F8696B",
                   mid_type="num", mid_value=60, mid_color="FFEB84",
                   end_type="num", end_value=90, end_color="63BE7B"))
for op, formula, color in (
    ("equal", f'$J{PRIMERA}="Prioridad 1 — Intervención inmediata"', "C6EFCE"),
    ("equal", f'$J{PRIMERA}="Prioridad 2 — Plan de fortalecimiento"', "FFEB9C"),
    ("equal", f'$J{PRIMERA}="Prioridad 3 — Mejora incremental"', "FFCC99"),
    ("equal", f'$J{PRIMERA}="Prioridad 4 — Seguimiento"', "E7E6E6"),
):
    ws.conditional_formatting.add(
        f"J{PRIMERA}:K{ULTIMA}",
        CellIsRule(operator=op, formula=[formula], fill=PatternFill("solid", fgColor=color)))

ws.freeze_panes = f"C{PRIMERA}"
ws.auto_filter.ref = f"A{PRIMERA - 1}:{get_column_letter(num)}{ULTIMA}"

# =============================================================== 5_PLAN_MEJORA
ws = wb.create_sheet("5_Plan_Mejora")
ws.sheet_view.showGridLines = False
COLS_PLAN = [
    ("ID registro", 10),
    ("Nombre del registro", 26),
    ("N.º", 6),
    ("Hallazgo / oportunidad de mejora", 42),
    ("Condición mínima o atributo afectado", 22),
    ("Acción de fortalecimiento propuesta", 44),
    ("Producto / entregable verificable", 30),
    ("Responsable (área / cargo)", 22),
    ("Fecha inicio", 12),
    ("Fecha fin", 12),
    ("Recursos requeridos", 20),
    ("Indicador de seguimiento", 30),
    ("Evidencia de cumplimiento", 28),
    ("Estado", 12),
]
num = len(COLS_PLAN)
titulo(ws, "5. PLAN DE MEJORAMIENTO Y FORTALECIMIENTO POR REGISTRO",
       "Etapa 3 · Recomendaciones. Un registro puede tener varias filas (una por hallazgo). Cada acción debe ser verificable, con responsable, plazo e indicador.", num)
encabezados(ws, PRIMERA - 1, COLS_PLAN, alturas=48)
estilo_datos(ws, (PRIMERA, PRIMERA + 59), num, altura=36)

for i in range(60):
    ws.cell(row=PRIMERA + i, column=9).number_format = "dd/mm/yyyy"
    ws.cell(row=PRIMERA + i, column=10).number_format = "dd/mm/yyyy"

dv_estado = DataValidation(type="list", formula1='"No iniciado,En ejecución,Cumplido,Reprogramado,Cancelado"', allow_blank=True)
dv_cond = DataValidation(type="list",
                         formula1='"C1,C2,C3,C4,C5,C6,C7,C8,C9,C10,C11,C12,C13,AT1 Pertinencia,AT2 Credibilidad,AT3 Oportunidad,AT4 Accesibilidad,AT5 Coherencia,AT6 Precisión,AT7 Completitud"',
                         allow_blank=True)
ws.add_data_validation(dv_estado)
ws.add_data_validation(dv_cond)
dv_estado.add(f"N{PRIMERA}:N{PRIMERA + 59}")
dv_cond.add(f"E{PRIMERA}:E{PRIMERA + 59}")

ws.freeze_panes = f"C{PRIMERA}"
ws.auto_filter.ref = f"A{PRIMERA - 1}:{get_column_letter(num)}{PRIMERA + 59}"

# =================================================================== 6_RESUMEN
ws = wb.create_sheet("6_Resumen")
ws.sheet_view.showGridLines = False
for col, w in (("A", 3), ("B", 44), ("C", 16), ("D", 16), ("E", 50)):
    ws.column_dimensions[col].width = w

ws.merge_cells("B2:E2")
c = ws["B2"]
c.value = "TABLERO DE RESULTADOS DEL DIAGNÓSTICO"
c.font = Font(name=FUENTE, size=15, bold=True, color=BLANCO)
c.fill = PatternFill("solid", fgColor=AZUL)
c.alignment = Alignment(vertical="center", indent=1)
ws.row_dimensions[2].height = 30

ws.merge_cells("B3:E3")
c = ws["B3"]
c.value = ("Cálculo automático sobre las hojas 1 a 5. Actualice los datos de entrada y este tablero se "
           "recalcula; no requiere diligenciamiento manual.")
c.font = Font(name=FUENTE, size=9, italic=True, color="404040")
c.alignment = Alignment(wrap_text=True, vertical="center", indent=1)

IND = [
    ("Registros administrativos inventariados", '=COUNTA(\'1_Inventario\'!$B$5:$B$34)', "Número de filas con nombre de registro"),
    ("Registros con diagnóstico de condiciones mínimas", '=COUNT(\'2_Condiciones\'!$P$5:$P$34)', "Filas con las 13 condiciones valoradas"),
    ("Registros con evaluación de calidad", '=COUNT(\'3_Calidad\'!$J$5:$J$34)', "Filas con los 7 atributos valorados"),
    ("Cumplimiento promedio de condiciones mínimas", '=IFERROR(AVERAGE(\'2_Condiciones\'!$P$5:$P$34),0)', "% promedio de las 13 condiciones"),
    ("Índice de Calidad Estadística promedio", '=IFERROR(AVERAGE(\'3_Calidad\'!$J$5:$J$34),0)', "Escala 0-100"),
    ("Registros aptos para uso estadístico", '=COUNTIF(\'3_Calidad\'!$K$5:$K$34,"Apto para uso estadístico")', "IC ≥ 70"),
    ("Registros que requieren mejoras", '=COUNTIF(\'3_Calidad\'!$K$5:$K$34,"Requiere mejoras — estadística experimental")', "40 ≤ IC < 70"),
    ("Registros no aptos (mejoras urgentes)", '=COUNTIF(\'3_Calidad\'!$K$5:$K$34,"No apto — mejoras urgentes")', "IC < 40"),
    ("Prioridad 1 — Intervención inmediata", '=COUNTIF(\'4_Priorizacion\'!$J$5:$J$34,"Prioridad 1 — Intervención inmediata")', "IP ≥ 75"),
    ("Prioridad 2 — Plan de fortalecimiento", '=COUNTIF(\'4_Priorizacion\'!$J$5:$J$34,"Prioridad 2 — Plan de fortalecimiento")', "60 ≤ IP < 75"),
    ("Prioridad 3 — Mejora incremental", '=COUNTIF(\'4_Priorizacion\'!$J$5:$J$34,"Prioridad 3 — Mejora incremental")', "45 ≤ IP < 60"),
    ("Prioridad 4 — Seguimiento", '=COUNTIF(\'4_Priorizacion\'!$J$5:$J$34,"Prioridad 4 — Seguimiento")', "IP < 45"),
    ("Acciones de mejora formuladas", '=COUNTA(\'5_Plan_Mejora\'!$D$5:$D$64)', "Filas del plan de mejoramiento"),
    ("Acciones cumplidas", '=COUNTIF(\'5_Plan_Mejora\'!$N$5:$N$64,"Cumplido")', "Estado «Cumplido»"),
]

fila = 5
banda(ws, fila, 5, "INDICADORES GENERALES DEL INVENTARIO")
for i in range(5):
    ws.cell(row=fila, column=1 + i).fill = PatternFill("solid", fgColor=AZUL_M)
    ws.cell(row=fila, column=1 + i).font = Font(name=FUENTE, size=10, bold=True, color=BLANCO)
fila += 1
for nombre, formula, nota in IND:
    ws.cell(row=fila, column=2, value=nombre).font = Font(name=FUENTE, size=10, bold=True)
    ws.cell(row=fila, column=2).alignment = Alignment(vertical="center", indent=1)
    c = ws.cell(row=fila, column=3, value=formula)
    c.font = Font(name=FUENTE, size=12, bold=True, color=AZUL)
    c.alignment = Alignment(horizontal="center", vertical="center")
    c.fill = PatternFill("solid", fgColor=AMARILLO)
    ws.cell(row=fila, column=4, value=nota).font = Font(name=FUENTE, size=8, italic=True, color="595959")
    ws.cell(row=fila, column=4).alignment = Alignment(vertical="center", indent=1)
    ws.cell(row=fila, column=5).border = Border(bottom=Side(style="hair", color="BFBFBF"))
    for col in (2, 3, 4):
        ws.cell(row=fila, column=col).border = BORDE
    ws.row_dimensions[fila].height = 20
    fila += 1

# Top 10 por priorización
fila += 1
banda(ws, fila, 5, "TOP 10 — REGISTROS PRIORIZADOS PARA FORTALECIMIENTO (ordenados por IP)")
for i in range(5):
    ws.cell(row=fila, column=1 + i).fill = PatternFill("solid", fgColor=AZUL_M)
    ws.cell(row=fila, column=1 + i).font = Font(name=FUENTE, size=10, bold=True, color=BLANCO)
fila += 1

cab = ["#", "Registro administrativo", "IP", "Nivel de prioridad"]
for i, t in enumerate(cab, start=2):
    c = ws.cell(row=fila, column=i, value=t)
    c.font = Font(name=FUENTE, size=9, bold=True, color=BLANCO)
    c.fill = PatternFill("solid", fgColor=GRIS)
    c.border = BORDE
fila += 1

for k in range(1, 11):
    ws.cell(row=fila, column=2, value=k).alignment = Alignment(horizontal="center", vertical="center")
    ws.cell(row=fila, column=3,
            value=(f'=IFERROR(INDEX(\'4_Priorizacion\'!$B$5:$B$34,'
                   f'MATCH(SMALL(\'4_Priorizacion\'!$I$5:$I$34,{k}),\'4_Priorizacion\'!$I$5:$I$34,0)),"")'))
    ws.cell(row=fila, column=4,
            value=(f'=IFERROR(INDEX(\'4_Priorizacion\'!$H$5:$H$34,'
                   f'MATCH(SMALL(\'4_Priorizacion\'!$I$5:$I$34,{k}),\'4_Priorizacion\'!$I$5:$I$34,0)),"")'
                   ).number_format if False else None)
    ws.cell(row=fila, column=4,
            value=(f'=IFERROR(INDEX(\'4_Priorizacion\'!$H$5:$H$34,'
                   f'MATCH(SMALL(\'4_Priorizacion\'!$I$5:$I$34,{k}),\'4_Priorizacion\'!$I$5:$I$34,0)),"")'))
    ws.cell(row=fila, column=4).number_format = "0.0"
    ws.cell(row=fila, column=5,
            value=(f'=IFERROR(INDEX(\'4_Priorizacion\'!$J$5:$J$34,'
                   f'MATCH(SMALL(\'4_Priorizacion\'!$I$5:$I$34,{k}),\'4_Priorizacion\'!$I$5:$I$34,0)),"")'))
    for col in range(2, 6):
        cel = ws.cell(row=fila, column=col)
        cel.border = BORDE
        cel.font = Font(name=FUENTE, size=9, bold=(col == 4))
        if cel.alignment.horizontal != "center":
            cel.alignment = Alignment(vertical="center", wrap_text=True, indent=1)
    ws.row_dimensions[fila].height = 22
    fila += 1

# ============================================================ propiedades doc
wb.properties.title = "Inventario y diagnóstico de registros administrativos misionales 2026"
wb.properties.subject = "Metodología de diagnóstico de registros administrativos — DANE"
wb.properties.creator = "Análisis de información — Sistema Estadístico Nacional"
wb.properties.description = ("Aplicación de la Metodología de Diagnóstico de Registros Administrativos "
                             "para su aprovechamiento estadístico (DANE, 2018).")

# --------------------------------------------------------- datos pre-cargados ---
def cargar_datos():
    """Vuelca el dataset ANI sobre las hojas 1 a 5."""
    inv = wb["1_Inventario"]
    cond = wb["2_Condiciones"]
    cal = wb["3_Calidad"]
    pri = wb["4_Priorizacion"]
    plan = wb["5_Plan_Mejora"]

    fila_plan = PRIMERA
    for i, r in enumerate(REGISTROS):
        f = PRIMERA + i
        # --- inventario ---
        inv.cell(row=f, column=1, value=r["id"])
        vals = [r["nombre"], "Agencia Nacional de Infraestructura — ANI", r["dependencia"],
                r["proceso"], r["objetivo"], r["norma"], r["unidad"], r["variables"],
                r["periodicidad"], r["cobertura"], r["instrumento"], r["sistema"],
                r["uso_actual"], r["tema"], r["uso_potencial"], r["demanda_txt"],
                r["responsable"], r["observaciones"]]
        for j, v in enumerate(vals, start=2):
            c = inv.cell(row=f, column=j, value=v)
            c.font = Font(name=FUENTE, size=9)
            c.alignment = Alignment(vertical="top", wrap_text=True,
                                    horizontal="center" if j in (10, 11, 14) else "left")
        # --- condiciones ---
        cond.cell(row=f, column=1, value=r["id"])
        for j, v in enumerate(r["condiciones"], start=3):
            c = cond.cell(row=f, column=j, value=v)
            c.alignment = Alignment(horizontal="center", vertical="center")
            c.font = Font(name=FUENTE, size=10)
        # --- calidad ---
        cal.cell(row=f, column=1, value=r["id"])
        for j, v in enumerate(r["atributos"], start=3):
            c = cal.cell(row=f, column=j, value=v)
            c.alignment = Alignment(horizontal="center", vertical="center")
            c.font = Font(name=FUENTE, size=10)
        c = cal.cell(row=f, column=12, value=r["just_calidad"])
        c.alignment = Alignment(vertical="top", wrap_text=True)
        c.font = Font(name=FUENTE, size=8)
        cal.row_dimensions[f].height = 62
        # --- priorización ---
        pri.cell(row=f, column=1, value=r["id"])
        for j, k in ((3, "sc_potencial"), (4, "sc_demanda"), (5, "sc_factibilidad")):
            c = pri.cell(row=f, column=j, value=r[k])
            c.alignment = Alignment(horizontal="center", vertical="center")
            c.font = Font(name=FUENTE, size=10)
        c = pri.cell(row=f, column=12, value=r["just_prioridad"])
        c.alignment = Alignment(vertical="top", wrap_text=True)
        c.font = Font(name=FUENTE, size=8)
        pri.row_dimensions[f].height = 46
        # --- plan de mejora ---
        for k, a in enumerate(r["acciones"], start=1):
            plan.cell(row=fila_plan, column=1, value=r["id"])
            plan.cell(row=fila_plan, column=2, value=r["nombre"])
            plan.cell(row=fila_plan, column=3, value=k)
            for col, key in ((4, "hallazgo"), (5, "ref"), (6, "accion"), (7, "producto"),
                             (8, "resp"), (11, "recursos"), (12, "indicador"),
                             (13, "evidencia"), (14, "estado")):
                plan.cell(row=fila_plan, column=col, value=a[key])
            import datetime as _dt
            for col, key in ((9, "ini"), (10, "fin")):
                y, m, d = map(int, a[key].split("-"))
                plan.cell(row=fila_plan, column=col, value=_dt.date(y, m, d))
            for col in range(1, 15):
                cel = plan.cell(row=fila_plan, column=col)
                cel.font = Font(name=FUENTE, size=8.5)
                cel.alignment = Alignment(vertical="top", wrap_text=True,
                                          horizontal="center" if col in (1, 3, 9, 10, 14) else "left")
            plan.row_dimensions[fila_plan].height = 48
            fila_plan += 1
    return fila_plan - 1

ultima_plan = cargar_datos()

# ------------------------------------------------- hoja 7: diccionario de campos
ws = wb.create_sheet("7_Diccionario")
ws.sheet_view.showGridLines = False
COLS_DIC = [("Hoja", 16), ("Campo / columna", 46), ("Definición operativa", 76),
            ("Valores admitidos / dominio", 40), ("Fuente de verificación", 34)]
num = len(COLS_DIC)
titulo(ws, "7. DICCIONARIO DE CAMPOS DEL INSTRUMENTO",
       "Definición, dominio y fuente de verificación de cada campo. Facilita la auditoría del diligenciamiento y la transferencia del instrumento.", num)
encabezados(ws, 4, COLS_DIC, alturas=30)

DICC = [
 ("1_Inventario", "ID", "Identificador único del registro dentro del inventario. Estable durante todo el ejercicio.", "RA-01 … RA-30", "Asignación del analista"),
 ("1_Inventario", "Nombre del registro administrativo", "Denominación oficial con la que la entidad conoce el registro (no el nombre del sistema ni del formato).", "Texto", "Acto administrativo, manual del registro, ficha técnica"),
 ("1_Inventario", "Dependencia / área responsable", "Área que produce, administra o custodia el registro a nivel nacional o territorial.", "Texto", "Estructura orgánica, acto de delegación"),
 ("1_Inventario", "Proceso misional asociado", "Proceso del mapa institucional (MIPG) en cuyo marco se produce el registro.", "Texto", "Caracterización de procesos"),
 ("1_Inventario", "Objetivo del registro", "Finalidad administrativa que justifica la captura del dato: para qué se diseñó y sobre qué fuentes.", "Texto", "Norma de creación, manual"),
 ("1_Inventario", "Fundamento normativo", "Ley, decreto, resolución u acto que obliga a producir el registro y garantiza su continuidad.", "Texto con número y año", "Normograma institucional"),
 ("1_Inventario", "Unidad de observación", "Entidad elemental sobre la que se registra la información.", "Persona, hogar, vivienda, empresa, predio, trámite, evento", "Diccionario de datos, formulario"),
 ("1_Inventario", "Variables principales captadas", "Variables temáticas, de identificación y de ubicación más relevantes para el uso estadístico.", "Texto", "Diccionario de datos, formulario"),
 ("1_Inventario", "Periodicidad de recolección", "Frecuencia con la que se captura el dato en la fuente.", "Lista: continua, diaria, semanal, mensual, trimestral, semestral, anual, eventual", "Procedimiento, calendario"),
 ("1_Inventario", "Cobertura geográfica", "Alcance territorial real de la captación (no el deseado).", "Nacional, departamental, municipal, centro poblado, local", "Base de datos (DIVIPOLA), informe de cobertura"),
 ("1_Inventario", "Instrumento y medio de recolección", "Formulario o mecanismo y canal usado para capturar el dato.", "Texto", "Formulario, instructivo"),
 ("1_Inventario", "Sistema de información", "Aplicativo o herramienta tecnológica que soporta la captura y el procesamiento.", "Texto", "Ficha técnica del sistema"),
 ("1_Inventario", "Uso estadístico actual", "Explotación estadística que hoy se hace del registro.", "Lista de usos del instrumento", "Entrevista con el área, publicaciones"),
 ("1_Inventario", "Tema / sector", "Ámbito temático del registro conforme a la clasificación sectorial del SEN.", "Salud, educación, protección social, económico, ambiental, etc.", "Clasificación temática SEN"),
 ("1_Inventario", "Tipo de uso estadístico potencial", "Uso que podría darse al registro si se fortalece (marco, estadística derivada, contraste, completitud).", "Lista de usos del instrumento", "Análisis del equipo diagnóstico"),
 ("1_Inventario", "Demanda que satisface", "Necesidad de información, política pública, indicador ODS o compromiso internacional atendido.", "Texto", "PND, CONPES, Plan Estadístico Nacional, agenda ODS"),
 ("1_Inventario", "Observaciones del analista", "Alertas de calidad de la información, vacíos documentales o riesgos identificados en el levantamiento.", "Texto", "Juicio técnico del analista"),

 ("2_Condiciones", "C1 … C13", "Valoración binaria de cada condición técnica mínima del DANE (diseño C1-C10, procesamiento C11-C13).", "1 = cumple con evidencia · 0 = no cumple o sin evidencia", "Anexo C del formulario de características técnicas (DANE)"),
 ("2_Condiciones", "% Cumplimiento de condiciones", "Promedio simple de las 13 condiciones. Fórmula; no diligenciar.", "0 % – 100 %", "Cálculo automático"),
 ("2_Condiciones", "Nivel de madurez técnica", "Clasificación derivada del porcentaje de cumplimiento.", "Alta ≥ 85 % · Media ≥ 60 % · Baja < 60 %", "Cálculo automático"),

 ("3_Calidad", "AT1 … AT7", "Puntaje 0-3 de cada atributo de calidad estadística y de exhaustividad.", "0, 1, 2, 3", "Ficha de revisión de calidad de la base de datos y documentación del registro"),
 ("3_Calidad", "Índice de Calidad Estadística", "Suma ponderada de los siete atributos normalizada a 0-100.", "0 – 100", "Cálculo automático"),
 ("3_Calidad", "Nivel de aprovechamiento", "Clasificación del registro según su índice de calidad.", "Apto ≥ 70 · Requiere mejoras 40-69,9 · No apto < 40", "Cálculo automático"),
 ("3_Calidad", "Justificación / evidencia", "Sustento del puntaje asignado: documento, indicador o verificación realizada.", "Texto", "Evidencia documental y pruebas sobre la base de datos"),

 ("4_Priorizacion", "Potencial de uso estadístico", "Capacidad del registro de responder necesidades de política, indicadores, marcos o desagregación.", "Entero 0 – 100", "Juicio técnico sustentado en la hoja 1"),
 ("4_Priorizacion", "Demanda externa / institucional", "Intensidad de la demanda de información sobre el registro y obligatoriedad de reporte.", "Entero 0 – 100", "Requerimientos recibidos, normas de reporte, acuerdos"),
 ("4_Priorizacion", "Factibilidad de mejora", "Viabilidad de ejecutar el fortalecimiento: base digital, respaldo directivo, recursos y competencias.", "Entero 0 – 100", "Diagnóstico institucional de capacidad"),
 ("4_Priorizacion", "Brecha de calidad", "Margen de mejora disponible: 100 menos el índice de calidad.", "0 – 100", "Cálculo automático"),
 ("4_Priorizacion", "Índice de Priorización", "35 % potencial + 15 % demanda + 25 % factibilidad + 25 % brecha de calidad.", "0 – 100", "Cálculo automático"),
 ("4_Priorizacion", "Ranking", "Posición del registro frente a los demás según el índice de priorización.", "1 – n", "Cálculo automático"),
 ("4_Priorizacion", "Nivel de prioridad", "Categoría de intervención derivada del índice.", "P1 ≥ 75 · P2 60-74,9 · P3 45-59,9 · P4 < 45", "Cálculo automático"),
 ("4_Priorizacion", "Tipo de intervención sugerida", "Cuadrante estratégico según potencial y factibilidad.", "Quick win, proyecto estratégico, mejora táctica, monitoreo", "Cálculo automático"),
 ("4_Priorizacion", "Justificación de la priorización", "Razón sustantiva de la posición del registro en el ranking.", "Texto", "Análisis del equipo diagnóstico"),

 ("5_Plan_Mejora", "Hallazgo / oportunidad de mejora", "Brecha concreta identificada en el diagnóstico, redactada como hecho verificable.", "Texto", "Hojas 2 y 3"),
 ("5_Plan_Mejora", "Condición o atributo afectado", "Elemento del diagnóstico al que responde la acción.", "C1-C13, AT1-AT7", "Lista del instrumento"),
 ("5_Plan_Mejora", "Acción de fortalecimiento", "Acción concreta, ejecutable y atribuible que cierra la brecha.", "Texto (verbo en infinitivo)", "Formulación del equipo"),
 ("5_Plan_Mejora", "Producto / entregable verificable", "Documento o artefacto que demuestra la ejecución de la acción.", "Texto", "Plan de trabajo"),
 ("5_Plan_Mejora", "Indicador de seguimiento", "Medida que permite verificar el avance y el logro de la acción.", "Texto con fórmula o meta", "Plan de mejoramiento"),
 ("5_Plan_Mejora", "Estado", "Situación actual de la acción.", "No iniciado, en ejecución, cumplido, reprogramado, cancelado", "Seguimiento periódico"),
 ("6_Resumen", "Indicadores del tablero", "Resultados agregados del inventario y del diagnóstico. Fórmulas; no diligenciar.", "Valor calculado", "Cálculo automático sobre las hojas 1 a 5"),
]
fila = 5
for hoja, campo, defin, dominio, fuente in DICC:
    for col, val in enumerate((hoja, campo, defin, dominio, fuente), start=1):
        c = ws.cell(row=fila, column=col, value=val)
        c.font = Font(name=FUENTE, size=8.5, bold=(col == 2))
        c.alignment = Alignment(vertical="top", wrap_text=True, indent=1 if col in (2, 3) else 0)
        c.border = BORDE
    ws.row_dimensions[fila].height = 30
    fila += 1
ws.freeze_panes = "A5"
ws.auto_filter.ref = f"A4:E{fila - 1}"

wb.calculation.fullCalcOnLoad = True

destino = "matriz/2026_09_22_inventario_registros_administrativos_misionales.xlsx"
os.makedirs(os.path.dirname(destino), exist_ok=True)
wb.save(destino)
print("OK ->", destino)
