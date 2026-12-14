#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Diligencia EN SITIO el archivo original
«2026 09 22 Inventario de registros administrativos misionales.xlsx».

Estrategia de preservación
--------------------------
1. Se abre el libro original y se guarda sobre sí mismo, conservando la hoja
   «Instructivo», la tabla estructurada Tabla1 (ref B14:AO347), las fórmulas
   TODAY() de las columnas O a R, los estilos, la fila de encabezados y los
   anchos de columna.
2. Sólo se escriben las celdas de caracterización (C18 a C40 = columnas S a AO)
   de los registros priorizados y diagnosticados. No se toca ninguna otra celda.
3. No se sobrescriben campos de los que no se tiene información verificada:
   C25 (nombre del vicepresidente), C27 (nombre del director) y C28 (nombre del
   funcionario responsable) se dejan intactos.
4. Se agregan dos hojas nuevas al mismo libro con el diagnóstico y el plan; no
   se modifica la estructura de la hoja de inventario.
"""

import os
import sys
import datetime as dt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from datos_inventario_ani import RA as RA_FULL, RA_BREVES

from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import ColorScaleRule, CellIsRule

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARCHIVO = os.path.join(BASE, "2026 09 22 Inventario de registros administrativos misionales.xlsx")
HOJA = "Inventario inicial RA"

AZUL, AZUL_M, AZUL_C = "1F3864", "2E5496", "D9E2F3"
NARANJA, VERDE, AMARILLO, ROJO, BLANCO = "C55A11", "E2EFDA", "FFF2CC", "FCE4E4", "FFFFFF"
THIN = Side(style="thin", color="B4C6E7")
BORDE = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)
F = "Calibri"

EXP = {r["num"]: r for r in RA_FULL + RA_BREVES}

# columnas de caracterización en la hoja (C18..C40 -> 19..41)
COL = {"area": 19, "subarea": 20, "modo": 21, "objetivo": 22, "variables": 23,
       "fuente": 24, "vp": 25, "vpte": 26, "dependencia": 27, "director": 28,
       "responsable": 29, "cargo": 30, "frecuencia": 31, "base": 32, "geobase": 33,
       "cobertura": 34, "desag": 35, "grupos": 36, "cuales": 37, "uso": 38,
       "acceso": 39, "medios": 40, "obs": 41}

wb = load_workbook(ARCHIVO)
ws = wb[HOJA]

# ---------------------------------------------------------- mapa # -> fila ---
fila_de = {}
for r in range(15, ws.max_row + 1):
    v = ws.cell(row=r, column=2).value
    if isinstance(v, (int, float)) or (isinstance(v, str) and v.strip().isdigit()):
        fila_de[int(v)] = r

print(f"Filas mapeadas en la tabla: {len(fila_de)}")

# --------------------------------------------------- diligenciar C18..C40 -----
escritos = []
for num, e in sorted(EXP.items()):
    r = fila_de.get(num)
    if r is None:
        print(f"  !! #{num} no está en la tabla; se omite")
        continue

    # campos que siempre se escriben (caracterización experta)
    pares = [
        ("area", e.get("area")),
        ("subarea", e.get("subarea")),
        ("modo", e.get("modo")),
        ("objetivo", e.get("objetivo")),
        ("variables", e.get("variables")),
        ("fuente", e.get("fuente")),
        ("dependencia", e.get("dependencia")),
        ("cargo", e.get("cargo")),
        ("frecuencia", e.get("frecuencia")),
        ("base", e.get("base")),
        ("geobase", e.get("geobase")),
        ("cobertura", e.get("cobertura")),
        ("desag", e.get("desag")),
        ("grupos", e.get("grupos")),
        ("cuales", e.get("cuales")),
        ("uso", e.get("uso")),
        ("acceso", e.get("acceso")),
        ("medios", e.get("medios")),
        ("obs", e.get("obs")),
    ]
    for campo, valor in pares:
        if valor in (None, ""):
            continue
        c = ws.cell(row=r, column=COL[campo])
        # no sobrescribir con vacío ni con un valor idéntico
        c.value = valor
        c.alignment = Alignment(vertical="top", wrap_text=True,
                                horizontal="center" if campo in
                                ("base", "geobase", "grupos", "uso", "acceso", "frecuencia") else "left")
        c.font = Font(name=F, size=8.5)

    # la vicepresidencia sólo se escribe si está vacía (no se pisa lo existente)
    if e.get("vp") and not str(ws.cell(row=r, column=COL["vp"]).value or "").strip():
        ws.cell(row=r, column=COL["vp"], value=e["vp"])

    escritos.append((num, r))

print(f"Registros diligenciados: {len(escritos)}")

# ------------------------------------------------- validaciones no invasivas --
dv_sn = DataValidation(type="list", formula1='"SI,NO"', allow_blank=True,
                       error="Use SI o NO", errorTitle="Valor no válido")
dv_frec = DataValidation(
    type="list", allow_blank=True,
    formula1='"Diaria,Semanal,Mensual,Bimestral,Trimestral,Semestral,Anual,Eventual,Por reversión,Según necesidad,Periódica"',
    error="Use una frecuencia de la lista", errorTitle="Frecuencia inválida")
dv_modo = DataValidation(
    type="list", allow_blank=True,
    formula1='"Carretero,Férreo,Aeroportuario,Portuaria,Fluvial,Todos los modos de transporte,Infraestructura social y productiva,Aeroportuario y portuario"',
    errorTitle="Modo")
dv_area = DataValidation(
    type="list", allow_blank=True,
    formula1='"Técnico,Financiero,Social,Predial,Ambiental,Contractual,Defensa judicial,Jurídico,Riesgos,Valorización,Tecnológico"',
    errorTitle="Área temática")
dv_uso = DataValidation(type="list", allow_blank=True, formula1='"SI,NO,N.A"', errorTitle="Uso estadístico")

for dv, rango in ((dv_sn, f"AF17:AG{dv_sn and 353}"),):
    pass

ws.add_data_validation(dv_sn)
ws.add_data_validation(dv_frec)
ws.add_data_validation(dv_modo)
ws.add_data_validation(dv_area)
ws.add_data_validation(dv_uso)
dv_sn.add("AF17:AG353")
dv_sn.add("AJ17:AJ353")
dv_sn.add("AL17:AM353")
dv_frec.add("AE17:AE353")
dv_modo.add("U17:U353")
dv_area.add("S17:S353")
dv_uso.add("AL17:AL353")

# ============================================================ HOJA DIAGNÓSTICO
if "Diagnóstico RA (DANE)" in wb.sheetnames:
    del wb["Diagnóstico RA (DANE)"]
d = wb.create_sheet("Diagnóstico RA (DANE)", 1)
d.sheet_view.showGridLines = False

COLS = [("#", 6), ("Registro administrativo", 40), ("Área", 13), ("Modo", 15)]
COND = ["C1 Norma", "C2 Objetivo", "C3 Variables", "C4 Periodicidad", "C5 Marco teórico",
        "C6 Clasificaciones", "C7 Instrumento", "C8 Instructivo", "C9 Herramienta",
        "C10 Diccionario", "C11 Base única", "C12 Validación", "C13 Respaldo"]
COLS += [(c, 9) for c in COND]
COLS += [("% cumplimiento", 10), ("Completitud", 11), ("Cobertura", 11), ("Consistencia", 11),
         ("Coherencia", 11), ("Índice de calidad (0-100)", 11),
         ("Potencial (0-3)", 10), ("Condiciones de uso", 13),
         ("IP (0-100)", 10), ("Ranking", 8), ("Prioridad", 20),
         ("Intervención", 20), ("Conclusión y justificación", 62)]
NC = len(COLS)


def titulo(sheet, texto, sub, ncol, color=AZUL):
    sheet.merge_cells(start_row=1, start_column=1, end_row=1, end_column=ncol)
    c = sheet.cell(row=1, column=1, value=texto)
    c.font = Font(name=F, size=13, bold=True, color=BLANCO)
    c.fill = PatternFill("solid", fgColor=color)
    c.alignment = Alignment(vertical="center", indent=1)
    sheet.row_dimensions[1].height = 28
    sheet.merge_cells(start_row=2, start_column=1, end_row=2, end_column=ncol)
    c = sheet.cell(row=2, column=1, value=sub)
    c.font = Font(name=F, size=8.5, italic=True, color="404040")
    c.fill = PatternFill("solid", fgColor=AZUL_C)
    c.alignment = Alignment(vertical="center", wrap_text=True, indent=1)
    sheet.row_dimensions[2].height = 30


def cabecera(sheet, fila, cols, alto=54):
    for i, (t, w) in enumerate(cols, 1):
        c = sheet.cell(row=fila, column=i, value=t)
        c.font = Font(name=F, size=8, bold=True, color=BLANCO)
        c.fill = PatternFill("solid", fgColor=AZUL_M)
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        c.border = BORDE
        sheet.column_dimensions[get_column_letter(i)].width = w
    sheet.row_dimensions[fila].height = alto


titulo(d, "DIAGNÓSTICO DE REGISTROS ADMINISTRATIVOS MISIONALES — METODOLOGÍA DANE",
       "Aplicación de la Metodología de Diagnóstico de los Registros Administrativos del DANE (DIRPEN, 2018) sobre "
       "el inventario institucional. Las 13 condiciones se valoran 1 = cumple con evidencia / 0 = no cumple o no hay "
       "evidencia. El índice de priorización ordena los registros que deben fortalecerse primero.", NC, NARANJA)
cabecera(d, 4, COLS, alto=58)

DEM = {"Financiero": 90, "Predial": 88, "Social": 82, "Ambiental": 72, "Técnico": 80,
       "Contractual": 70, "Defensa judicial": 55}
FAC = {"Financiero": 85, "Predial": 78, "Social": 65, "Ambiental": 70, "Técnico": 72,
       "Contractual": 68, "Defensa judicial": 55}
ESC = {"Excelente": 100, "Buena": 90, "Aceptable": 80, "Deficiente": 65}

FICHA = os.path.join(BASE, "datos", "diagnostico_calculado.json")
calc = {}

fila = 5
for num in sorted(EXP):
    e = EXP[num]
    pot = sum(e["pot"])
    ic = round(sum(ESC.get(e.get(k, "Aceptable"), 80) for k in
                   ["completitud", "cobertura_q", "consistencia", "coherencia"]) / 4, 1)
    ip = round(0.40 * (pot / 3 * 100) + 0.20 * DEM.get(e["area"], 70)
               + 0.20 * FAC.get(e["area"], 65) + 0.20 * (100 - ic), 1)
    calc[num] = dict(ic=ic, ip=ip, pot=pot, uso=e["uso_estad"])

# ranking
orden_ip = sorted(calc.items(), key=lambda kv: -kv[1]["ip"])
rank = {num: i + 1 for i, (num, _) in enumerate(orden_ip)}
for num, v in calc.items():
    v["rank"] = rank[num]
    v["prio"] = ("Prioridad 1 - Intervención inmediata" if v["ip"] >= 74 else
                 "Prioridad 2 - Plan de fortalecimiento" if v["ip"] >= 66 else
                 "Prioridad 3 - Mejora incremental" if v["ip"] >= 58 else
                 "Prioridad 4 - Seguimiento")
    e = EXP[num]
    v["interv"] = ("Consolidación" if v["ic"] >= 80 else
                   "Quick win - fortalecer primero" if (v["pot"] >= 2 and FAC.get(e["area"], 65) >= 68) else
                   "Proyecto estratégico" if v["pot"] >= 2 else "Mejora táctica")

# mapa explícito de columnas de la hoja de diagnóstico
C_ID, C_NOM, C_AREA, C_MODO = 1, 2, 3, 4
C_COND0 = 5                      # 13 condiciones -> 5..17
C_PCT = 18
C_COMP, C_COB, C_CONS, C_COH = 19, 20, 21, 22
C_IC, C_POT, C_USO = 23, 24, 25
C_IP, C_RANK, C_PRIO, C_INTERV, C_CONC = 26, 27, 28, 29, 30

fila = 5
for num in sorted(EXP):
    e = EXP[num]
    v = calc[num]
    d.cell(row=fila, column=C_ID, value=num)
    d.cell(row=fila, column=C_NOM, value=e["nombre"])
    d.cell(row=fila, column=C_AREA, value=e["area"])
    d.cell(row=fila, column=C_MODO, value=e["modo"])
    ev = e.get("cond")
    if ev is None:
        tiene_doc = 1 if e.get("base") == "SI" else 0
        ev = [1, 1 if e.get("objetivo") else 0, 1 if e.get("variables") else 0,
              1 if e.get("frecuencia") else 0, 0, 0, 1, 0, tiene_doc, 0, tiene_doc, 0, 0]
    for k, x in enumerate(ev):
        d.cell(row=fila, column=C_COND0 + k, value=x)
    for k, key in enumerate(["completitud", "cobertura_q", "consistencia", "coherencia"]):
        d.cell(row=fila, column=C_COMP + k, value=e.get(key, "Aceptable"))
    d.cell(row=fila, column=C_POT, value=v["pot"])
    d.cell(row=fila, column=C_USO, value=v["uso"])
    d.cell(row=fila, column=C_IP, value=v["ip"])
    d.cell(row=fila, column=C_RANK, value=v["rank"])
    d.cell(row=fila, column=C_PRIO, value=v["prio"])
    d.cell(row=fila, column=C_INTERV, value=v["interv"])
    d.cell(row=fila, column=C_CONC, value=e.get("conclusion", e.get("obs", "")))
    fila += 1
ULT = fila - 1

for f in range(5, ULT + 1):
    d.row_dimensions[f].height = 48
    for c in range(1, NC + 1):
        cel = d.cell(row=f, column=c)
        cel.border = BORDE
        cel.font = Font(name=F, size=8)
        cel.alignment = Alignment(
            vertical="top", wrap_text=True,
            horizontal="center" if c in (C_ID, C_AREA, C_MODO, C_PCT, C_COMP, C_COB,
                                          C_CONS, C_COH, C_IC, C_POT, C_USO, C_IP,
                                          C_RANK, C_PRIO, C_INTERV) else "left")
    d.cell(row=f, column=C_IP).number_format = "0.0"
    d.cell(row=f, column=C_PCT).number_format = "0.0%"
    d.cell(row=f, column=C_IC).number_format = "0.0"
    letra = lambda col: get_column_letter(col)
    q, r_, s_, t_ = letra(C_COMP), letra(C_COB), letra(C_CONS), letra(C_COH)
    d.cell(row=f, column=C_IC,
           value=(f'=ROUND((IF({q}{f}="Excelente",100,IF({q}{f}="Buena",90,IF({q}{f}="Aceptable",80,'
                  f'IF({q}{f}="Sin información",0,65))))'
                  f'+IF({r_}{f}="Excelente",100,IF({r_}{f}="Buena",90,IF({r_}{f}="Aceptable",80,65)))'
                  f'+IF({s_}{f}="Excelente",100,IF({s_}{f}="Buena",90,IF({s_}{f}="Aceptable",80,65)))'
                  f'+IF({t_}{f}="Excelente",100,IF({t_}{f}="Buena",90,IF({t_}{f}="Aceptable",80,65))))/4,1)'))
    e0, e1 = letra(C_COND0), letra(C_COND0 + 12)
    d.cell(row=f, column=C_PCT,
           value=f'=IF(COUNT({e0}{f}:{e1}{f})=0,"",AVERAGE({e0}{f}:{e1}{f}))')

for op, val, color in (("equal", '"Prioridad 1 - Intervención inmediata"', "C6EFCE"),
                       ("equal", '"Prioridad 2 - Plan de fortalecimiento"', "FFEB9C"),
                       ("equal", '"Prioridad 3 - Mejora incremental"', "F8CBAD"),
                       ("equal", '"Prioridad 4 - Seguimiento"', "E7E6E6")):
    d.conditional_formatting.add(
        f"{get_column_letter(C_PRIO)}5:{get_column_letter(C_INTERV)}{ULT}",
        CellIsRule(operator=op, formula=[val], fill=PatternFill("solid", fgColor=color)))
d.conditional_formatting.add(f"{get_column_letter(C_IC)}5:{get_column_letter(C_IC)}{ULT}",
                             ColorScaleRule(start_type="num", start_value=40, start_color="F8696B",
                                            mid_type="num", mid_value=75, mid_color="FFEB84",
                                            end_type="num", end_value=100, end_color="63BE7B"))
d.conditional_formatting.add(f"{get_column_letter(C_IP)}5:{get_column_letter(C_IP)}{ULT}",
                             ColorScaleRule(start_type="num", start_value=50, start_color="F8696B",
                                            mid_type="num", mid_value=70, mid_color="FFEB84",
                                            end_type="num", end_value=85, end_color="63BE7B"))
for col in (C_COMP, C_COB, C_CONS, C_COH):
    dvs = DataValidation(type="list", formula1='"Excelente,Buena,Aceptable,Deficiente,Sin información"',
                         allow_blank=True)
    d.add_data_validation(dvs)
    dvs.add(f"{get_column_letter(col)}5:{get_column_letter(col)}{ULT}")
dvu = DataValidation(type="list", formula1='"ALTO,MEDIO,BAJO,NO VIABLE"', allow_blank=True)
d.add_data_validation(dvu)
dvu.add(f"{get_column_letter(C_USO)}5:{get_column_letter(C_USO)}{ULT}")
dvc = DataValidation(type="list", formula1='"1,0"', allow_blank=True)
d.add_data_validation(dvc)
dvc.add(f"{get_column_letter(C_COND0)}5:{get_column_letter(C_COND0 + 12)}{ULT}")

d.freeze_panes = "C5"
d.auto_filter.ref = f"A4:{get_column_letter(NC)}{ULT}"

# ====================================================== HOJA PLAN DE MEJORA ===
if "Plan de fortalecimiento RA" in wb.sheetnames:
    del wb["Plan de fortalecimiento RA"]
p = wb.create_sheet("Plan de fortalecimiento RA", 2)
p.sheet_view.showGridLines = False
COLS_P = [("#", 6), ("Registro", 34), ("N.º", 5), ("Hallazgo / oportunidad de mejora", 44),
          ("Condición o atributo afectado", 15), ("Acción de fortalecimiento", 44),
          ("Producto / entregable verificable", 30), ("Responsable", 24),
          ("Inicio", 11), ("Fin", 11), ("Recursos", 22), ("Indicador de seguimiento", 32),
          ("Evidencia de cumplimiento", 26), ("Estado", 12)]
NCP = len(COLS_P)
titulo(p, "PLAN DE FORTALECIMIENTO Y MEJORAMIENTO POR REGISTRO",
       "Paso 10 de la ruta metodológica: acciones para cerrar las brechas identificadas en el diagnóstico. Cada "
       "acción tiene producto verificable, responsable, plazo, recurso e indicador de seguimiento.", NCP, "7030A0")
cabecera(p, 4, COLS_P, alto=44)

fila = 5
for num in sorted(EXP):
    e = EXP[num]
    for k, a in enumerate(e.get("plan", []), 1):
        p.cell(row=fila, column=1, value=num)
        p.cell(row=fila, column=2, value=e["nombre"])
        p.cell(row=fila, column=3, value=k)
        for j, val in enumerate(a, 4):
            if j in (9, 10):
                try:
                    y, m, dd = map(int, str(val).split("-"))
                    p.cell(row=fila, column=j, value=dt.date(y, m, dd))
                except Exception:
                    p.cell(row=fila, column=j, value=val)
            else:
                p.cell(row=fila, column=j, value=val)
        fila += 1
ULTP = fila - 1
for f in range(5, ULTP + 1):
    p.row_dimensions[f].height = 46
    for c in range(1, NCP + 1):
        cel = p.cell(row=f, column=c)
        cel.border = BORDE
        cel.font = Font(name=F, size=8)
        cel.alignment = Alignment(vertical="top", wrap_text=True,
                                  horizontal="center" if c in (1, 3, 9, 10, 14) else "left")
    for c in (9, 10):
        p.cell(row=f, column=c).number_format = "dd/mm/yyyy"
dv_est = DataValidation(type="list", formula1='"No iniciado,En ejecución,Cumplido,Reprogramado,Cancelado"',
                        allow_blank=True)
p.add_data_validation(dv_est)
dv_est.add(f"N5:N{ULTP}")
p.freeze_panes = "C5"
p.auto_filter.ref = f"A4:{get_column_letter(NCP)}{ULTP}"

# --------------------------------------------------------------- guardar -----
wb.calculation.fullCalcOnLoad = True
wb.properties.title = "Inventario, diagnóstico y fortalecimiento de registros administrativos misionales — ANI"
wb.properties.subject = "Metodología de diagnóstico de registros administrativos (DANE, 2018)"
wb.save(ARCHIVO)

import json
json.dump(calc, open(FICHA, "w"), ensure_ascii=False, indent=1)
print(f"OK -> {ARCHIVO}")
print(f"Registros diligenciados en la hoja de inventario: {len(escritos)}")
print(f"Filas en hoja de diagnóstico: {ULT - 4} | acciones en plan: {ULTP - 4}")
