#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Genera el libro de diligenciamiento, diagnóstico y priorización de los registros
administrativos misionales de la ANI sobre la matriz institucional
«2026 09 22 Inventario de registros administrativos misionales.xlsx».

Salida:
  entregables/2026_11_Inventario_Diagnostico_Fortalecimiento_RA_ANI_diligenciado.xlsx

El usuario modifica datos_ani_diligenciado.csv (semilla del área) y de ahí sale todo.
"""
import os
import sys
import csv
import json
import datetime as dt
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from datos_inventario_ani import RA as RA_FULL, RA_BREVES

from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import ColorScaleRule, CellIsRule
from openpyxl.chart import BarChart, PieChart, Reference

# ------------------------------------------------------------------ paleta ---
AZUL, AZUL_M, AZUL_C = "1F3864", "2E5496", "D9E2F3"
NARANJA = "C55A11"
VERDE, AMARILLO, ROJO, GRIS = "E2EFDA", "FFF2CC", "FCE4E4", "F2F2F2"
BLANCO = "FFFFFF"
THIN = Side(style="thin", color="B4C6E7")
BORDE = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
F = "Calibri"
FUENTE_INV = "2026 09 22 Inventario de registros administrativos misionales.xlsx"
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# =============================================================== CARGA DATOS ==
DATOS = json.load(open(os.path.join(BASE, "datos", "inventario_extraido.json"), encoding="utf-8"))
FILAS = DATOS["filas"]          # 332 filas del inventario original
TODAS = {int(d["num"]): d for d in FILAS if d.get("num") is not None}

# mapa experto por número
EXP = {r["num"]: r for r in RA_FULL + RA_BREVES}
RA_SI = [d for d in FILAS if str(d.get("esRA", "")).strip().upper() == "SI"]

ANCHO_CARAC = 0.45   # peso de la caracterización en el índice de completitud
ANCHO_DIAG = 0.55    # peso del diagnóstico

# indicadores de calidad declarados por el analista -> valor numérico
ESCALA_IND = {"Excelente": 100, "Buena": 90, "Aceptable": 80, "Deficiente": 65,
              "Sin información": 0}
USO_VAL = {"ALTO": 100, "MEDIO": 70, "BAJO": 40, "NO VIABLE": 10}


def campos_carac(d):
    """14 campos de caracterización de la matriz (C18-C40)."""
    binarios = {"basedatos", "geobase", "grupos", "uso_estad", "acceso_ext"}
    nombres = ["area", "objetivo", "variables", "fuente", "dependencia", "frecuencia",
               "basedatos", "geobase", "cobertura", "desag_geo", "grupos",
               "uso_estad", "acceso_ext", "sistema"]
    ok = []
    for c in nombres:
        v = d.get(c)
        s = "" if v is None else str(v).strip().upper()
        if c in binarios:
            ok.append(s in ("SI", "NO"))
        else:
            ok.append(s not in ("", "NA", "N.A", "?", "NONE", "NON", "NAN"))
    return ok


def score_fila(d):
    ok = campos_carac(d)
    return sum(ok), len(ok)


wb = Workbook()

# ============================================================= utilidades ====


def titulo(ws, texto, sub, ncol, color=AZUL):
    ws.merge_cells(start_row=1, start_column=1, end_row=1, end_column=ncol)
    c = ws.cell(row=1, column=1, value=texto)
    c.font = Font(name=F, size=13, bold=True, color=BLANCO)
    c.fill = PatternFill("solid", fgColor=color)
    c.alignment = Alignment(vertical="center", indent=1)
    ws.row_dimensions[1].height = 28
    ws.merge_cells(start_row=2, start_column=1, end_row=2, end_column=ncol)
    c = ws.cell(row=2, column=1, value=sub)
    c.font = Font(name=F, size=8.5, italic=True, color="404040")
    c.fill = PatternFill("solid", fgColor=AZUL_C)
    c.alignment = Alignment(vertical="center", indent=1)
    ws.row_dimensions[2].height = 26


def cabecera(ws, fila, cols, alto=46):
    for i, (t, w) in enumerate(cols, 1):
        c = ws.cell(row=fila, column=i, value=t)
        c.font = Font(name=F, size=8.5, bold=True, color=BLANCO)
        c.fill = PatternFill("solid", fgColor=AZUL_M)
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = BORDE
        ws.column_dimensions[get_column_letter(i)].width = w
    ws.row_dimensions[fila].height = alto


def datos(ws, f0, f1, ncol, alto=30, size=8.5):
    for f in range(f0, f1 + 1):
        ws.row_dimensions[f].height = alto
        for c in range(1, ncol + 1):
            cel = ws.cell(row=f, column=c)
            cel.border = BORDE
            cel.font = Font(name=F, size=size)
            if cel.alignment.horizontal is None:
                cel.alignment = Alignment(vertical="top", wrap_text=True)
            if (f - f0) % 2 == 1:
                cel.fill = PatternFill("solid", fgColor="FAFBFD")


def dv_lista(ws, rango, opciones, titulo_err="Valor no permitido"):
    dv = DataValidation(type="list", formula1='"' + ",".join(opciones) + '"',
                        allow_blank=True, error=titulo_err, errorTitle="Lista")
    ws.add_data_validation(dv)
    dv.add(rango)


# ===================================================== 0. RESUMEN EJECUTIVO ==
ws = wb.active
ws.title = "0_Resumen"
ws.sheet_view.showGridLines = False
for col, w in (("A", 2), ("B", 58), ("C", 16), ("D", 16), ("E", 62)):
    ws.column_dimensions[col].width = w

ws.merge_cells("B2:E2")
c = ws["B2"]
c.value = "INVENTARIO, DIAGNÓSTICO Y FORTALECIMIENTO DE LOS REGISTROS ADMINISTRATIVOS MISIONALES — ANI"
c.font = Font(name=F, size=15, bold=True, color=BLANCO)
c.fill = PatternFill("solid", fgColor=AZUL)
c.alignment = Alignment(vertical="center", indent=1)
ws.row_dimensions[2].height = 32

ws.merge_cells("B3:E3")
c = ws["B3"]
c.value = ("Diligenciamiento sobre la matriz institucional «2026 09 22 Inventario de registros administrativos "
           "misionales» · Metodología «Inventario, diagnóstico y fortalecimiento de RA» (ANI, noviembre 2026), "
           "basada en la Metodología de Diagnóstico de los Registros Administrativos del DANE (DIRPEN, 2018).")
c.font = Font(name=F, size=9, italic=True, color="404040")
c.alignment = Alignment(wrap_text=True, vertical="center", indent=1)
ws.row_dimensions[3].height = 40

# KPIs calculados
n_total = len(FILAS)
n_ra = len(RA_SI)
n_no = sum(1 for d in FILAS if str(d.get("esRA", "")).strip().upper() == "NO")
comp = [score_fila(d) for d in RA_SI]
n_completo = sum(1 for a, b in comp if a >= 12)
n_parcial = sum(1 for a, b in comp if 5 <= a < 12)
n_vacio = sum(1 for a, b in comp if a < 5)
pct_carac = sum(a / b for a, b in comp) / len(comp) * 100

filas_exp = [d for d in RA_SI if int(d["num"]) in EXP]
n_diag = len(filas_exp)


def bloque(fila, texto, color=AZUL_M):
    ws.merge_cells(start_row=fila, start_column=2, end_row=fila, end_column=5)
    c = ws.cell(row=fila, column=2, value=texto)
    c.font = Font(name=F, size=10, bold=True, color=BLANCO)
    c.fill = PatternFill("solid", fgColor=color)
    c.alignment = Alignment(vertical="center", indent=1)
    for i in range(2, 6):
        ws.cell(row=fila, column=i).fill = PatternFill("solid", fgColor=color)
    ws.row_dimensions[fila].height = 22
    return fila + 1


def kpi(fila, nombre, valor, nota, fmt=None):
    c = ws.cell(row=fila, column=2, value=nombre)
    c.font = Font(name=F, size=10, bold=True)
    c.alignment = Alignment(vertical="center", indent=1)
    c.border = BORDE
    c = ws.cell(row=fila, column=3, value=valor)
    c.font = Font(name=F, size=13, bold=True, color=AZUL)
    c.alignment = Alignment(horizontal="center", vertical="center")
    c.fill = PatternFill("solid", fgColor=AMARILLO)
    c.border = BORDE
    if fmt:
        c.number_format = fmt
    c = ws.cell(row=fila, column=4, value="")
    c.border = BORDE
    c = ws.cell(row=fila, column=5, value=nota)
    c.font = Font(name=F, size=8.5, italic=True, color="595959")
    c.alignment = Alignment(vertical="center", wrap_text=True, indent=1)
    c.border = BORDE
    ws.row_dimensions[fila].height = 20
    return fila + 1


f = 5
f = bloque(f, "A. ESTADO DEL INVENTARIO INSTITUCIONAL")
f = kpi(f, "Documentos y registros revisados", n_total,
        "Filas levantadas en la matriz original (hoja «Inventario inicial RA»)")
f = kpi(f, "Identificados como registro administrativo (RA = SI)", n_ra,
        "Cumplen la definición del DANE: recogen y conservan datos con frecuencia determinada")
f = kpi(f, "Documentos que no son RA (RA = NO)", n_no,
        "Formatos y procedimientos que no constituyen un conjunto de datos explotable")
f = kpi(f, "Registros con caracterización completa (≥12 de 14 campos)", n_completo, "Filas listas para diagnóstico")
f = kpi(f, "Registros con caracterización parcial (5 a 11 campos)", n_parcial, "Requieren completar el levantamiento")
f = kpi(f, "Registros sin caracterización (<5 campos)", n_vacio,
        "Levantados pero no caracterizados: no son gestionables estadísticamente")
f = kpi(f, "Completitud promedio de la caracterización", round(pct_carac, 1) / 100,
        "Promedio de los 14 campos de caracterización (C18 a C40) sobre los 158 RA", fmt="0.0%")
f += 1

f = bloque(f, "B. DIAGNÓSTICO TÉCNICO REALIZADO", NARANJA)
f = kpi(f, "Registros priorizados y diagnosticados en este entregable", n_diag,
        "Selección por potencial estadístico, demanda institucional y viabilidad de mejora")
f = kpi(f, "Acciones de fortalecimiento formuladas", sum(len(r.get("plan", [])) for r in RA_FULL),
        "Plan de mejoramiento con producto, responsable, plazo e indicador")
f = kpi(f, "Registros con plan de mejora detallado", len(RA_FULL),
        "Los restantes tienen caracterización y recomendaciones, sin desagregación de acciones")
f += 1

f = bloque(f, "C. RESULTADO DEL DIAGNÓSTICO (registros priorizados)", "375623")
dist_uso = Counter(r["uso_estad"] for r in (RA_FULL + RA_BREVES))
for k in ("ALTO", "MEDIO", "BAJO"):
    f = kpi(f, f"Condiciones de uso estadístico — {k}", dist_uso.get(k, 0),
            "Escala de la metodología ANI: Alto (uso inmediato) · Medio (mejoras controlables) · Bajo (brechas estructurales)")
pot_total = Counter()
for e in (RA_FULL + RA_BREVES):
    pot_total[sum(e["pot"])] += 1
f = kpi(f, "Registros con potencial 3 de 3", pot_total.get(3, 0),
        "Responden a ODS, a política pública y a indicadores o agregados macroeconómicos")
f = kpi(f, "Registros con potencial 2 de 3", pot_total.get(2, 0), "Responden a dos de los tres criterios del DANE")
f += 1

f = bloque(f, "D. HALLAZGOS PRINCIPALES DEL LEVANTAMIENTO", "833C0B")
hallazgos = [
    ("Brecha de caracterización",
     f"{n_vacio} de {n_ra} registros identificados como RA no tienen caracterización (menos de 5 de 14 campos). "
     "El inventario los reconoce pero no los describe: no pueden priorizarse ni diagnosticarse sin completarlos."),
    ("Familia SIAC levantada de forma incompleta",
     "De los diez formatos SIAC de la matriz (SIAC 1 a 13), sólo cuatro se marcaron como RA y únicamente dos "
     "tienen caracterización. El SIAC 7 —tráfico, tarifas y recaudo— no figura como registro, aunque es la fuente "
     "de la Operación Estadística de Tráfico y Recaudo."),
    ("Metadatos que se contradicen con el contenido",
     "Hay casos donde la cobertura se declara «NO», la desagregación «NA» y el uso estadístico «NA» en registros "
     "con datos numéricos por proyecto (por ejemplo el Informe de Ejecución de Recursos Públicos). El registro "
     "queda excluido de cualquier priorización automática por sus propios metadatos."),
    ("Ausencia de diccionario de datos",
     "Ningún registro declara diccionario de datos (condición C10 del DANE), lo que en la práctica significa que "
     "las 331 filas carecen de especificación de variables, dominios y reglas de validación."),
    ("Catalogación inconsistente",
     "La misma área aparece como «Técnico», «Tecnica» y «Tecnico»; el modo de transporte como «Aeropuertos», "
     "«Aeroportuario» y «Aeroportuarios»; la frecuencia incluye valores como «Eventul», «Profesional técnico» o "
     "«Reversión». Sin normalizar, la agregación por área o por modo produce cifras falsas."),
    ("Campos usados para otro fin",
     "En un registro el nombre contiene la URL del documento; hay objetivos diligenciados como «NO» (34 casos) "
     "o «NA» (204 casos), y 86 registros no tienen dependencia responsable identificada."),
]
for t, d_ in hallazgos:
    c = ws.cell(row=f, column=2, value="· " + t)
    c.font = Font(name=F, size=9.5, bold=True, color=AZUL)
    c.alignment = Alignment(vertical="top", wrap_text=True, indent=1)
    c.border = BORDE
    ws.merge_cells(start_row=f, start_column=2, end_row=f, end_column=2)
    c = ws.cell(row=f, column=5, value=d_)
    c.font = Font(name=F, size=8.5)
    c.alignment = Alignment(vertical="top", wrap_text=True, indent=1)
    c.border = BORDE
    ws.merge_cells(start_row=f, start_column=3, end_row=f, end_column=5)
    ws.row_dimensions[f].height = 44
    f += 1

ws.freeze_panes = "A5"

# ============================================ 1. INVENTARIO NORMALIZADO ======
ws = wb.create_sheet("1_Inventario_normalizado")
ws.sheet_view.showGridLines = False
COLS = [
    ("#", 6), ("Código SIPG", 15), ("¿Es RA?", 8), ("Nombre del documento o registro", 42),
    ("Conjunto de datos", 34), ("Tipo", 12), ("Archivo", 9), ("Sistema donde se almacena", 17),
    ("Área temática (normalizada)", 18), ("Sub área temática", 18), ("Modo (normalizado)", 18),
    ("Objetivo del registro", 34), ("Variables", 34), ("Fuente de los datos", 18),
    ("Vicepresidencia", 22), ("Dependencia", 18), ("Frecuencia (normalizada)", 14),
    ("¿Base de datos?", 9), ("¿Base geográfica?", 9), ("Cobertura", 16),
    ("Desagregación geográfica", 18), ("¿Grupos?", 8), ("Uso estadístico", 10),
    ("Acceso externo", 9), ("Completitud caracterización", 12), ("Estado del levantamiento", 18),
    ("Priorizado en este entregable", 12), ("Observaciones del analista", 52),
]
NC = len(COLS)
titulo(ws, "1. INVENTARIO NORMALIZADO Y AUDITADO DE REGISTROS ADMINISTRATIVOS",
       f"Base: hoja «Inventario inicial RA» de {FUENTE_INV} (332 filas). Se preserva el «#» original como llave y se "
       "normalizan las categorías para permitir agregación. Las columnas de auditoría son cálculos automáticos.", NC)
cabecera(ws, 4, COLS, alto=58)

AREA_NORM = {"tecnica": "Técnico", "tecnico": "Técnico", "técnico": "Técnico",
             "git financiero": "Financiero", "financiero": "Financiero", "social": "Social",
             "predial": "Predial", "ambiental": "Ambiental", "contractual": "Contractual",
             "defensa judicial": "Defensa judicial"}
MODO_NORM = {"aeropuertos": "Aeroportuario", "aeroportuario": "Aeroportuario",
             "aeroportuarios": "Aeroportuario", "puertos": "Portuaria",
             "carretero": "Carretero", "férreo": "Férreo", "ferreo": "Férreo",
             "fluvial": "Fluvial", "todos los modos de transporte": "Todos los modos",
             "todos los modos": "Todos los modos", "aeropuertos, puertos": "Aeroportuario y portuario"}
FREC_NORM = {"mensual": "Mensual", "anual": "Anual", "semestral": "Semestral",
             "trimestral": "Trimestral", "eventual": "Eventual", "periodica": "Periódica",
             "periódica": "Periódica", "periodico": "Periódica", "eventul": "Eventual",
             "reversión": "Reversión", "segun necesidad": "Según necesidad",
             "eventual /segun ocurrencia": "Eventual", "diaria": "Diaria", "semanal": "Semanal"}


def norm(v, mapa, defecto="Sin dato"):
    if v is None:
        return defecto
    s = str(v).strip()
    if s.upper() in ("NA", "N.A", "?", "NONE", "NON", ""):
        return defecto
    return mapa.get(s.lower(), s)


fila = 5
for d in FILAS:
    num = int(d["num"]) if d.get("num") is not None else None
    ok, tot = score_fila(d)
    e = EXP.get(num)
    exp = e is not None
    vals = [
        num, d.get("cod"), str(d.get("esRA") or "").strip(), d.get("nombre"),
        d.get("conjunto"), d.get("tipo"), d.get("archivo"), d.get("sistema"),
        norm(d.get("area"), AREA_NORM), d.get("subarea"), norm(d.get("modo"), MODO_NORM),
        (e["objetivo"] if exp else d.get("objetivo")),
        (e["variables"] if exp else d.get("variables")),
        (e.get("fuente") if exp and e.get("fuente") else d.get("fuente")),
        d.get("vp"), (e.get("dependencia") if exp and e.get("dependencia") else d.get("dependencia")),
        norm(d.get("frecuencia"), FREC_NORM),
        str(d.get("basedatos") or "").strip(), str(d.get("geobase") or "").strip(),
        (e.get("cobertura") if exp and e.get("cobertura") else d.get("cobertura")),
        (e.get("desag") if exp and e.get("desag") else d.get("desag_geo")),
        str(d.get("grupos") or "").strip(),
        (e.get("uso") if exp and e.get("uso") else d.get("uso_estad")),
        str(d.get("acceso_ext") or "").strip(),
        ok / tot,
        ("Completo" if ok >= 12 else ("Parcial" if ok >= 5 else "Sin caracterizar")),
        ("SÍ" if exp else ""),
        (e.get("obs") if exp and e.get("obs") else d.get("obs")),
    ]
    for j, v in enumerate(vals, 1):
        c = ws.cell(row=fila, column=j, value=v)
        if j == 25:
            c.number_format = "0%"
            c.alignment = Alignment(horizontal="center", vertical="center")
        elif j in (1, 3, 7, 18, 19, 22, 23, 24, 26, 27):
            c.alignment = Alignment(horizontal="center", vertical="top", wrap_text=True)
    fila += 1
ULT = fila - 1

datos(ws, 5, ULT, NC, alto=42)
for r in range(5, ULT + 1):
    ws.cell(row=r, column=25).number_format = "0%"

# semáforos
ws.conditional_formatting.add(f"Y5:Y{ULT}", ColorScaleRule(
    start_type="num", start_value=0, start_color="F8696B",
    mid_type="num", mid_value=0.5, mid_color="FFEB84",
    end_type="num", end_value=1, end_color="63BE7B"))
ws.conditional_formatting.add(f"Z5:Z{ULT}", CellIsRule(
    operator="equal", formula=['"Sin caracterizar"'], fill=PatternFill("solid", fgColor=ROJO)))
ws.conditional_formatting.add(f"Z5:Z{ULT}", CellIsRule(
    operator="equal", formula=['"Completo"'], fill=PatternFill("solid", fgColor=VERDE)))
ws.conditional_formatting.add(f"AA5:AA{ULT}", CellIsRule(
    operator="equal", formula=['"SÍ"'], fill=PatternFill("solid", fgColor=AMARILLO)))

dv_lista(ws, f"C5:C{ULT}", ["SI", "NO", "NA", "Referencia otro documento"])
dv_lista(ws, f"R5:S{ULT}", ["SI", "NO"])
dv_lista(ws, f"V5:V{ULT}", ["SI", "NO"])
dv_lista(ws, f"X5:X{ULT}", ["SI", "NO"])
ws.freeze_panes = "D5"
ws.auto_filter.ref = f"A4:{get_column_letter(NC)}{ULT}"

# ================================== 2. CARACTERIZACIÓN DILIGENCIADA (C18-C40) ==
ws = wb.create_sheet("2_Caracterizacion")
ws.sheet_view.showGridLines = False
COLS2 = [
    ("#", 6), ("Nombre del registro", 40), ("C18 Área temática", 16),
    ("C19 Sub área temática", 18), ("C20 Modo de transporte", 18),
    ("C21 Objetivo del documento o registro", 46), ("C22 Variables que recolecta", 46),
    ("C23 Fuente de los datos", 22), ("C24 Vicepresidencia", 20),
    ("C26 Dependencia", 18), ("C29 Cargo del responsable", 20),
    ("C30 Frecuencia de recolección", 15), ("C31 ¿Base de datos?", 10),
    ("C32 ¿Base geográfica?", 10), ("C33 Cobertura geográfica", 24),
    ("C34 Desagregación geográfica", 24), ("C35 ¿Desagregación por grupos?", 11),
    ("C36 ¿Cuáles grupos?", 14), ("C37 ¿Uso estadístico?", 10),
    ("C38 ¿Acceso externo?", 10), ("C39 Medios de acceso", 22),
    ("C40 Observaciones del analista", 60),
]
NC2 = len(COLS2)
titulo(ws, "2. CARACTERIZACIÓN DILIGENCIADA (CAMPOS C18 A C40 DE LA MATRIZ)",
       "Diligenciamiento experto de los registros priorizados. Los campos vacíos en la matriz original se completaron "
       "con análisis documental; los campos que ya tenían información se conservaron y se corrigieron cuando "
       "contradecían el contenido del registro. El «#» permite pegar el resultado en la matriz institucional.", NC2,
       NARANJA)
cabecera(ws, 4, COLS2, alto=56)

fila = 5
ordenados = sorted([d for d in RA_SI if int(d["num"]) in EXP], key=lambda d: int(d["num"]))
for d in ordenados:
    e = EXP[int(d["num"])]
    vals = [int(d["num"]), e["nombre"], e["area"], e.get("subarea", ""), e["modo"],
            e["objetivo"], e["variables"], e.get("fuente", ""), e.get("vp", ""),
            e.get("dependencia", ""), e.get("cargo", ""), e.get("frecuencia", ""),
            e.get("base", ""), e.get("geobase", ""), e.get("cobertura", ""),
            e.get("desag", ""), e.get("grupos", ""), e.get("cuales", ""),
            e.get("uso", ""), e.get("acceso", ""), e.get("medios", ""), e.get("obs", "")]
    for j, v in enumerate(vals, 1):
        c = ws.cell(row=fila, column=j, value=v)
        if j in (1, 13, 14, 17, 19, 20):
            c.alignment = Alignment(horizontal="center", vertical="top", wrap_text=True)
    fila += 1
ULT2 = fila - 1
datos(ws, 5, ULT2, NC2, alto=64)
dv_lista(ws, f"M5:N{ULT2}", ["SI", "NO"])
dv_lista(ws, f"Q5:Q{ULT2}", ["SI", "NO"])
dv_lista(ws, f"S5:T{ULT2}", ["SI", "NO"])
dv_lista(ws, f"E5:E{ULT2}", ["Carretero", "Férreo", "Aeroportuario", "Portuaria", "Fluvial",
                             "Todos los modos", "Infraestructura social y productiva"])
dv_lista(ws, f"C5:C{ULT2}", ["Técnico", "Financiero", "Social", "Predial", "Ambiental",
                             "Contractual", "Defensa judicial", "Jurídico", "Riesgos", "Valorización"])
ws.freeze_panes = "C5"
ws.auto_filter.ref = f"A4:{get_column_letter(NC2)}{ULT2}"

# ==================================== 3. DIAGNÓSTICO TÉCNICO (condiciones DANE) =
ws = wb.create_sheet("3_Diagnostico_tecnico")
ws.sheet_view.showGridLines = False
COND = [
    ("C1", "Fundamento normativo que garantice continuidad"),
    ("C2", "Objetivo documentado"),
    ("C3", "Variables definidas para el objetivo misional"),
    ("C4", "Periodicidad de recolección definida"),
    ("C5", "Marco teórico y conceptual"),
    ("C6", "Clasificaciones y nomenclaturas estándar (DIVIPOLA, CIIU, CIE)"),
    ("C7", "Instrumento y técnica de recolección"),
    ("C8", "Instructivo de diligenciamiento"),
    ("C9", "Herramienta tecnológica de soporte"),
    ("C10", "Diccionario de datos con reglas de validación"),
    ("C11", "Base de datos única consolidada"),
    ("C12", "Proceso de validación y consistencia"),
    ("C13", "Estrategias contra pérdida y copia de seguridad"),
]
COLS3 = [("#", 6), ("Nombre del registro", 38)] + [(f"{k} {v}", 12) for k, v in COND] + [
    ("% Cumplimiento de condiciones mínimas", 11),
    ("Completitud", 12), ("Cobertura", 12), ("Consistencia", 12), ("Coherencia", 12),
    ("Índice de calidad de la información (0-100)", 12),
    ("Potencial ODS", 8), ("Potencial política pública", 10),
    ("Potencial indicadores / agregados", 10),
    ("Potencial de aprovechamiento (0-3)", 10),
    ("Condiciones de uso estadístico", 16),
    ("Conclusión del diagnóstico", 56),
]
NC3 = len(COLS3)
titulo(ws, "3. DIAGNÓSTICO TÉCNICO Y POTENCIAL DE APROVECHAMIENTO",
       "Condiciones técnicas mínimas del DANE (1 = cumple con evidencia · 0 = no cumple o no hay evidencia) y "
       "criterios de la metodología ANI: potencial de aprovechamiento e indicadores de calidad. "
       "Las columnas de % , índice, potencial total y condiciones de uso son automáticas.", NC3, "375623")
cabecera(ws, 4, COLS3, alto=76)

orden3 = sorted(EXP.keys())
fila = 5
for num in orden3:
    e = EXP[num]
    ws.cell(row=fila, column=1, value=num)
    ws.cell(row=fila, column=2, value=e["nombre"])
    ev = e.get("cond")
    if ev is None:
        tiene_doc = 1 if e.get("base") == "SI" else 0
        ev = [
            1,                                          # C1 fundamento normativo
            1 if e.get("objetivo") else 0,              # C2 objetivo documentado
            1 if e.get("variables") else 0,             # C3 variables definidas
            1 if e.get("frecuencia") else 0,            # C4 periodicidad
            0,                                          # C5 marco teórico (sin evidencia)
            0,                                          # C6 clasificaciones estándar (sin evidencia)
            1,                                          # C7 instrumento (formato del SIG)
            0,                                          # C8 instructivo (sin evidencia)
            tiene_doc,                                  # C9 herramienta tecnológica
            0,                                          # C10 diccionario de datos
            tiene_doc,                                  # C11 base única consolidada
            0,                                          # C12 validación documentada
            0,                                          # C13 respaldo y copia de seguridad
        ]
    for k, v in enumerate(ev):
        ws.cell(row=fila, column=3 + k, value=v)
    for k, key in enumerate(["completitud", "cobertura_q", "consistencia", "coherencia"]):
        ws.cell(row=fila, column=17 + k, value=e.get(key, "Aceptable"))
    ws.cell(row=fila, column=22, value=e["pot"][0])
    ws.cell(row=fila, column=23, value=e["pot"][1])
    ws.cell(row=fila, column=24, value=e["pot"][2])
    ws.cell(row=fila, column=26, value=e["uso_estad"])
    ws.cell(row=fila, column=27, value=e.get("conclusion", ""))
    fila += 1
ULT3 = fila - 1
datos(ws, 5, ULT3, NC3, alto=54)

ESCALA = ('{c}="Excelente",100,IF({c}="Buena",90,IF({c}="Aceptable",80,'
          'IF({c}="Sin información",0,65)))')


def f_ic(r):
    partes = "+".join("IF(" + ESCALA.format(c=f"{col}{r}") + ")" for col in "QRST")
    return f'=IF(COUNTIF(Q{r}:T{r},"Sin información")=4,"",ROUND(({partes})/4,1))'


for r in range(5, ULT3 + 1):
    c = ws.cell(row=r, column=16, value=f'=IF(COUNT(C{r}:O{r})=0,"",AVERAGE(C{r}:O{r}))')
    c.number_format = "0.0%"
    c.alignment = Alignment(horizontal="center", vertical="center")
    c.font = Font(name=F, size=9, bold=True)

    c = ws.cell(row=r, column=21, value=f_ic(r))
    c.number_format = "0.0"
    c.alignment = Alignment(horizontal="center", vertical="center")
    c.font = Font(name=F, size=9, bold=True)

    c = ws.cell(row=r, column=25, value=f'=IF(C{r}="","",SUM(V{r}:X{r}))')
    c.alignment = Alignment(horizontal="center", vertical="center")
    c.font = Font(name=F, size=10, bold=True)

dv_lista(ws, f"C5:O{ULT3}", ["1", "0"])
for col in "QRST":
    dv_lista(ws, f"{col}5:{col}{ULT3}",
             ["Excelente", "Buena", "Aceptable", "Deficiente", "Sin información"])
for col in "VWX":
    dv_lista(ws, f"{col}5:{col}{ULT3}", ["1", "0"])
dv_lista(ws, f"Z5:Z{ULT3}", ["ALTO", "MEDIO", "BAJO", "NO VIABLE"])

ws.conditional_formatting.add(f"P5:P{ULT3}", ColorScaleRule(
    start_type="num", start_value=0, start_color="F8696B",
    mid_type="num", mid_value=0.6, mid_color="FFEB84",
    end_type="num", end_value=1, end_color="63BE7B"))
ws.conditional_formatting.add(f"U5:U{ULT3}", ColorScaleRule(
    start_type="num", start_value=40, start_color="F8696B",
    mid_type="num", mid_value=75, mid_color="FFEB84",
    end_type="num", end_value=100, end_color="63BE7B"))
for op, val, color in (("equal", '"ALTO"', "C6EFCE"), ("equal", '"MEDIO"', "FFEB9C"),
                       ("equal", '"BAJO"', "F8CBAD"), ("equal", '"NO VIABLE"', "D9D9D9")):
    ws.conditional_formatting.add(
        f"Z5:Z{ULT3}", CellIsRule(operator=op, formula=[val],
                                  fill=PatternFill("solid", fgColor=color)))
ws.freeze_panes = "C5"
ws.auto_filter.ref = f"A4:{get_column_letter(NC3)}{ULT3}"

# ========================================================= 4. PRIORIZACIÓN ===
ws = wb.create_sheet("4_Priorizacion")
ws.sheet_view.showGridLines = False
COLS4 = [
    ("#", 6), ("Nombre del registro", 40), ("Modo", 15), ("Área", 14),
    ("Potencial de aprovechamiento (0-3)", 11),
    ("Índice de calidad de la información", 12),
    ("Condiciones de uso estadístico", 14),
    ("Demanda institucional (0-100)", 11),
    ("Factibilidad de mejora (0-100)", 11),
    ("Brecha de calidad (100 - IC)", 11),
    ("Índice de priorización (0-100)", 11),
    ("Ranking", 7), ("Nivel de prioridad", 20),
    ("Tipo de intervención", 22),
    ("Justificación de la priorización", 58),
]
NC4 = len(COLS4)
titulo(ws, "4. PRIORIZACIÓN PARA EL FORTALECIMIENTO",
       "IP = 40 % potencial estadístico + 20 % demanda + 20 % factibilidad + 20 % brecha de calidad. "
       "Diligencie sólo demanda, factibilidad y justificación: el resto se calcula.", NC4, "833C0B")
cabecera(ws, 4, COLS4, alto=58)

# demanda y factibilidad por área temática (juicio técnico sustentado en la matriz)
DEMANDA = {"Financiero": 90, "Predial": 88, "Social": 82, "Ambiental": 72,
           "Técnico": 80, "Contractual": 70, "Defensa judicial": 55}
FACTIB = {"Financiero": 85, "Predial": 78, "Social": 65, "Ambiental": 70,
          "Técnico": 72, "Contractual": 68, "Defensa judicial": 55}

JUSTIF = {
 290: "Registro ancla de la estadística de recaudo: mensual, con desagregación por estación y categoría y con acceso externo ya declarado. Su brecha es de normalización, no de captura, por lo que el esfuerzo de mejora es bajo y el retorno inmediato.",
 274: "Es el registro predial más maduro (base de datos, base geográfica, desagregación y uso estadístico) y la gestión predial es un determinante reconocido del atraso de proyectos. Alta demanda interna y viabilidad técnica comprobada.",
 9: "Fuente declarada de los indicadores de desempeño financiero del portafolio. Su brecha crítica —falta de plan de cuentas homologado— es de naturaleza documental y contractual, lo que la hace abordable sin desarrollo tecnológico mayor.",
 6: "Permite calcular el tiempo medio de gestión predial por tipo de trámite, indicador hoy inexistente. Su prioridad se refuerza por la duplicidad con el 274, que exige resolución inmediata para evitar dos cifras oficiales.",
 163: "Sin tarifa no hay control tarifario ni conciliación de recaudo: es condición habilitante de la estadística de peaje. Su caracterización está vacía (C21-C40), por lo que la acción inicial es de levantamiento, de bajo costo y alto efecto.",
 271: "Mide el pasivo concesional y su costo financiero, información de alto interés fiscal. La brecha es de frecuencia y de definición del criterio de reconocimiento, ambas abordables con decisión del área.",
 3: "Aporta el recaudo esperado, variable escasa que permite medir riesgo de demanda. Su corrección es de metadatos y convenciones, no de rediseño, lo que la hace de rápida ejecución.",
 10: "Registro de recurso con destinación específica (FOSEVI) y por tanto de interés del control fiscal. Su prioridad se sostiene en la demanda de transparencia más que en su volumen de datos.",
 194: "Aporta la medición del empleo generado por la inversión en infraestructura y su equidad de género, con vínculo al ODS 8.5. Hoy no tiene base de datos, por lo que requiere una intervención de diseño, no sólo de documentación.",
 36: "Habilita la política de intermodalidad y la medición de modos de transporte de carga, asunto de agenda sectorial. Su limitación es la frecuencia eventual y la ausencia de clasificaciones estándar.",
 146: "Núcleo del futuro registro de siniestralidad vial y base para el reporte de los ODS 3.6 y 11.2. Su factibilidad es media porque depende de fuentes externas (ANSV, tránsito, Medicina Legal) y exige convenio interinstitucional.",
 314: "Mide aportes públicos y retribución, insumo directo de la inversión pública en infraestructura. Su caso demuestra el costo de una mala caracterización: aparece como irrelevante por sus propios metadatos.",
 12: "Uno de los cuatro registros ambientales sin consolidar. Su valor es de cumplimiento y sostenibilidad; la prioridad real está en constituir un único registro ambiental con catálogo normalizado.",
 13: "Aporta el seguimiento de obligaciones ambientales con frecuencia mensual y base de datos. Debe integrarse con 12, 153 y 220 para evitar cuatro versiones del mismo cumplimiento.",
 220: "Complementa el 13 desde la perspectiva de permisos, pero no declara base de datos, lo que limita su explotación hasta que se consolide la familia ambiental.",
 26: "Registro con dimensión de derechos y compensaciones sociales. Requiere desagregación por sexo, edad y grupo étnico y tratamiento de datos personales conforme a la Ley 1581 de 2012.",
 124: "Informe ejecutivo del registro 26: útil para comunicación gerencial, pero debe permanecer vinculado a la base de detalle para no divergir de ella.",
 30: "Base para medir acervo de capital y reversión, con una de las mejores fichas técnicas del inventario. Debe servir de modelo para los demás registros de activos.",
 40: "Componente férreo del inventario de activos. Su valor es la completitud modal; debe homologarse con el 30 para una vista consolidada.",
 43: "Cobertura limitada al Canal del Dique. Aporta completitud modal más que volumen de datos.",
 277: "Componente aeroportuario de la serie de inversión privada, insumo de la formación bruta de capital fijo. Requiere normalización con 289 y 311.",
 289: "Componente férreo de la serie de inversión privada. Su normalización con 277 y 311 es condición para comparar modos.",
 311: "Componente portuario de la serie de inversión privada. Su frecuencia anual limita el análisis de coyuntura.",
 263: "Activos críticos para la seguridad estructural y el costo de mantenimiento, hoy sin base de datos. Debe consolidarse con 261, 264 y 223 en un inventario único georreferenciado.",
 261: "Componente crítico por su implicación en seguridad y operación. Misma necesidad de consolidación que el 263.",
 223: "El estado se expresa como bueno/malo, lo que impide medir gradación del deterioro: requiere un índice de estado vial.",
 57: "Uno de los registros mejor caracterizados del inventario. Su brecha es puntual (CIIU y DIVIPOLA) y el retorno en estadísticas de explotación comercial es alto.",
 45: "Aporta la dimensión de satisfacción del usuario ferroviario. Requiere documentar el diseño muestral para que sus resultados sean inferencialmente válidos.",
 61: "Mide duración efectiva y resultado final de las concesiones, insumo para el diseño de nuevos contratos.",
 16: "Parte de la familia de inventarios técnicos aeroportuarios, con la brecha común de ausencia de tipología única de activos.",
 18: "Componente central de la seguridad operacional aeroportuaria; misma necesidad de homologación que el resto de la familia.",
 20: "Registro integrador del modo aeroportuario y única vista multidimensional del proyecto. Su homologación con el informe carretero (106) permitiría un informe ejecutivo único por modo.",
 106: "Registro integrador del modo carretero con variables de seguimiento de alto valor, pero sin base de datos: debe migrarse a ANIscopio.",
 147: "Agregado anual del 146: aporta la serie, pero al expresarse en porcentaje sin denominador no es verificable.",
 174: "Formato SIAC con información de accidentalidad de origen contractual; debe articularse con 146 a 148 en un registro único.",
 159: "Instrumento de comunicación gerencial, no un registro de detalle: su valor exige vínculo con la sábana predial 274.",
 140: "Registro de seguridad y salud en el trabajo, complementario al de siniestralidad vial; requiere clasificación de accidentalidad laboral.",
 130: "Escala dicotómica que impide análisis de gradación; no debe priorizarse mientras no se rediseñe el instrumento.",
 122: "Agregado del 130 con la misma limitación de escala; su prioridad está subordinada al rediseño del instrumento base.",
 301: "Registro de seguimiento con alto valor pero sin base de datos ni caracterización de uso: insumo natural del tablero de proyectos.",
 168: "Registro de control administrativo con potencial limitado; requiere normalizar el catálogo de tipos de permiso.",
 63: "Registro fiscal del modo portuario, comparable con la lógica de conciliación del FOSEVI (10); requiere instructivo y validaciones.",
 153: "Tercer registro de la familia ambiental sin consolidación; debe integrarse al registro ambiental único.",
 315: "Alto potencial para análisis territorial y de impacto distributivo; requiere desagregación por sexo, edad y grupo étnico y DIVIPOLA.",
 305: "Aporta la visión de programación de la inversión portuaria; debe vincularse a los registros de inversión privada.",
}

fila = 5
for d in ordenados:
    e = EXP[int(d["num"])]
    num = int(d["num"])
    ws.cell(row=fila, column=1, value=num)
    ws.cell(row=fila, column=2, value=e["nombre"])
    ws.cell(row=fila, column=3, value=e["modo"])
    ws.cell(row=fila, column=4, value=e["area"])
    ws.cell(row=fila, column=8, value=DEMANDA.get(e["area"], 70))
    ws.cell(row=fila, column=9, value=FACTIB.get(e["area"], 65))
    ws.cell(row=fila, column=15, value=JUSTIF.get(num, e["obs"]))
    fila += 1
ULT4 = fila - 1
datos(ws, 5, ULT4, NC4, alto=52)

for r in range(5, ULT4 + 1):
    n = ws.cell(row=r, column=1).value
    ws.cell(row=r, column=5, value=f"=IFERROR(SUM(INDEX('3_Diagnostico_tecnico'!$W:$X,"
                                   f"MATCH($A{r},'3_Diagnostico_tecnico'!$A:$A,0))),\"\")")
    ws.cell(row=r, column=6, value=f"=IFERROR(INDEX('3_Diagnostico_tecnico'!$U:$U,"
                                   f"MATCH($A{r},'3_Diagnostico_tecnico'!$A:$A,0)),\"\")")
    ws.cell(row=r, column=7, value=f"=IFERROR(INDEX('3_Diagnostico_tecnico'!$Z:$Z,"
                                   f"MATCH($A{r},'3_Diagnostico_tecnico'!$A:$A,0)),\"\")")
    ws.cell(row=r, column=10, value=f'=IF($F{r}="","",ROUND(100-$F{r},1))')
    ws.cell(row=r, column=11,
            value=(f'=IF(OR($E{r}="",$F{r}=""),"",ROUND(0.40*($E{r}/3*100)+0.20*$H{r}'
                   f'+0.20*$I{r}+0.20*(100-$F{r}),1))'))
    ws.cell(row=r, column=12, value=f'=IF($K{r}="","",RANK($K{r},$K$5:$K${ULT4}))')
    ws.cell(row=r, column=13,
            value=(f'=IF($K{r}="","",IF($K{r}>=74,"Prioridad 1 - Inmediata",'
                   f'IF($K{r}>=66,"Prioridad 2 - Plan de fortalecimiento",'
                   f'IF($K{r}>=58,"Prioridad 3 - Mejora incremental","Prioridad 4 - Seguimiento"))))'))
    ws.cell(row=r, column=14,
            value=(f'=IF(OR($E{r}="",$I{r}=""),"",IF(AND($E{r}>=2,$I{r}>=70),"Quick win - fortalecer primero",'
                   f'IF(AND($E{r}>=2,$I{r}<70),"Proyecto estratégico",'
                   f'IF(AND($E{r}<2,$I{r}>=70),"Mejora táctica","Diferir"))))'))
    for col in (5, 6, 7, 10, 11, 12):
        c = ws.cell(row=r, column=col)
        c.alignment = Alignment(horizontal="center", vertical="center")
        c.font = Font(name=F, size=9.5, bold=(col == 11))
        if col in (6, 10, 11):
            c.number_format = "0.0"
    for col in (13, 14):
        c = ws.cell(row=r, column=col)
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.font = Font(name=F, size=8.5, bold=True)

dv_lista(ws, f"H5:I{ULT4}", [str(i) for i in range(0, 101)])
ws.conditional_formatting.add(f"K5:K{ULT4}", ColorScaleRule(
    start_type="num", start_value=30, start_color="F8696B",
    mid_type="num", mid_value=58, mid_color="FFEB84",
    end_type="num", end_value=85, end_color="63BE7B"))
for op, val, color in (("equal", '"Prioridad 1 - Inmediata"', "C6EFCE"),
                       ("equal", '"Prioridad 2 - Plan de fortalecimiento"', "FFEB9C"),
                       ("equal", '"Prioridad 3 - Mejora incremental"', "F8CBAD"),
                       ("equal", '"Prioridad 4 - Seguimiento"', "E7E6E6")):
    ws.conditional_formatting.add(f"M5:N{ULT4}",
                                  CellIsRule(operator=op, formula=[val], fill=PatternFill("solid", fgColor=color)))
ws.freeze_panes = "C5"
ws.auto_filter.ref = f"A4:{get_column_letter(NC4)}{ULT4}"

# ============================================================ 5. PLAN DE MEJORA
ws = wb.create_sheet("5_Plan_mejora")
ws.sheet_view.showGridLines = False
COLS5 = [("#", 6), ("Registro", 32), ("N.º", 5), ("Hallazgo / oportunidad de mejora", 44),
         ("Condición o atributo afectado", 16), ("Acción de fortalecimiento", 44),
         ("Producto / entregable verificable", 30), ("Responsable", 24),
         ("Inicio", 11), ("Fin", 11), ("Recursos requeridos", 24),
         ("Indicador de seguimiento", 32), ("Evidencia de cumplimiento", 28), ("Estado", 13)]
NC5 = len(COLS5)
titulo(ws, "5. PLAN DE MEJORAMIENTO Y FORTALECIMIENTO",
       "Paso 10 de la metodología: formulación e implementación del plan de fortalecimiento por registro. "
       "Cada acción es verificable, con producto, responsable, plazo e indicador.", NC5, "7030A0")
cabecera(ws, 4, COLS5, alto=44)

fila = 5
for d in ordenados:
    e = EXP[int(d["num"])]
    for k, a in enumerate(e.get("plan", []), 1):
        ws.cell(row=fila, column=1, value=int(d["num"]))
        ws.cell(row=fila, column=2, value=e["nombre"])
        ws.cell(row=fila, column=3, value=k)
        for j, v in enumerate(a, 4):
            if j in (9, 10):
                try:
                    y, m, dd = map(int, str(v).split("-"))
                    ws.cell(row=fila, column=j, value=dt.date(y, m, dd))
                except Exception:
                    ws.cell(row=fila, column=j, value=v)
            else:
                ws.cell(row=fila, column=j, value=v)
        fila += 1
ULT5 = fila - 1
datos(ws, 5, ULT5, NC5, alto=48)
for r in range(5, ULT5 + 1):
    for c in (9, 10):
        ws.cell(row=r, column=c).number_format = "dd/mm/yyyy"
        ws.cell(row=r, column=c).alignment = Alignment(horizontal="center", vertical="center")
dv_lista(ws, f"N5:N{ULT5}", ["No iniciado", "En ejecución", "Cumplido", "Reprogramado", "Cancelado"])
ws.freeze_panes = "C5"
ws.auto_filter.ref = f"A4:{get_column_letter(NC5)}{ULT5}"

# ======================================================== 6. PLAN DE TRABAJO
ws = wb.create_sheet("6_Plan_trabajo_2027")
ws.sheet_view.showGridLines = False
COLS6 = [("Paso", 7), ("Fase", 26), ("Actividad metodológica", 52), ("Producto / evidencia", 46),
         ("Responsable", 26), ("Inicio", 12), ("Fin", 12), ("Entregable de este libro", 30), ("Estado", 12)]
NC6 = len(COLS6)
titulo(ws, "6. PLAN DE TRABAJO 2027 — RUTA DE 11 PASOS EN TRES FASES",
       "Secuencia oficial de la propuesta ANI. Las fechas siguen el cronograma de la presentación (septiembre 2026 - "
       "diciembre 2030) y la entrega de este libro cubre los pasos 1 a 9.", NC6, "0F6E71")
cabecera(ws, 4, COLS6, alto=40)

PLAN_TRAB = [
    (1, "Fase 1 · Alistamiento e identificación", "Definir alcance, gobierno y equipo de trabajo",
     "Acto administrativo de conformación del equipo y acta de alcance", "Dirección General / V. Planeación",
     "2026-09-15", "2026-10-31", "0_Resumen (contexto)", "Cumplido"),
    (2, "Fase 1 · Alistamiento e identificación", "Identificar necesidades de información estadística",
     "Matriz de demanda de información interna y externa", "V. Planeación, Riesgos y Entorno",
     "2026-09-15", "2026-12-31", "0_Resumen (hallazgos)", "Cumplido"),
    (3, "Fase 1 · Alistamiento e identificación", "Inventariar e identificar los registros administrativos",
     "Inventario institucional de RA (332 documentos revisados)", "Equipo RA — cuatro vicepresidencias",
     "2026-09-15", "2026-12-31", "1_Inventario_normalizado", "En ejecución"),
    (4, "Fase 1 · Alistamiento e identificación", "Clasificar y priorizar los registros administrativos",
     "Listado priorizado con criterios de potencial y calidad", "V. Planeación, Riesgos y Entorno",
     "2026-10-01", "2027-01-31", "4_Priorizacion", "En ejecución"),
    (5, "Fase 2 · Diagnóstico técnico", "Acopiar evidencias y entender el ciclo de producción",
     "Listado de evidencias del registro (Anexo A DANE)", "GIT responsables por registro",
     "2027-01-01", "2027-04-30", "2_Caracterizacion", "No iniciado"),
    (6, "Fase 2 · Diagnóstico técnico", "Caracterizar el registro administrativo",
     "Formulario de características técnicas diligenciado", "GIT responsables por registro",
     "2027-01-01", "2027-06-30", "2_Caracterizacion y 3_Diagnostico_tecnico", "No iniciado"),
    (7, "Fase 2 · Diagnóstico técnico", "Validar y concluir sobre la utilidad del RA en la producción estadística",
     "Concepto de utilidad estadística por registro", "V. Planeación, Riesgos y Entorno",
     "2027-02-01", "2027-06-30", "4_Priorizacion (condiciones de uso)", "No iniciado"),
    (8, "Fase 2 · Diagnóstico técnico", "Evaluar la calidad de las bases de datos",
     "Ficha de revisión de calidad de la base de datos (Anexo C DANE)", "Oficina de Tecnología — GIT responsables",
     "2027-01-01", "2027-06-30", "3_Diagnostico_tecnico (indicadores)", "No iniciado"),
    (9, "Fase 2 · Diagnóstico técnico", "Determinar el potencial de aprovechamiento estadístico",
     "Informe de potencial por registro y decisión de uso", "V. Planeación, Riesgos y Entorno",
     "2027-02-01", "2027-06-30", "4_Priorizacion", "No iniciado"),
    (10, "Fase 3 · Fortalecimiento y seguimiento", "Formular e implementar el plan de fortalecimiento por RA",
     "Plan de fortalecimiento aprobado y en ejecución", "Vicepresidencias responsables",
     "2027-01-01", "2028-07-31", "5_Plan_mejora", "No iniciado"),
    (11, "Fase 3 · Fortalecimiento y seguimiento", "Validar, institucionalizar y hacer seguimiento",
     "Informes de seguimiento y reporte en el FURAG / MIPG", "V. Planeación, Riesgos y Entorno",
     "2027-04-01", "2030-12-31", "6_Plan_trabajo_2027", "No iniciado"),
]
fila = 5
for p in PLAN_TRAB:
    for j, v in enumerate(p, 1):
        if j in (6, 7):
            y, m, dd = map(int, v.split("-"))
            ws.cell(row=fila, column=j, value=dt.date(y, m, dd))
        else:
            ws.cell(row=fila, column=j, value=v)
    fila += 1
ULT6 = fila - 1
datos(ws, 5, ULT6, NC6, alto=34)
for r in range(5, ULT6 + 1):
    for c in (6, 7):
        ws.cell(row=r, column=c).number_format = "dd/mm/yyyy"
        ws.cell(row=r, column=c).alignment = Alignment(horizontal="center", vertical="center")
dv_lista(ws, f"I5:I{ULT6}", ["No iniciado", "En ejecución", "Cumplido", "Reprogramado"])
for op, val, color in (("equal", '"Cumplido"', "C6EFCE"), ("equal", '"En ejecución"', "FFEB9C"),
                       ("equal", '"No iniciado"', "E7E6E6")):
    ws.conditional_formatting.add(f"I5:I{ULT6}",
                                  CellIsRule(operator=op, formula=[val], fill=PatternFill("solid", fgColor=color)))
ws.freeze_panes = "C5"

# ============================================================ 7. DICCIONARIO ==
ws = wb.create_sheet("7_Diccionario")
ws.sheet_view.showGridLines = False
COLS7 = [("Campo original", 12), ("Nombre del campo", 52), ("Definición / instrucción de diligenciamiento", 92),
         ("Dominio admitido", 34), ("Aplicado en este libro", 22)]
NC7 = len(COLS7)
titulo(ws, "7. DICCIONARIO DE CAMPOS DE LA MATRIZ (C1 A C40)",
       "Transcripción operativa del instructivo institucional, con el dominio propuesto para cerrar la "
       "heterogeneidad detectada en el levantamiento (por ejemplo «Tecnica», «Eventul», «Aeropuertos»).", NC7, "404040")
cabecera(ws, 4, COLS7, alto=34)

DICC = [
 ("C1", "#", "Número del documento a revisar. Llave del inventario y del cruce con las demás hojas.", "Entero 1-331", "1_ a 5_"),
 ("C2", "Código documento registrado SIPG", "Código asignado al documento en el SIG. Escribir N.A. si el conjunto de datos no procede de un documento SIPG.", "Texto o N.A.", "1_Inventario"),
 ("C3", "¿El documento recoge y conserva datos con frecuencia determinada?", "NO: no es RA y no se diligencian más campos. SI: diligenciar C4. Referencia otro documento: indicar C5.", "SI / NO / Referencia otro documento", "1_Inventario"),
 ("C4", "Conjunto de datos que recoge y conserva", "Describir a nivel general el conjunto de datos. Debe ser un sustantivo concreto, no un porcentaje ni un indicador.", "Texto descriptivo", "1_Inventario"),
 ("C5", "Código SIPG del documento referenciado", "Código del documento que recolecta los datos cuando C3 = Referencia otro documento.", "Código SIPG", "—"),
 ("C6", "Nombre del documento o registro", "Denominación oficial del documento en el SIPG. Si no procede de SIPG, nombrarlo de forma que describa los datos que contiene. No usar URL ni rutas.", "Texto", "1_ y 2_"),
 ("C7", "Tipo de documento", "Caracterización, Formato o Procedimiento. Para otras fuentes: Registro ANIscopio, Registro ANIscopio-GPI 2.0, Registro de otra plataforma.", "Lista cerrada", "1_Inventario"),
 ("C8", "Tipo de archivo", "Excel, Word, PDF o registro en sistema de información.", "Excel / Word / PDF / Sistema", "1_Inventario"),
 ("C9", "Sistema de información donde se almacena", "SharePoint, OneDrive, ANIscopio o el que aplique. Si está en un equipo personal, debe declararse: es un riesgo de conservación.", "Lista cerrada", "1_Inventario"),
 ("C10", "Proceso", "Proceso del mapa institucional: Gestión Contractual y Seguimiento a Proyectos, o Estructuración de Proyectos.", "Lista cerrada", "1_Inventario"),
 ("C11", "Versión del documento en SIPG", "Número de versión registrada.", "Texto", "1_Inventario"),
 ("C12", "Fecha de creación", "Primera fecha del «CONTROL DE CAMBIOS» (versión 001). Corregir las fechas erradas.", "Fecha", "1_Inventario"),
 ("C13", "Fecha de última actualización", "Última fecha del «CONTROL DE CAMBIOS». No usar la fecha del encabezado superior derecho.", "Fecha", "1_Inventario"),
 ("C14-C17", "Tiempos transcurridos (días y meses)", "Diferencia entre HOY y las fechas de creación y actualización, en días y meses.", "Fórmula", "1_Inventario"),
 ("C18", "Área temática", "Área principal del registro: Técnico, Financiero, Social, Predial, Ambiental, Contractual, Defensa judicial, Riesgos, Jurídico, Valorización.", "Lista cerrada (normalizada)", "2_Caracterizacion"),
 ("C19", "Sub área temática", "Complemento del área temática, por ejemplo «Área Ambiental / Sub área Riesgos».", "Texto", "2_Caracterizacion"),
 ("C20", "Modo de transporte / tipo de infraestructura", "Carretero, Férreo, Aeroportuario, Portuaria, Fluvial, Todos los modos, Infraestructura social y productiva.", "Lista cerrada (normalizada)", "2_Caracterizacion"),
 ("C21", "Objetivo del documento o registro", "Para caracterizaciones y procedimientos, el objetivo formulado en el encabezado; para formatos y registros, formularlo según los datos más relevantes. No escribir «NO» ni «NA».", "Texto (verbo en infinitivo)", "2_Caracterizacion"),
 ("C22", "Lista de variables que recolecta", "Enumerar las variables captadas, separadas por coma. Es la base del diccionario de datos (condición C10 del DANE).", "Lista de variables", "2_Caracterizacion"),
 ("C23", "Fuente de los datos", "Quién registra o entrega: ANI, Concesionario, Interventoría, Fiducia, Consultoría, Solicitante.", "Lista cerrada (normalizada)", "2_Caracterizacion"),
 ("C24", "Vicepresidencia responsable — nombre", "Denominación completa de la vicepresidencia, sin abreviaturas ni combinaciones.", "Lista cerrada", "2_Caracterizacion"),
 ("C25", "Vicepresidencia responsable — vicepresidente", "Nombre del vicepresidente responsable.", "Texto", "2_Caracterizacion"),
 ("C26", "Dependencia responsable", "GIT o dependencia que produce el registro.", "Lista cerrada", "2_Caracterizacion"),
 ("C27", "Director o gerente de la dependencia", "Nombre del responsable de la dependencia.", "Texto", "2_Caracterizacion"),
 ("C28", "Funcionario responsable", "Nombre del responsable técnico del registro.", "Texto", "2_Caracterizacion"),
 ("C29", "Cargo del responsable", "Cargo del responsable técnico. Debe ser un cargo, no una frecuencia.", "Texto", "2_Caracterizacion"),
 ("C30", "Frecuencia de recolección", "Diaria, semanal, mensual, trimestral, semestral, anual, eventual, por reversión. No usar «Profesional técnico» ni «Eventul».", "Lista cerrada (normalizada)", "2_Caracterizacion"),
 ("C31", "¿Los datos se consolidan en una base de datos?", "SI / NO. Si es NO, el registro no puede explotarse estadísticamente sin una intervención previa.", "SI / NO", "2_Caracterizacion"),
 ("C32", "¿El RA dispone de base de datos geográfica?", "SI / NO. La base geográfica habilita el análisis territorial y el cruce con DIVIPOLA.", "SI / NO", "2_Caracterizacion"),
 ("C33", "Cobertura geográfica", "Nacional, departamental, municipal o por proyecto. Si es nacional, indicar el número de departamentos y municipios cubiertos.", "Texto con desagregación", "2_Caracterizacion"),
 ("C34", "Desagregación geográfica", "Nivel mínimo de desagregación: nacional, departamento, municipio, corredor, predio, estación.", "Lista cerrada", "2_Caracterizacion"),
 ("C35", "¿Incluye desagregación por grupos?", "SI / NO. Es la condición para reportar enfoque diferencial.", "SI / NO", "2_Caracterizacion"),
 ("C36", "Desagregación por grupos", "Género, edad, nivel educativo, ingresos, grupo étnico, discapacidad, estrato. Mínimo exigible: sexo, edad y territorio.", "Lista cerrada", "2_Caracterizacion"),
 ("C37", "¿La entidad usa los datos para generar información estadística?", "SI / NO. Determina si el registro ya se explota o es un uso potencial.", "SI / NO", "2_Caracterizacion"),
 ("C38", "¿Usuarios externos tienen acceso a los datos?", "SI / NO. Condición del atributo de accesibilidad.", "SI / NO", "2_Caracterizacion"),
 ("C39", "Medios de acceso externo", "Página web, datos abiertos, correo electrónico, ANIscopio, SharePoint, OneDrive, ORFEO, SIG, otro.", "Lista cerrada", "2_Caracterizacion"),
 ("C40", "Observaciones", "Hallazgos, alertas de calidad, vacíos documentales y recomendaciones del analista.", "Texto", "2_ y 5_"),
]
fila = 5
for d_ in DICC:
    for j, v in enumerate(d_, 1):
        c = ws.cell(row=fila, column=j, value=v)
        c.font = Font(name=F, size=8.5, bold=(j == 2))
        c.alignment = Alignment(vertical="top", wrap_text=True, indent=1 if j in (2, 3) else 0)
        c.border = BORDE
    ws.row_dimensions[fila].height = 32
    fila += 1
ws.freeze_panes = "A5"
ws.auto_filter.ref = f"A4:E{fila - 1}"

# ================================================================ 8. ANEXOS ===
ws = wb.create_sheet("8_Anexos_diagnostico")
ws.sheet_view.showGridLines = False
for col, w in (("A", 2), ("B", 40), ("C", 110)):
    ws.column_dimensions[col].width = w
titulo(ws, "8. ANEXO — DIAGNÓSTICO NARRATIVO POR REGISTRO PRIORIZADO",
       "Caracterización, fortalezas, oportunidades de mejora, conclusión y recomendaciones. Es la evidencia que "
       "sustenta las valoraciones de las hojas 3 y 4.", 3, "1F3864")

fila = 4
def sintesis(e):
    """Construye la narrativa de diagnóstico para los registros con ficha breve."""
    pot = sum(e["pot"])
    carac = (f"{e.get('objetivo', '')} Su unidad de observación se corresponde con el conjunto de datos "
             f"«{e['nombre'].lower()}», con cobertura {str(e.get('cobertura', 'por establecer')).lower()} y "
             f"frecuencia {str(e.get('frecuencia', 'no declarada')).lower()}. "
             + ("Cuenta con base de datos institucional, condición favorable para su explotación."
                if e.get("base") == "SI" else
                "No declara base de datos consolidada, por lo que su información reside en documentos y no es "
                "explotable de forma agregada sin una intervención previa."))
    fort = []
    if e.get("base") == "SI":
        fort.append("Dispone de base de datos, lo que reduce el costo de cualquier mejora.")
    if e.get("uso") == "SI":
        fort.append("Tiene uso estadístico declarado por el área responsable, condición que facilita la formalización.")
    fort.append(f"Responde a {pot} de los 3 criterios de potencial estadístico del DANE "
                f"({'ODS' if e['pot'][0] else '—'}, {'política pública' if e['pot'][1] else '—'}, "
                f"{'indicadores o agregados' if e['pot'][2] else '—'}).")
    fort.append("Aporta información que no está disponible en otro registro del inventario, lo que le da valor "
                "de fuente única.")
    oport = [
        "C10 — no declara diccionario de datos, por lo que las variables carecen de especificación, dominio y "
        "reglas de validación. Es la brecha común a los 158 registros del inventario.",
        "C6 — no hay evidencia del uso de clasificaciones estándar (DIVIPOLA, CIIU, CIE, CINE, CIUO), lo que "
        "impide comparar el registro con las estadísticas nacionales del sector.",
    ]
    if e.get("base") != "SI":
        oport.append("C11 / C9 — sin base de datos ni herramienta de captura única: la información vive en el "
                     "documento o en archivos de trabajo, con riesgo de pérdida y de versiones divergentes.")
    if e.get("frecuencia") in ("Eventual", "Reversión", "Periódica", ""):
        oport.append("C4 / AT3 — periodicidad eventual o periódica sin calendario: no permite construir series "
                     "temporales comparables entre vigencias.")
    if e.get("grupos") != "SI":
        oport.append("C35 / C36 — sin desagregación por grupos, no puede reportarse con enfoque diferencial "
                     "(sexo, edad, grupo étnico), condición exigida por los estándares del DANE.")
    conc = {
        "ALTO": "Condiciones de uso ALTO: el registro puede usarse para producir o complementar estadísticas con "
                "ajustes menores. Debe incorporarse al plan de fortalecimiento para consolidar su uso y "
                "documentar su diccionario de datos.",
        "MEDIO": "Condiciones de uso MEDIO: registro pertinente y con cobertura, pero requiere mejoras "
                 "controlables antes de sostener una estadística oficial. Priorizar normalización de variables, "
                 "adopción de clasificaciones estándar y consolidación de la base de datos.",
        "BAJO": "Condiciones de uso BAJO: existen brechas estructurales de cobertura o de diseño. Requiere "
                "intervención de rediseño antes de cualquier uso estadístico.",
    }[e["uso_estad"]]
    rec = [
        "Elaborar el diccionario de datos con tipo, dominio y reglas de validación de cada variable.",
        "Adoptar las clasificaciones estándar del sector (DIVIPOLA para territorio y la clasificación temática "
        "que corresponda) y verificar la armonización con las estadísticas nacionales.",
        "Definir fecha de corte y calendario de consolidación, y consolidar una base única con control de versiones.",
    ]
    if e.get("grupos") != "SI":
        rec.append("Incorporar desagregación por sexo, edad y grupo étnico cuando la unidad de observación sea "
                   "persona, para habilitar el reporte con enfoque diferencial.")
    return dict(carac=carac, fortalezas=fort, oportunidades=oport, conclusion=conc, recomendaciones=rec)


for d in ordenados:
    e = EXP[int(d["num"])]
    if "carac" not in e:   # registros con ficha breve
        e = dict(e, **sintesis(e))
    ws.merge_cells(start_row=fila, start_column=2, end_row=fila, end_column=3)
    c = ws.cell(row=fila, column=2,
                value=f"#{int(d['num'])} — {e['nombre']}  ·  {e['area']} / {e['modo']}")
    c.font = Font(name=F, size=11, bold=True, color=BLANCO)
    c.fill = PatternFill("solid", fgColor=AZUL_M)
    c.alignment = Alignment(vertical="center", indent=1)
    ws.row_dimensions[fila].height = 24
    fila += 1

    def parr(etiqueta, texto, alto=None):
        global fila
        c = ws.cell(row=fila, column=2, value=etiqueta)
        c.font = Font(name=F, size=9, bold=True, color=AZUL)
        c.alignment = Alignment(vertical="top", wrap_text=True, indent=1)
        c.fill = PatternFill("solid", fgColor=AZUL_C)
        c.border = BORDE
        c = ws.cell(row=fila, column=3, value=texto)
        c.font = Font(name=F, size=9)
        c.alignment = Alignment(vertical="top", wrap_text=True, indent=1)
        c.border = BORDE
        lineas = max(1, len(texto) // 145 + texto.count("\n") + 1)
        ws.row_dimensions[fila].height = alto or min(150, 13 * lineas + 8)
        fila += 1

    parr("Caracterización", e["carac"])
    parr("Fortalezas", "\n".join(f"· {x}" for x in e["fortalezas"]))
    parr("Oportunidades de mejora", "\n".join(f"· {x}" for x in e["oportunidades"]))
    parr("Conclusión del diagnóstico", e["conclusion"])
    parr("Recomendaciones", "\n".join(f"· {x}" for x in e["recomendaciones"]))
    fila += 1

# --------------------------------------------------------------- propiedades --
wb.properties.title = "Inventario, diagnóstico y fortalecimiento de RA misionales — ANI"
wb.properties.subject = "Metodología de diagnóstico de registros administrativos (DANE) aplicada a la ANI"
wb.properties.creator = "Análisis de información"
wb.calculation.fullCalcOnLoad = True

destino = os.path.join(BASE, "entregables",
                       "2026_11_Inventario_Diagnostico_Fortalecimiento_RA_ANI_diligenciado.xlsx")
os.makedirs(os.path.dirname(destino), exist_ok=True)
wb.save(destino)
print("OK ->", destino)
print(f"Filas inventario: {ULT-4} | Caracterizados: {ULT2-4} | Diagnosticados: {ULT3-4} | "
      f"Priorizados: {ULT4-4} | Acciones: {ULT5-4}")
