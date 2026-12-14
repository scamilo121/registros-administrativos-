# -*- coding: utf-8 -*-
"""
Diligenciamiento experto del inventario de registros administrativos misionales
de la ANI, sobre la matriz institucional «2026 09 22 Inventario de registros
administrativos misionales».

Metodología: propuesta de la ANI «Inventario, diagnóstico y fortalecimiento de
los RA misionales» (noviembre 2026), construida sobre la Metodología de
Diagnóstico de los Registros Administrativos del DANE (DIRPEN, 2018).

Criterios de decisión de la presentación (lámina 6):
  · Potencial de aprovechamiento estadístico: (a) compromisos internacionales /
    ODS, (b) política pública intersectorial o territorial, (c) indicadores o
    agregados macroeconómicos.
  · Indicadores de calidad: completitud, cobertura, consistencia y coherencia,
    con escala Excelente ≥95 %, Buena 85-94 %, Aceptable 75-84 %, Deficiente <75 %.
  · Condiciones de uso estadístico: Alto / Medio / Bajo / No viable.

Cada registro se identifica con el «#» (columna C1) de la matriz original.
"""

# ---------------------------------------------------------------------------
# Campos de la matriz original que se diligencian: C18 a C40
# ---------------------------------------------------------------------------
# C18 área temática · C19 sub área · C20 modo · C21 objetivo · C22 variables
# C23 fuente · C24 vicepresidencia · C25 vicepresidente · C26 dependencia
# C27 director/gerente · C28 responsable · C29 cargo · C30 frecuencia
# C31 base de datos · C32 base geográfica · C33 cobertura · C34 desagregación
# C35 grupos · C36 cuáles grupos · C37 uso estadístico · C38 acceso externo
# C39 medios · C40 observaciones

RA = [
 # =========================================================== RECAUDO / PEAJES
 dict(num=290, nombre="Informe mensual recaudo de peajes",
  area="Financiero", subarea="Recaudo de peaje",
  modo="Carretero",
  objetivo=("Registrar y consolidar el valor mensual y acumulado del recaudo de peaje por proyecto "
            "concesionado, como insumo para la conciliación financiera del contrato y el seguimiento "
            "del ingreso real de la concesión."),
  variables=("Proyecto, concesión, estación de peaje, mes de reporte, categoría vehicular, valor recaudado "
             "mensual, valor acumulado del año, valor recaudado por concepto (peaje, contribución FOSEVI, "
             "otras sobretasas), porcentaje de participación"),
  fuente="Concesionario (operador de peaje), verificado por Interventoría",
  vp="V. Ejecutiva", dependencia="GIT Financiero", cargo="Profesional financiero",
  frecuencia="Mensual", base="SI", geobase="SI",
  cobertura="Nacional — 39 concesiones carreteras y sus estaciones de peaje",
  desag="Proyecto, estación de peaje, categoría vehicular, mes",
  grupos="NO", cuales="N.A",
  uso="SI", acceso="SI", medios="ANIscopio; Página Web; Datos Abiertos",
  obs=("Registro con el mayor potencial estadístico inmediato del inventario: el dato ya se produce de forma "
       "mensual y continua, tiene desagregación por estación y categoría vehicular, y existe base de datos "
       "geográfica. Su debilidad es de normalización: no está articulado con el formato SIAC 7 ni con la "
       "Operación Estadística de Tráfico y Recaudo, y no declara diccionario de datos ni reglas de validación. "
       "Es el candidato natural para convertirse en la fuente de la estadística oficial de recaudo de peaje."),
  pot=[1, 1, 1],
  completitud="Deficiente", cobertura_q="Aceptable", consistencia="Deficiente", coherencia="Deficiente",
  uso_estad="ALTO",
  carac=("Registro financiero de periodicidad mensual que consolida el recaudo de peaje por proyecto y estación. "
         "Su unidad de observación es el recaudo mensual por estación y categoría vehicular, con cobertura "
         "nacional sobre las 39 concesiones carreteras. Se alimenta del reporte del concesionario y de la "
         "verificación de la interventoría, y hoy se almacena en OneDrive y en fuentes financieras, sin una base "
         "única consolidada ni diccionario de datos."),
  fortalezas=[
    "Producción mensual continua y obligatoria por contrato: el dato existe y se actualiza sin dependencia de un proyecto nuevo.",
    "Desagregación ya disponible por proyecto, estación de peaje y categoría vehicular, que es exactamente la necesaria para análisis de tráfico y de ingreso.",
    "Dispone de base de datos geográfica y declaración de acceso externo, lo que indica una vocería institucional favorable a la apertura.",
    "Tiene uso estadístico declarado, condición que reduce la resistencia al cambio y facilita la formalización.",
  ],
  oportunidades=[
    "C10 / C22 — no existe diccionario de datos: la lista de variables es un enunciado y no una especificación con "
    "tipo, dominio y regla de validación. Causa: el registro se diseñó para reporte, no para explotación. Efecto: "
    "dos analistas obtienen agregados distintos del mismo mes.",
    "C6 / AT5 — las categorías vehiculares no están homologadas con el SIAC 7 (registro 163) ni con la Operación "
    "Estadística de Tráfico y Recaudo. Causa: cada instrumento define su canasta. Efecto: el recaudo no es "
    "conciliable con el tráfico, y se pierde la posibilidad de calcular tarifa efectiva por categoría.",
    "C11 / C12 — el registro vive en OneDrive y en fuentes financieras, sin base única ni proceso de validación "
    "documentado. Causa: convivencia de archivos de trabajo y sistemas. Efecto: riesgo de versiones divergentes y "
    "de pérdida de la serie cuando rota el funcionario responsable.",
    "C30 — la frecuencia se declara mensual pero no hay calendario de cierre ni fecha de corte publicada. Efecto: "
    "los acumulados anuales no son reproducibles.",
  ],
  conclusion=("Condiciones de uso MEDIO-BAJO en su estado actual, con potencial ALTO. Requiere mejoras "
              "acotadas —diccionario, homologación de categorías y base única— para pasar a uso ALTO. Es la "
              "intervención de mejor relación costo-beneficio del inventario por tratarse de un registro pequeño, "
              "mensual y con respaldo institucional ya declarado."),
  recomendaciones=[
    "Elaborar el diccionario de datos con tipo, longitud, dominio y reglas de validación de cada variable.",
    "Homologar las categorías vehiculares con el SIAC 7 y con la Operación Estadística de Tráfico y Recaudo.",
    "Consolidar una base única institucional con fecha de cierre mensual y control de versiones.",
    "Publicar la nota metodológica y el calendario de difusión en el portal de datos abiertos.",
  ],
  plan=[
    ("Sin diccionario de datos que especifique tipo, dominio y reglas de validación", "C22 / C10",
     "Elaborar el diccionario de datos del registro bajo el modelo DANE",
     "Diccionario de datos aprobado y anexo al procedimiento", "GIT Financiero", "2027-01-15", "2027-04-30",
     "Profesional financiero; apoyo metodológico", "100 % de variables especificadas con dominio y regla",
     "Diccionario aprobado por acto interno"),
    ("Categorías vehiculares no homologadas con SIAC 7 ni con la OETR", "C6 / AT5",
     "Construir y adoptar la tabla de homologación de categorías vehiculares",
     "Tabla de homologación aprobada", "GIT Financiero — GIT Planeación", "2027-02-01", "2027-06-30",
     "Mesa técnica entre áreas", "Recaudo conciliable con tráfico en el 100 % de estaciones",
     "Tabla adoptada y prueba de conciliación"),
    ("El registro reside en OneDrive y fuentes financieras sin base única ni validación", "C11 / C12",
     "Consolidar base única institucional con fecha de cierre y control de versiones",
     "Base única mensual con bitácora de cierre", "GIT Financiero — Oficina de Tecnología", "2027-03-01", "2027-09-30",
     "Analista de datos; almacenamiento institucional", "Cero versiones divergentes; cierre dentro de los 10 días del mes",
     "Base y acta de cierre mensual"),
  ]),

 dict(num=10, nombre="Conciliación FOSEVI",
  area="Financiero", subarea="Contribución FOSEVI",
  modo="Carretero",
  objetivo=("Consolidar y conciliar los recursos recaudados por contribución al Fondo de Seguridad Vial (FOSEVI) "
            "en las estaciones de peaje, verificando depósitos, período de recaudo y tráfico asociado."),
  variables=("Proyecto, concesionario, estación de peaje, fecha de conciliación, fecha de depósito, valor del "
             "depósito, período de recaudo, tráfico equivalente, número de casetas, diferencias identificadas"),
  fuente="Concesionario e Interventoría", vp="V. Ejecutiva", dependencia="GIT Financiero",
  cargo="Profesional financiero", frecuencia="Mensual", base="SI", geobase="NO",
  cobertura="Nacional — estaciones de peaje de proyectos carreteros concesionados",
  desag="Proyecto, estación de peaje, período de recaudo", grupos="NO", cuales="N.A",
  uso="SI", acceso="NO", medios="SharePoint (acceso interno)",
  obs=("Registro de alto valor fiscal: la contribución al FOSEVI es un recurso con destinación específica y su "
       "conciliación es materia de control fiscal. Su calidad es buena en el componente financiero, pero el "
       "registro no separa con claridad el recaudo propio de la concesión de la contribución, y no publica "
       "metadatos. Requiere instructivo de diligenciamiento y reglas de validación de la conciliación."),
  pot=[1, 1, 1], completitud="Aceptable", cobertura_q="Aceptable", consistencia="Buena", coherencia="Aceptable",
  uso_estad="MEDIO",
  carac=("Registro mensual de conciliación de la contribución al Fondo de Seguridad Vial, con unidad de "
         "observación en el depósito por estación de peaje y período de recaudo. Su cobertura es nacional sobre "
         "los proyectos carreteros con peaje activo. Se alimenta del reporte del concesionario y de la "
         "interventoría, y se almacena en SharePoint, con base de datos declarada pero sin componente geográfico."),
  fortalezas=[
    "Objeto acotado y verificable: cada depósito tiene soporte bancario y período de recaudo identificado, lo que permite auditoría.",
    "Frecuencia mensual alineada con el ciclo de recaudo de peaje, lo que facilita el cruce con el registro 290.",
    "Contiene el tráfico equivalente, variable que permite construir la tarifa efectiva de la contribución.",
    "Tiene uso estadístico declarado, lo que indica que ya se explota parcialmente.",
  ],
  oportunidades=[
    "C8 — no hay instructivo de diligenciamiento: el conciliador llena el formato según su criterio. Efecto: "
    "diferencias que se explican de forma distinta en cada proyecto.",
    "C6 / AT5 — la unidad de tráfico equivalente no está definida formalmente ni homologada con la categoría "
    "vehicular del recaudo. Causa: concepto tomado operativamente. Efecto: no es posible derivar tarifa efectiva "
    "ni contrastar con el registro 290.",
    "AT3 / C30 — no se declara fecha de corte ni plazo de conciliación. Efecto: el rezago varía entre proyectos y "
    "no es posible medir oportunidad.",
    "C39 / AT4 — acceso restringido y sin metadatos publicados, lo que impide el uso por parte de la Oficina de "
    "Control Interno y de terceros interesados en el Fondo.",
  ],
  conclusion=("Condiciones de uso MEDIO. Registro fiscalmente sensible, con calidad financiera aceptable y brecha "
              "de normalización conceptual. Su fortalecimiento debe priorizar la definición de tráfico equivalente y "
              "la separación de conceptos, porque de ello depende que el FOSEVI pueda reportarse como cifra oficial."),
  recomendaciones=[
    "Elaborar el instructivo de diligenciamiento y el diccionario de datos del formato.",
    "Definir formalmente la unidad de tráfico equivalente y homologarla con las categorías vehiculares del recaudo.",
    "Establecer fecha de corte y plazo máximo de conciliación, con indicador de rezago.",
    "Publicar el reporte agregado de la contribución por proyecto como ejercicio de transparencia fiscal.",
  ],
  plan=[
    ("Sin instructivo de diligenciamiento: cada conciliador aplica su criterio", "C8",
     "Elaborar el instructivo de diligenciamiento del formato de conciliación",
     "Instructivo aprobado y difundido", "GIT Financiero", "2027-02-01", "2027-05-31",
     "Profesional financiero", "100 % de conciliaciones con soporte conforme al instructivo",
     "Instructivo y muestra de conciliaciones"),
    ("La unidad de tráfico equivalente no está definida ni homologada", "C6 / AT5",
     "Definir formalmente el tráfico equivalente y homologarlo con la categoría vehicular",
     "Definición adoptada y tabla de equivalencia", "GIT Financiero — GIT Planeación", "2027-03-01", "2027-07-31",
     "Mesa técnica", "Tarifa efectiva calculable en el 100 % de estaciones",
     "Documento de definición y cálculo de prueba"),
  ]),

 dict(num=163, nombre="SIAC 12 Presentación de tarifas en la estación",
  area="Técnico", subarea="Tarifas de peaje",
  modo="Carretero",
  objetivo=("Registrar las tarifas contractuales y reales aplicadas en cada estación de peaje, el valor de la "
            "contribución FOSEVI y la participación de INVIAS, como soporte del control tarifario del contrato."),
  variables=("Proyecto, estación de peaje, categoría vehicular, tarifa contractual, tarifa real aplicada, "
             "valor FOSEVI, participación INVIAS, vigencia de la resolución de peaje, fecha de aplicación"),
  fuente="Concesionario e Interventoría", vp="V. Ejecutiva", dependencia="GIT Carretero",
  cargo="Profesional técnico", frecuencia="Mensual (por actualización tarifaria)", base="SI", geobase="NO",
  cobertura="Nacional — estaciones de peaje de la red concesionada",
  desag="Proyecto, estación de peaje, categoría vehicular", grupos="NO", cuales="N.A",
  uso="SI", acceso="NO", medios="ANIscopio (acceso interno)",
  obs=("Registro estratégico para la transparencia tarifaria y para la conciliación de recaudo: sin tarifa no se "
       "puede verificar que el cobro corresponda a la resolución vigente. Es uno de los formatos SIAC que no fue "
       "caracterizado en la matriz (C21 a C40 vacíos), lo que evidencia que la familia SIAC se levantó de forma "
       "incompleta. Requiere articulación explícita con el registro 290 y con la Operación Estadística de Tráfico "
       "y Recaudo."),
  pot=[1, 1, 1], completitud="Deficiente", cobertura_q="Aceptable", consistencia="Deficiente", coherencia="Deficiente",
  uso_estad="MEDIO",
  carac=("Formato SIAC 12 que documenta las tarifas aplicadas en cada estación de peaje por categoría vehicular, "
         "con la tarifa contractual, la tarifa efectivamente cobrada y la participación de la contribución y de "
         "INVIAS. Su unidad es la tarifa vigente por estación, categoría y período. No cuenta con caracterización "
         "en la matriz: los campos C21 a C40 están vacíos."),
  fortalezas=[
    "Es la fuente natural para verificar el cumplimiento de la resolución de peaje vigente, función de control indispensable.",
    "Permite calcular tarifa efectiva cuando se cruza con el recaudo por categoría del registro 290.",
    "Forma parte de la familia SIAC, ya incorporada al ecosistema ANIscopio, lo que reduce el costo de cualquier mejora.",
  ],
  oportunidades=[
    "C21 a C40 vacíos — el registro no fue caracterizado: no se declaran objetivo, variables, fuente, frecuencia, "
    "cobertura ni uso estadístico. Causa: el levantamiento priorizó procedimientos y formatos de mayor volumen. "
    "Efecto: el registro existe pero no es gestionable estadísticamente porque se desconoce su alcance.",
    "AT5 — no hay regla que garantice que la tarifa registrada corresponde a la resolución vigente en la fecha de "
    "aplicación. Causa: ausencia de validación contra el acto administrativo. Efecto: el control tarifario depende "
    "de revisión manual.",
    "AT4 — sin metadatos ni publicación, el ciudadano no puede verificar la tarifa que le cobran, lo que es "
    "especialmente sensible en un servicio público con tarifa regulada.",
  ],
  conclusion=("Condiciones de uso BAJO por falta de caracterización, con potencial ALTO. Es un caso puro de "
              "«registro invisible»: existe, se usa operativamente y no está documentado estadísticamente. "
              "Caracterizarlo es una tarea de bajo costo y alto retorno para el control tarifario y la transparencia."),
  recomendaciones=[
    "Completar la caracterización del registro en la matriz (campos C21 a C40).",
    "Incorporar validación automática de la tarifa contra la resolución de peaje vigente.",
    "Publicar la tarifa vigente por estación y categoría en el portal institucional y en datos abiertos.",
    "Articular formalmente el registro con el 290 y con la Operación Estadística de Tráfico y Recaudo.",
  ],
  plan=[
    ("El registro SIAC 12 no está caracterizado en la matriz institucional", "C21-C40",
     "Completar la caracterización del formato SIAC 12 en el inventario",
     "Fila del inventario diligenciada y validada con el área", "GIT Carretero", "2027-01-15", "2027-04-30",
     "Profesional técnico", "100 % de campos de caracterización diligenciados",
     "Fila del inventario aprobada"),
    ("No existe validación de la tarifa contra la resolución de peaje vigente", "AT5 / AT6",
     "Implementar validación automática de tarifa contra el acto administrativo vigente",
     "Regla de validación en ANIscopio y reporte de inconsistencias", "GIT Carretero — GIT TIC", "2027-05-01", "2027-11-30",
     "Desarrollo en ANIscopio", "Cero estaciones con tarifa distinta de la resolución vigente",
     "Reporte mensual de validación"),
  ]),

 dict(num=3, nombre="Cálculo del diferencial de recaudo de peaje",
  area="Financiero", subarea="Riesgos",
  modo="Carretero",
  objetivo=("Establecer el cálculo, validación y reconocimiento del diferencial de recaudo de peajes cuando "
            "aplica contractualmente, comparando el recaudo esperado con el real."),
  variables=("Proyecto, peaje, período, VPIP, recaudo esperado, recaudo real, diferencial, valor reconocido, "
             "estado del trámite"),
  fuente="ANI, Concesionario e Interventoría", vp="V. Ejecutiva", dependencia="Vicepresidencia Ejecutiva",
  cargo="Profesional financiero", frecuencia="Mensual", base="SI", geobase="NO",
  cobertura="Nacional — proyectos carreteros con obligación de garantía de recaudo",
  desag="Proyecto, peaje, período", grupos="NO", cuales="N.A",
  uso="SI", acceso="NO", medios="SharePoint (acceso interno)",
  obs=("Registro con alto potencial para estadísticas de recaudo, compensaciones y riesgo financiero de las "
       "concesiones. Su valor estadístico está en que contiene el recaudo esperado —una proyección contractual— "
       "frente al real, lo que permite medir desviaciones de demanda con una base metodológica. Debe corregirse el "
       "campo «nombre», que contiene la URL del documento y no el nombre del registro."),
  pot=[1, 1, 1], completitud="Aceptable", cobertura_q="Aceptable", consistencia="Aceptable", coherencia="Deficiente",
  uso_estad="MEDIO",
  carac=("Procedimiento financiero que calcula el diferencial entre el recaudo esperado —definido por la "
         "metodología contractual de VPIP— y el recaudo real de cada peaje. Su unidad de observación es el "
         "diferencial mensual por proyecto y peaje. Tiene caracterización aceptable, con variables pertinentes y "
         "fuente identificada, y su uso estadístico ya está declarado."),
  fortalezas=[
    "Contiene el recaudo esperado, variable poco frecuente en los inventarios y esencial para medir riesgo de demanda.",
    "Metodología contractual explícita (VPIP), lo que da trazabilidad conceptual al cálculo.",
    "Frecuencia mensual y fuente identificada, condición favorable para la construcción de series.",
    "Uso estadístico declarado y observación del analista que reconoce su potencial.",
  ],
  oportunidades=[
    "C6 — el campo «nombre del documento o registro» contiene la URL del PDF y no la denominación del registro. "
    "Efecto: el registro no es identificable en búsquedas ni en cruces entre hojas.",
    "AT5 — no se declara la versión de la metodología VPIP aplicada ni los supuestos de tráfico utilizados. Efecto: "
    "los diferenciales de distintos períodos no son comparables si cambió el supuesto.",
    "C10 — sin diccionario de datos, el signo del diferencial (a favor de la ANI o del concesionario) no está "
    "especificado, lo que genera ambigüedad en la interpretación.",
    "C39 — sin medio de acceso externo declarado, un registro con implicaciones fiscales relevantes queda fuera del "
    "escrutinio público.",
  ],
  conclusion=("Condiciones de uso MEDIO. Registro conceptualmente sólido y con variables valiosas, cuya brecha es de "
              "metadatos y de normalización del nombre y del signo del diferencial. Con correcciones menores puede "
              "sostener una estadística de riesgo de demanda de las concesiones."),
  recomendaciones=[
    "Corregir el nombre del registro en la matriz y en el repositorio documental.",
    "Documentar la versión de la metodología VPIP y los supuestos de tráfico utilizados en cada cálculo.",
    "Especificar en el diccionario la convención de signo del diferencial.",
    "Publicar la serie agregada de diferenciales como indicador de riesgo de demanda del portafolio concesionado.",
  ],
  plan=[
    ("El nombre del registro contiene la URL del documento en lugar de su denominación", "C6",
     "Corregir la denominación del registro en la matriz y en el repositorio",
     "Fila corregida y nombre normalizado", "Vicepresidencia Ejecutiva", "2027-01-15", "2027-02-28",
     "Sin costo adicional", "100 % de registros con denominación válida",
     "Inventario actualizado"),
    ("No se documentan la versión de la metodología VPIP ni los supuestos de tráfico", "AT5 / AT6",
     "Documentar la metodología y los supuestos aplicados en cada cálculo",
     "Nota metodológica por período", "Vicepresidencia Ejecutiva — GIT Financiero", "2027-03-01", "2027-08-31",
     "Profesional financiero", "100 % de cálculos con nota metodológica asociada",
     "Notas metodológicas archivadas"),
  ]),

 # =========================================================== PREDIAL
 dict(num=274, nombre="Seguimiento y control a la Gestión Predial del Concesionario (Sábana Predial)",
  area="Predial", subarea="Disponibilidad predial",
  modo="Carretero",
  objetivo=("Registrar y hacer seguimiento a la disponibilidad predial de cada proyecto concesionado, incluyendo "
            "áreas requeridas, disponibles y sobrantes, mejoras, costos jurídicos y valores de indemnización."),
  variables=("Proyecto, número de predios, longitud de vía, área de construcciones, valores de avalúo, valor de "
             "indemnización, valor de compensación social, áreas requeridas, disponibles y sobrantes, mejoras, "
             "cultivos y especies, costos jurídicos, factores sociales"),
  fuente="Concesionario e Interventoría", vp="V. Planeación, Riesgos y Entorno", dependencia="GIT Predial",
  cargo="Profesional predial", frecuencia="Mensual", base="SI", geobase="SI",
  cobertura="Nacional — proyectos carreteros concesionados en ejecución",
  desag="Proyecto, predio, municipio, departamento", grupos="NO", cuales="N.A",
  uso="SI", acceso="NO", medios="ANIscopio (acceso interno)",
  obs=("Es el registro predial mejor estructurado del inventario: tiene base de datos, base geográfica, "
       "desagregación y uso estadístico declarado. Su limitación es que mezcla información de seguimiento interno "
       "(valores) con información pública, y que la unidad de medida de varias variables está expresada como "
       "porcentaje sin denominador explícito. La gestión predial es uno de los determinantes más frecuentes del "
       "atraso de proyectos, por lo que su fortalecimiento tiene efecto directo sobre el seguimiento."),
  pot=[1, 1, 1], completitud="Buena", cobertura_q="Buena", consistencia="Aceptable", coherencia="Aceptable",
  uso_estad="ALTO",
  carac=("Sábana mensual de seguimiento predial por proyecto concesionado, con unidad de observación en el predio "
         "y agregación por proyecto. Contiene áreas requeridas, disponibles y sobrantes, valores de avalúo e "
         "indemnización, mejoras y factores sociales. Se alimenta del reporte del concesionario y de la "
         "interventoría, se almacena en ANIscopio con componente geográfico y ya tiene uso estadístico."),
  fortalezas=[
    "Es el registro predial más maduro: dispone de base de datos, base geográfica y desagregación territorial.",
    "Cubre el ciclo completo de la gestión predial (requerido, disponible, sobrante, mejoras, compensación).",
    "Tiene uso estadístico declarado y una observación del analista que distingue con precisión el alcance interno y externo de la información.",
    "Su unidad de análisis (predio) permite cruzar con información catastral, de ordenamiento territorial y de reasentamiento.",
  ],
  oportunidades=[
    "AT5 — varias variables están expresadas como porcentaje sin denominador explícito («% áreas disponibles», «% "
    "de mejoras», «% cultivos»). Causa: traslado del lenguaje del tablero a la matriz. Efecto: el indicador no es "
    "reproducible y dos áreas pueden calcularlo de forma distinta.",
    "C10 — no hay diccionario que defina estado predial (requerido, disponible, liberado) ni la relación entre "
    "ellos. Efecto: no es posible verificar la coherencia interna: la suma de disponibles y pendientes no "
    "necesariamente cuadra con el total requerido.",
    "AT6 — los valores de indemnización y de compensación se declaran sin regla de validación ni control de "
    "versiones del avalúo. Efecto: un cambio de avalúo no es trazable y el costo predial no es auditable en serie.",
    "AT4 / C39 — el registro tiene información pública relevante (predios, áreas) pero acceso restringido, lo que "
    "limita el control social sobre la gestión predial.",
  ],
  conclusion=("Condiciones de uso ALTO con reservas. Es el registro predial llamado a convertirse en el marco "
              "estadístico de la gestión predial de la ANI. Requiere cerrar la ambigüedad de los porcentajes, "
              "definir los estados prediales y asegurar trazabilidad de avalúos."),
  recomendaciones=[
    "Reemplazar las variables expresadas en porcentaje por numerador y denominador explícitos.",
    "Definir el catálogo de estados prediales y verificar la coherencia de la suma (requerido = disponible + pendiente).",
    "Incorporar control de versiones de avalúos con fecha, fuente y responsable.",
    "Publicar la información agregada por proyecto y municipio, preservando la reserva sobre valores en negociación.",
  ],
  plan=[
    ("Variables expresadas como porcentaje sin denominador explícito, lo que impide su reproducción", "AT5 / C22",
     "Reformular las variables en numerador y denominador explícitos",
     "Estructura de datos reformulada y diccionario actualizado", "GIT Predial", "2027-01-20", "2027-05-31",
     "Profesional predial; analista de datos", "100 % de indicadores reproducibles desde la base",
     "Diccionario y prueba de cálculo"),
    ("No existe catálogo de estados prediales ni verificación de coherencia de sumas", "C10 / AT5",
     "Definir el catálogo de estados y la regla de cuadre predial",
     "Catálogo adoptado y reporte de cuadre", "GIT Predial", "2027-02-01", "2027-06-30",
     "Equipo predial", "Coherencia del 100 % de proyectos (requerido = disponible + pendiente)",
     "Reporte mensual de cuadre"),
    ("Los avalúos e indemnizaciones no tienen control de versiones", "AT6",
     "Implementar bitácora de versiones de avalúo con fecha, fuente y responsable",
     "Bitácora operando", "GIT Predial", "2027-04-01", "2027-09-30",
     "Ajuste en ANIscopio", "100 % de cambios de avalúo trazados", "Bitácora y reporte de auditoría"),
  ]),

 dict(num=6, nombre="Seguimiento y Disponibilidad Predial",
  area="Predial", subarea="Disponibilidad predial",
  modo="Carretero",
  objetivo=("Registrar el seguimiento de la disponibilidad predial requerida para la ejecución de los proyectos, "
            "como condición habilitante del inicio y avance de obras."),
  variables=("Proyecto, unidad funcional, predio, estado de disponibilidad, área requerida, fecha de requerimiento, "
             "fecha de disponibilidad, tipo de trámite (negociación, expropiación, adjudicación)"),
  fuente="ANI e Interventoría", vp="V. Planeación, Riesgos y Entorno", dependencia="GIT Predial",
  cargo="Profesional predial", frecuencia="Mensual", base="SI", geobase="SI",
  cobertura="Nacional — proyectos en ejecución", desag="Proyecto, unidad funcional, predio",
  grupos="NO", cuales="N.A", uso="SI", acceso="NO", medios="SharePoint; ANIscopio",
  obs=("Registro complementario de la sábana predial (274), centrado en la disponibilidad como condición de obra. "
       "Su valor estadístico está en que permite calcular el tiempo medio de gestión predial por tipo de trámite, "
       "indicador hoy inexistente y de alta utilidad para la programación de proyectos. Debe consolidarse con el "
       "274 para evitar duplicidad."),
  pot=[1, 1, 1], completitud="Aceptable", cobertura_q="Buena", consistencia="Aceptable", coherencia="Deficiente",
  uso_estad="ALTO",
  carac=("Registro mensual de disponibilidad predial por proyecto y unidad funcional, con identificación del "
         "estado del trámite y de las fechas de requerimiento y disponibilidad. Su unidad es el predio y su "
         "agregación la unidad funcional, que es la unidad de programación de obra. Se almacena en ANIscopio y "
         "SharePoint, con componente geográfico."),
  fortalezas=[
    "Permite calcular el tiempo medio de gestión predial por tipo de trámite, indicador ausente en la entidad.",
    "Su unidad de agregación (unidad funcional) es la misma que se usa para programar obra, lo que facilita el análisis de criticidad.",
    "Dispone de base geográfica y de dos fuentes de almacenamiento institucional.",
  ],
  oportunidades=[
    "AT5 — se superpone con el registro 274 (sábana predial) sin regla de prevalencia. Causa: levantamientos "
    "sucesivos sin depuración. Efecto: dos cifras de disponibilidad predial para el mismo proyecto.",
    "C10 — no se define el catálogo de tipos de trámite predial (negociación, expropiación, adjudicación), lo que "
    "impide comparar tiempos entre proyectos.",
    "AT6 — las fechas no tienen regla de validación de secuencia (requerimiento anterior a disponibilidad). Efecto: "
    "tiempos negativos que distorsionan el indicador.",
  ],
  conclusion=("Condiciones de uso MEDIO-ALTO. Registro valioso por su unidad de análisis, cuya principal amenaza es "
              "la duplicidad con el 274. La acción más rentable es consolidar ambos en un único registro predial con "
              "una sola fuente de verdad."),
  recomendaciones=[
    "Consolidar los registros 274 y 6 en un único conjunto predial con regla de prevalencia explícita.",
    "Definir el catálogo de tipos de trámite predial y calcular tiempo medio por tipo.",
    "Implementar validación de secuencia de fechas y reporte de anomalías.",
  ],
  plan=[
    ("Duplicidad con el registro 274 sin regla de prevalencia entre ambos", "AT5 / C11",
     "Consolidar los registros 274 y 6 en un único conjunto predial",
     "Registro predial único con regla de prevalencia", "GIT Predial", "2027-02-01", "2027-07-31",
     "Analista de datos; ajuste en ANIscopio", "Una sola cifra oficial de disponibilidad predial",
     "Documento de consolidación y base única"),
    ("No existe catálogo de tipos de trámite predial", "C10",
     "Definir el catálogo de trámites y calcular tiempo medio por tipo",
     "Catálogo y tablero de tiempos", "GIT Predial", "2027-04-01", "2027-09-30",
     "Equipo predial", "Tiempo medio calculado para el 100 % de los tipos de trámite",
     "Tablero de tiempos de gestión"),
  ]),

 dict(num=127, nombre="Seguimiento a la Gestión Predial en proyectos concesionados",
  area="Predial", subarea="Gestión predial",
  modo="Carretero",
  objetivo=("Hacer seguimiento al número de predios requeridos, a favor de la ANI, pendientes y con restricciones "
            "en los proyectos concesionados, para controlar el avance de la gestión predial."),
  variables=("Número de predios requeridos, número de predios a favor de la ANI, valor de la gestión, estado del "
             "predio, tipo de adquisición"),
  fuente="ANI, Concesionario e Interventoría", vp="V. Planeación, Riesgos y Entorno", dependencia="GIT Predial",
  cargo="Profesional predial", frecuencia="Mensual", base="SI", geobase="NO",
  cobertura="Nacional — proyectos concesionados", desag="Proyecto", grupos="NO", cuales="N.A",
  uso="SI", acceso="NO", medios="SharePoint",
  obs=("Procedimiento de seguimiento que aporta la visión de proceso (no solo de dato) a la gestión predial. Su "
       "aporte estadístico es limitado por la ausencia de desagregación territorial y de base geográfica, pero es "
       "el registro que documenta el flujo metodológico, condición C8 del DANE."),
  pot=[1, 1, 0], completitud="Aceptable", cobertura_q="Aceptable", consistencia="Aceptable", coherencia="Aceptable",
  uso_estad="MEDIO",
  carac=("Procedimiento de seguimiento a la gestión predial que registra el número de predios requeridos, "
         "disponibles a favor de la ANI y pendientes, por proyecto concesionado. Su unidad es el predio agregado "
         "por proyecto, sin desagregación territorial. Documenta el flujo de gestión y complementa la sábana "
         "predial desde la perspectiva del proceso."),
  fortalezas=[
    "Documenta el procedimiento, condición C8 que ningún otro registro predial satisface plenamente.",
    "Identifica la fuente de los datos y el responsable, lo que asegura trazabilidad del flujo.",
    "Aporta la visión de proceso necesaria para interpretar los estados prediales.",
  ],
  oportunidades=[
    "C33 / C34 — sin desagregación territorial ni base geográfica, no permite análisis por departamento o municipio, "
    "que es el nivel natural de la gestión predial.",
    "AT5 — el concepto «predio a favor de la ANI» no está definido con precisión jurídica, lo que genera "
    "ambigüedad frente a predios en proceso de expropiación.",
    "C11 — sin base de datos consolidada, el procedimiento se ejecuta pero el dato no se conserva de forma explotable.",
  ],
  conclusion=("Condiciones de uso MEDIO. Su valor principal es documental: aporta el procedimiento que los demás "
              "registros prediales no tienen. Debe integrarse al registro predial único como capítulo metodológico."),
  recomendaciones=[
    "Definir jurídicamente el concepto «predio a favor de la ANI» e incorporarlo al diccionario.",
    "Añadir desagregación departamental y municipal al seguimiento.",
    "Integrar el procedimiento como documento metodológico del registro predial único.",
  ],
  plan=[
    ("El concepto «predio a favor de la ANI» no está definido con precisión jurídica", "AT5 / C10",
     "Definir jurídicamente el concepto e incorporarlo al diccionario del registro predial",
     "Definición adoptada y aplicada", "GIT Predial — Oficina Jurídica", "2027-02-15", "2027-06-30",
     "Revisión jurídica", "100 % de reportes con la definición adoptada", "Documento de definición"),
    ("Sin desagregación territorial ni base geográfica", "C33 / C34",
     "Incorporar departamento y municipio al seguimiento predial",
     "Estructura con DIVIPOLA", "GIT Predial", "2027-03-01", "2027-08-31",
     "Ajuste en el formato", "100 % de registros con departamento y municipio válidos", "Reporte con DIVIPOLA"),
  ]),

 dict(num=38, nombre="Reporte de áreas remanentes y predios sobrantes",
  area="Predial", subarea="Gestión de activos prediales",
  modo="Todos los modos de transporte",
  objetivo=("Registrar las áreas remanentes y los predios sobrantes resultantes de los procesos de adquisición "
            "predial, para su administración, disposición y control patrimonial."),
  variables=("Proyecto, predio, área remanente, área sobrante, avalúo, estado de disposición, destino previsto, "
             "fecha de identificación"),
  fuente="ANI e Interventoría", vp="V. Planeación, Riesgos y Entorno", dependencia="GIT Predial",
  cargo="Profesional predial", frecuencia="Trimestral", base="SI", geobase="NO",
  cobertura="Nacional — proyectos con procesos prediales concluidos",
  desag="Predio, municipio, departamento", grupos="NO", cuales="N.A", uso="SI", acceso="NO", medios="SharePoint",
  obs=("Registro con valor patrimonial y fiscal: los predios sobrantes son activos de la Nación que requieren "
       "disposición. Tiene la ventaja de una frecuencia trimestral declarada y de desagregación territorial, pero "
       "carece de base geográfica y de diccionario. Su principal riesgo es que la «sobrante» y la «remanente» se "
       "confunden conceptualmente."),
  pot=[1, 1, 1], completitud="Aceptable", cobertura_q="Aceptable", consistencia="Aceptable", coherencia="Aceptable",
  uso_estad="MEDIO",
  carac=("Reporte trimestral de áreas remanentes y predios sobrantes surgidos de los procesos de adquisición "
         "predial. Su unidad es el predio con área remanente o sobrante, con desagregación municipal y "
         "departamental. Permite dimensionar el patrimonio predial disponible para disposición y su valor "
         "potencial de realización."),
  fortalezas=[
    "Frecuencia trimestral declarada, condición de oportunidad que pocos registros del inventario cumplen.",
    "Desagregación departamental y municipal, que habilita análisis territorial del patrimonio predial.",
    "Valor fiscal directo: cuantifica activos de la Nación susceptibles de disposición.",
    "Tiene uso estadístico declarado.",
  ],
  oportunidades=[
    "AT5 — «área remanente» y «predio sobrante» no están definidos conceptualmente, lo que permite que un mismo "
    "predio se clasifique de las dos formas. Efecto: doble conteo del patrimonio disponible.",
    "C10 — sin diccionario de datos ni criterio de avalúo, el valor patrimonial no es comparable entre proyectos.",
    "AT4 — sin base geográfica ni publicación, el ciudadano no puede conocer el inventario de bienes disponibles.",
  ],
  conclusion=("Condiciones de uso MEDIO. Registro con valor patrimonial claro y oportunidad razonable, cuya brecha "
              "es conceptual y de normalización. Con definiciones precisas puede sostener una estadística de "
              "patrimonio predial disponible."),
  recomendaciones=[
    "Definir y diferenciar conceptualmente área remanente y predio sobrante.",
    "Incorporar georreferenciación y criterio único de avalúo.",
    "Publicar el inventario agregado de bienes disponibles para disposición.",
  ],
  plan=[
    ("Los conceptos «área remanente» y «predio sobrante» no están diferenciados", "AT5 / C10",
     "Elaborar la definición conceptual y la regla de clasificación",
     "Documento conceptual y regla aplicada", "GIT Predial", "2027-02-01", "2027-06-30",
     "Equipo predial y jurídico", "Cero doble conteo de predios en el reporte", "Documento y prueba de clasificación"),
    ("Sin georreferenciación ni criterio único de avalúo", "C32 / AT6",
     "Incorporar coordenadas y criterio de avalúo homologado",
     "Reporte georreferenciado", "GIT Predial", "2027-05-01", "2027-10-31",
     "Analista SIG", "100 % de predios con coordenada y avalúo según criterio único", "Reporte georreferenciado"),
  ]),

 # =========================================================== INVERSIÓN / FINANCIERO
 dict(num=9, nombre="Reporte de información financiera de recaudo, mantenimiento, rendimientos y explotación",
  area="Financiero", subarea="Desempeño financiero de proyectos",
  modo="Carretero",
  objetivo=("Establecer la metodología para recopilar, validar y consolidar la información financiera de los "
            "proyectos concesionados: ingresos, egresos, inversiones, ejecución, saldos y rendimientos."),
  variables=("Proyecto, vigencia, ingresos, egresos, inversiones, ejecución financiera, cuentas, saldos, "
             "rendimientos financieros, mantenimiento"),
  fuente="Concesionario, Fiducia e Interventoría", vp="V. Gestión Contractual", dependencia="GIT Financiero",
  cargo="Profesional financiero", frecuencia="Mensual", base="SI", geobase="NO",
  cobertura="Nacional — proyectos carreteros concesionados", desag="Proyecto, vigencia",
  grupos="NO", cuales="N.A", uso="SI", acceso="NO", medios="ANIscopio; fiducias",
  obs=("Es la fuente primaria declarada para indicadores de desempeño financiero de los proyectos. Su fortaleza es "
       "la amplitud de variables; su debilidad, la ausencia de un plan de cuentas homologado, que impide comparar "
       "proyectos entre sí. Requiere articulación con el registro contable (24) y con el de deudas (271) para evitar "
       "tres versiones del mismo hecho financiero."),
  pot=[1, 1, 1], completitud="Aceptable", cobertura_q="Buena", consistencia="Aceptable", coherencia="Deficiente",
  uso_estad="ALTO",
  carac=("Reporte mensual de información financiera de proyectos concesionados, con unidad de observación en el "
         "proyecto y la vigencia. Contiene ingresos, egresos, inversiones, ejecución, saldos y rendimientos. Se "
         "alimenta del concesionario, la fiducia y la interventoría, y se almacena en ANIscopio y en las fuentes "
         "fiduciarias. Es la base declarada de los indicadores de desempeño financiero."),
  fortalezas=[
    "Amplitud temática: cubre ingresos, egresos, inversión, ejecución, rendimientos y mantenimiento en un solo registro.",
    "Cobertura nacional sobre el portafolio carretero concesionado y frecuencia mensual.",
    "Fuente múltiple con verificación de interventoría, lo que aporta credibilidad.",
    "Uso estadístico declarado y reconocimiento explícito como fuente primaria de indicadores.",
  ],
  oportunidades=[
    "AT5 — no hay plan de cuentas homologado entre proyectos: cada concesión reporta con su propia estructura "
    "contable. Causa: origen fiduciario diverso. Efecto: imposibilidad de comparar proyectos y de agregar el "
    "portafolio, que es justamente el objetivo declarado del registro.",
    "C10 — sin diccionario de datos, las cuentas no tienen definición ni equivalencia. Efecto: dos proyectos pueden "
    "clasificar el mismo gasto en rublos distintos.",
    "AT6 — la validación se hace contra el reporte de la fiducia, sin reglas de cuadre automático (activo = pasivo + "
    "patrimonio, ingresos − egresos = resultado). Efecto: errores aritméticos no detectados.",
    "AT5 — convivencia con los registros 24 (contable) y 271 (deudas) sin regla de prevalencia. Efecto: tres "
    "versiones del mismo hecho financiero.",
  ],
  conclusion=("Condiciones de uso ALTO con reservas. Es el registro financiero de mayor cobertura y el llamado a "
              "sostener la estadística financiera del portafolio concesionado. Su brecha crítica es la falta de plan "
              "de cuentas homologado: sin él, la agregación que promete el registro no es posible."),
  recomendaciones=[
    "Adoptar un plan de cuentas homologado para todos los proyectos, con equivalencia a las cuentas fiduciarias.",
    "Elaborar el diccionario de datos con definición y dominio de cada cuenta.",
    "Implementar reglas de cuadre automático y reporte de diferencias.",
    "Definir la regla de prevalencia frente a los registros 24 y 271.",
  ],
  plan=[
    ("No existe plan de cuentas homologado entre proyectos, lo que impide agregar el portafolio", "AT5 / C22",
     "Adoptar un plan de cuentas homologado con equivalencia fiduciaria",
     "Plan de cuentas adoptado y tabla de equivalencias", "GIT Financiero", "2027-01-20", "2027-06-30",
     "Contador; mesa con fiducias", "100 % de proyectos reportando con el plan homologado",
     "Plan adoptado y prueba de agregación"),
    ("Sin reglas de cuadre automático que detecten errores aritméticos", "AT6 / C12",
     "Implementar validaciones de cuadre y reporte de diferencias",
     "Rutina de validación y reporte mensual", "GIT Financiero — Oficina de Tecnología", "2027-04-01", "2027-10-31",
     "Desarrollo en ANIscopio", "Cero diferencias de cuadre no explicadas",
     "Reporte mensual de validación"),
  ]),

 dict(num=24, nombre="Reporte de información para el registro contable",
  area="Financiero", subarea="Contabilidad",
  modo="Todos los modos de transporte",
  objetivo=("Registrar la información financiera y contable requerida para el registro de las operaciones de los "
            "proyectos de infraestructura en la contabilidad institucional."),
  variables=("Proyecto, período contable, cuenta, valor débito, valor crédito, concepto, documento soporte, "
             "centro de costo"),
  fuente="ANI, Fiducia e Interventoría", vp="V. Ejecutiva", dependencia="GIT Financiero",
  cargo="Profesional contable", frecuencia="Mensual", base="SI", geobase="NO",
  cobertura="Nacional — todos los proyectos", desag="Proyecto, período contable",
  grupos="NO", cuales="N.A", uso="SI", acceso="NO", medios="Sistemas financieros institucionales",
  obs=("Registro de soporte contable con alta confiabilidad por su naturaleza y por el control fiscal asociado. Su "
       "potencial estadístico depende de que se homologue el plan de cuentas con el registro 9: sin ello, la "
       "contabilidad y el reporte financiero de proyectos no son conciliables."),
  pot=[1, 1, 1], completitud="Aceptable", cobertura_q="Buena", consistencia="Buena", coherencia="Aceptable",
  uso_estad="MEDIO",
  carac=("Registro mensual de información contable de las operaciones de los proyectos, con unidad de observación "
         "en el asiento por proyecto y período. Se alimenta de la ANI, la fiducia y la interventoría, y reside en "
         "los sistemas financieros institucionales. Su confiabilidad es alta por el control fiscal que soporta, y "
         "su utilidad estadística depende de la homologación con el reporte financiero de proyectos."),
  fortalezas=[
    "Alta confiabilidad derivada del control contable y fiscal: la información está auditada por diseño.",
    "Cobertura de todos los proyectos y todos los modos de transporte.",
    "Trazabilidad documental completa mediante documento soporte y centro de costo.",
    "Frecuencia mensual consolidada con cierre contable.",
  ],
  oportunidades=[
    "AT5 — el plan de cuentas contable no está mapeado al reporte financiero de proyectos (registro 9), lo que "
    "impide conciliar ambas fuentes. Causa: dos propósitos distintos sin puente formal.",
    "C22 / C10 — la lista de variables es genérica (débito, crédito) y no permite explotación temática sin el "
    "plan de cuentas como variable de clasificación.",
    "AT3 — el cierre contable tiene plazos legales, pero el registro no declara su calendario de disponibilidad "
    "para uso estadístico.",
  ],
  conclusion=("Condiciones de uso MEDIO. Registro confiable y completo, cuya utilidad estadística está subordinada a "
              "la construcción del puente con el registro 9. No requiere rediseño, sino clasificación."),
  recomendaciones=[
    "Construir la tabla de equivalencia entre el plan de cuentas contable y las cuentas del reporte financiero (9).",
    "Incorporar el plan de cuentas como variable de clasificación en el diccionario.",
    "Declarar el calendario de disponibilidad del cierre contable para uso estadístico.",
  ],
  plan=[
    ("No existe equivalencia entre el plan de cuentas contable y el reporte financiero de proyectos", "AT5 / C6",
     "Construir la tabla de equivalencia de cuentas",
     "Tabla de equivalencia adoptada", "GIT Financiero", "2027-02-01", "2027-07-31",
     "Contador y analista financiero", "Conciliación contable-financiera en el 100 % de proyectos",
     "Tabla y prueba de conciliación"),
  ]),

 dict(num=271, nombre="Deudas reconocidas y probables a concesionarios",
  area="Financiero", subarea="Pasivo concesional",
  modo="Carretero",
  objetivo=("Registrar las deudas reconocidas a los concesionarios y las deudas probables o en revisión, para la "
            "gestión del pasivo concesional y la sostenibilidad fiscal."),
  variables=("Proyecto, concesionario, tipo de deuda (reconocida / probable / en revisión), valor capital, interés "
             "corriente, interés moratorio, fecha de reconocimiento, estado"),
  fuente="Concesionario e Interventoría", vp="V. Ejecutiva", dependencia="GIT Ejecutivo",
  cargo="Profesional financiero", frecuencia="Anual", base="SI", geobase="NO",
  cobertura="Nacional — proyectos carreteros", desag="Proyecto", grupos="NO", cuales="N.A",
  uso="SI", acceso="NO", medios="Sistemas financieros institucionales",
  obs=("Registro con alto interés fiscal: mide el pasivo contingente y real con los concesionarios. Su frecuencia "
       "anual es insuficiente para un pasivo que se mueve mensualmente, y la ausencia de diccionario impide "
       "distinguir con rigor entre deuda cierta, probable y contingente, distinción que es la base de cualquier "
       "análisis de riesgo fiscal."),
  pot=[1, 1, 1], completitud="Aceptable", cobertura_q="Aceptable", consistencia="Aceptable", coherencia="Deficiente",
  uso_estad="MEDIO",
  carac=("Registro anual del pasivo con el que la ANI reconoce obligaciones a los concesionarios, diferenciando "
         "deuda reconocida de deuda probable o en revisión. Su unidad es el proyecto y el tipo de deuda, con "
         "desagregación de capital e intereses. Permite dimensionar el pasivo concesional y su evolución."),
  fortalezas=[
    "Diferencia tres estados de la deuda (reconocida, probable, en revisión), lo que es la base de un análisis de riesgo fiscal.",
    "Desagrega capital, interés corriente e interés moratorio, permitiendo medir el costo financiero del pasivo.",
    "Cobertura del universo de proyectos carreteros y uso estadístico declarado.",
  ],
  oportunidades=[
    "C30 / AT3 — frecuencia anual para un pasivo que se modifica mensualmente por causación de intereses. Causa: "
    "origen en el cierre de vigencia. Efecto: la cifra publicada está desactualizada casi todo el año.",
    "C10 — no hay diccionario que defina «deuda probable» ni el criterio de reconocimiento. Efecto: la frontera "
    "entre pasivo cierto y contingente queda al criterio del área.",
    "C22 — no se registra la fecha de causación ni la tasa aplicada, variables indispensables para verificar el "
    "cálculo de intereses.",
  ],
  conclusion=("Condiciones de uso MEDIO. Registro fiscalmente relevante cuya limitación es de frecuencia y de "
              "definiciones. Pasar a frecuencia trimestral y precisar el criterio de reconocimiento aumentaría "
              "sustancialmente su valor para el análisis de sostenibilidad fiscal."),
  recomendaciones=[
    "Aumentar la frecuencia a trimestral y publicar la fecha de corte.",
    "Definir en el diccionario el criterio de reconocimiento de deuda probable y contingente.",
    "Incorporar fecha de causación y tasa aplicada para verificar el cálculo de intereses.",
  ],
  plan=[
    ("Frecuencia anual insuficiente para un pasivo de causación mensual", "C30 / AT3",
     "Elevar la frecuencia a trimestral con fecha de corte publicada",
     "Calendario trimestral y reporte", "GIT Ejecutivo — GIT Financiero", "2027-02-01", "2027-06-30",
     "Equipo financiero", "Cuatro cortes anuales publicados", "Reportes trimestrales"),
    ("Sin criterio definido de reconocimiento de deuda probable", "C10",
     "Documentar el criterio de reconocimiento y clasificación de la deuda",
     "Criterio adoptado en el diccionario", "GIT Financiero — Oficina Jurídica", "2027-03-01", "2027-08-31",
     "Revisión jurídica y contable", "100 % de deudas clasificadas con criterio único",
     "Documento de criterio y reporte"),
  ]),

 dict(num=314, nombre="Informe de Ejecución de Recursos Públicos",
  area="Financiero", subarea="Ejecución de aportes públicos",
  modo="Carretero",
  objetivo=("Registrar los aportes públicos de la Nación y de la ANI y la retribución asociada, para el "
            "seguimiento de la ejecución de los recursos públicos comprometidos en los proyectos."),
  variables=("Proyecto, vigencia, valores de aportes de la entidad, valor de retribución, porcentaje de ejecución, "
             "fuente de financiación"),
  fuente="Interventoría", vp="V. Ejecutiva", dependencia="V. Ejecutiva",
  cargo="Profesional financiero", frecuencia="Trimestral", base="SI", geobase="NO",
  cobertura="Nacional — proyectos con aportes públicos", desag="Proyecto", grupos="N.A", cuales="N.A",
  uso="N.A", acceso="N.A", medios="N.A",
  obs=("Registro con el mayor valor para la medición de inversión pública en infraestructura y, por tanto, para la "
       "formación bruta de capital fijo. Su caracterización es débil: la cobertura se reporta como «NO», la "
       "desagregación como «NA» y el uso estadístico como «NA», cuando el registro sí tiene contenido numérico "
       "explotable. Debe depurarse la caracterización y articularse con el registro 9 y con el seguimiento del PND."),
  pot=[1, 1, 1], completitud="Deficiente", cobertura_q="Deficiente", consistencia="Aceptable", coherencia="Deficiente",
  uso_estad="MEDIO",
  carac=("Informe trimestral de ejecución de los recursos públicos aportados a los proyectos y de la retribución "
         "asociada. Su unidad es el proyecto y la vigencia. Contiene valores de aporte y de retribución, que son "
         "la base para medir inversión pública ejecutada. La caracterización en la matriz es incompleta: varios "
         "campos declaran «NO» o «NA» de forma inconsistente con el contenido del registro."),
  fortalezas=[
    "Mide aportes públicos y retribución, variables directamente vinculadas a la inversión pública en infraestructura.",
    "Frecuencia trimestral, adecuada para el seguimiento de la ejecución presupuestal.",
    "Fuente identificada (interventoría), lo que permite verificación documental.",
  ],
  oportunidades=[
    "C33 / C34 / C37 — la caracterización declara cobertura «NO», desagregación «NA» y uso estadístico «NA», cuando "
    "el registro tiene contenido numérico por proyecto. Causa: diligenciamiento apresurado. Efecto: el registro "
    "queda excluido de cualquier priorización automática por uso estadístico.",
    "C22 — la lista de variables se reduce a «valores aportes entidad» y «valor retribución», sin identificar "
    "fuente de financiación (Nación, ANI, departamento) ni concepto presupuestal.",
    "AT5 — sin desagregación por fuente de financiación, no es conciliable con el presupuesto nacional ni con el "
    "seguimiento del PND.",
  ],
  conclusion=("Condiciones de uso BAJO por deficiencia de caracterización, con potencial ALTO. Es el caso emblemático "
              "de por qué el diligenciamiento cuidadoso importa: un registro valioso aparece como irrelevante por sus "
              "propios metadatos."),
  recomendaciones=[
    "Depurar la caracterización: corregir cobertura, desagregación y uso estadístico con base en el contenido real.",
    "Desagregar la fuente de financiación y el concepto presupuestal.",
    "Articular el registro con el seguimiento del PND y con el registro 9.",
  ],
  plan=[
    ("Caracterización inconsistente: declara cobertura «NO» y uso estadístico «NA» con contenido explotable", "C33 / C37",
     "Depurar y corregir la caracterización del registro en la matriz",
     "Fila del inventario corregida", "V. Ejecutiva", "2027-01-15", "2027-03-31",
     "Sin costo adicional", "100 % de campos de caracterización coherentes con el contenido",
     "Inventario actualizado"),
    ("No se desagrega la fuente de financiación ni el concepto presupuestal", "C22 / AT5",
     "Incorporar fuente de financiación y concepto presupuestal como variables",
     "Estructura ampliada y reporte conciliable con el presupuesto", "V. Ejecutiva — GIT Financiero", "2027-03-01", "2027-08-31",
     "Equipo financiero", "100 % de aportes trazables a la fuente de financiación",
     "Reporte con desagregación"),
  ]),
]

# registros restantes priorizados (caracterización breve, sin diagnóstico extenso)
RA_BREVES = [
 dict(num=4, nombre="Informe mensual de ingresos modo de transporte férreo", area="Financiero", subarea="Ingresos férreos",
  modo="Férreo", frecuencia="Mensual", base="SI", geobase="NO", cobertura="Nacional — corredores férreos concesionados",
  uso="SI", acceso="NO", pot=[1,1,1], uso_estad="MEDIO",
  objetivo="Registrar los ingresos operacionales, recaudos y cartera del modo férreo para el seguimiento financiero de la concesión.",
  variables="Corredor, concesión, período, ingresos operacionales, recaudo, cartera, toneladas transportadas",
  obs="Único registro de ingresos del modo férreo: su valor está en que permite construir indicadores de desempeño del modo con menor cobertura estadística del sector."),
 dict(num=36, nombre="Generadores de Carga con Potencialidad Intermodal", area="Técnico", subarea="Carga e intermodalidad",
  modo="Férreo", frecuencia="Eventual", base="SI", geobase="NO", cobertura="Nacional — áreas de influencia de corredores férreos",
  uso="NO", acceso="NO", pot=[1,1,1], uso_estad="ALTO",
  objetivo="Identificar las empresas generadoras de carga con potencial de uso del transporte férreo, para la promoción de la intermodalidad.",
  variables="Empresa, NIT, actividad económica, ubicación, volumen de carga, modo utilizado, potencial de uso férreo",
  obs="Registro de altísimo valor para la política de intermodalidad y para la medición de modos de transporte de carga. Requiere adoptar CIIU y DIVIPOLA y pasar de frecuencia eventual a periódica."),
 dict(num=13, nombre="Cumplimiento de obligaciones ambientales", area="Ambiental", subarea="Licenciamiento ambiental",
  modo="Todos los modos de transporte", frecuencia="Mensual", base="SI", geobase="NO",
  cobertura="Nacional — proyectos con licencia ambiental", uso="SI", acceso="NO", pot=[1,1,0], uso_estad="MEDIO",
  objetivo="Hacer seguimiento al cumplimiento de las obligaciones ambientales derivadas de licencias y permisos en los proyectos.",
  variables="Proyecto, instrumento ambiental, obligación, estado de cumplimiento, fecha de verificación, hallazgos",
  obs="Registro con valor para la sostenibilidad y el seguimiento de licencias. Su potencial estadístico depende de normalizar el catálogo de obligaciones ambientales."),
 dict(num=220, nombre="Estado de cumplimiento de autorizaciones y permisos ambientales", area="Ambiental", subarea="Permisos ambientales",
  modo="Carretero", frecuencia="Mensual", base="NO", geobase="NO", cobertura="Proyecto", uso="NO", acceso="NO",
  pot=[1,1,0], uso_estad="BAJO",
  objetivo="Registrar el estado de cumplimiento de autorizaciones y permisos ambientales para el uso y aprovechamiento de recursos.",
  variables="Proyecto, tipo de permiso, estado, porcentaje de avance, fecha de vencimiento",
  obs="Complementa el registro 13 desde la perspectiva de permisos. No declara base de datos, lo que limita su explotación."),
 dict(num=26, nombre="Inventario de compensaciones socioeconómicas", area="Social", subarea="Compensaciones",
  modo="Todos los modos de transporte", frecuencia="Mensual", base="SI", geobase="NO",
  cobertura="Nacional — proyectos con compensaciones", uso="SI", acceso="NO", pot=[1,1,1], uso_estad="MEDIO",
  objetivo="Registrar los beneficiarios y pagos de compensaciones socioeconómicas asociados a la adquisición predial y a impactos sociales.",
  variables="Proyecto, beneficiario, tipo de compensación, valor pagado, fecha, estado",
  obs="Registro con dimensión social y de derechos. Requiere desagregación por sexo, edad y grupo étnico para cumplir con los estándares del DANE, y protección de datos personales conforme a la Ley 1581 de 2012."),
 dict(num=194, nombre="Registro consolidado de mano de obra vinculada al proyecto PGGS", area="Social", subarea="Empleo local",
  modo="Carretero", frecuencia="Mensual", base="NO", geobase="NO", cobertura="Proyecto", uso="NO", acceso="NO",
  pot=[1,1,0], uso_estad="ALTO",
  objetivo="Registrar los trabajadores vinculados a cada proyecto por el Programa de Gestión Social, con desagregación por género y tipo de mano de obra.",
  variables="Proyecto, trabajador, género, tipo de mano de obra (calificada / no calificada), programa ACR, municipio de residencia",
  obs="Registro clave para medir empleo generado por la inversión en infraestructura y su equidad de género. Debe adoptar CIUO-08, CINE-2011 y las clasificaciones de sexo y edad del DANE, y verificarse contra el sistema de seguridad social."),
 dict(num=124, nombre="Matriz - Plan de compensaciones socioeconómicas - informe ejecutivo", area="Social", subarea="Compensaciones",
  modo="Carretero", frecuencia="Mensual", base="SI", geobase="NO", cobertura="Proyecto", uso="SI", acceso="NO",
  pot=[1,1,0], uso_estad="MEDIO",
  objetivo="Consolidar el estado de las compensaciones pagadas y en restablecimiento, para el seguimiento ejecutivo del plan social.",
  variables="Proyecto, total compensaciones pagadas, compensaciones en restablecimiento, beneficiarios, avance",
  obs="Informe ejecutivo del registro 26: aporta la visión agregada, pero debe mantenerse vinculado a la base de detalle para evitar divergencias."),
 dict(num=30, nombre="Propiedad, planta y equipo en los acuerdos de concesión del modo carretero", area="Técnico", subarea="Activos reversibles",
  modo="Carretero", frecuencia="Anual", base="SI", geobase="NO", cobertura="Nacional — proyectos carreteros concesionados",
  uso="NO", acceso="NO", pot=[1,1,1], uso_estad="ALTO",
  objetivo="Registrar y consolidar información física y financiera de los activos reversibles asociados a proyectos carreteros concesionados.",
  variables="Proyecto, activo, categoría, software, licencia, ubicación, valor histórico, valor actualizado, depreciación, fecha de incorporación, estado",
  obs="Base para medir el acervo de capital y la reversión. Su ficha técnica es una de las mejores del inventario y debe servir de modelo para los demás registros de activos."),
 dict(num=40, nombre="Bienes de uso público y propiedad, planta y equipo del modo férreo", area="Técnico", subarea="Activos reversibles",
  modo="Férreo", frecuencia="Anual", base="SI", geobase="NO", cobertura="Nacional — corredores férreos",
  uso="NO", acceso="NO", pot=[1,1,1], uso_estad="MEDIO",
  objetivo="Consolidar información física y financiera de los activos férreos bajo responsabilidad de la ANI.",
  variables="Corredor, activo, categoría, longitud, cantidad, valor, depreciación, ubicación",
  obs="Registro clave para la valoración patrimonial del modo férreo. Debe homologarse con el registro 30 para permitir una vista consolidada de activos por modo."),
 dict(num=43, nombre="Propiedades, planta y equipo del modo fluvial", area="Financiero", subarea="Activos reversibles",
  modo="Fluvial", frecuencia="Semestral", base="SI", geobase="NO", cobertura="Nacional — Canal del Dique",
  uso="NO", acceso="NO", pot=[1,0,1], uso_estad="BAJO",
  objetivo="Registrar los bienes reversibles y activos entregados o construidos por el concesionario del modo fluvial.",
  variables="Proyecto, activo, categoría, valor, fecha de entrega, estado",
  obs="Cobertura limitada al Canal del Dique. Su valor es la completitud modal del inventario de activos, más que su volumen."),
 dict(num=277, nombre="Informe semestral de inversión de capital privado - modo aeroportuario", area="Financiero", subarea="Inversión privada",
  modo="Aeropuertos", frecuencia="Semestral", base="SI", geobase="NO", cobertura="Nacional — concesiones aeroportuarias",
  uso="NO", acceso="NO", pot=[1,1,1], uso_estad="ALTO",
  objetivo="Registrar la inversión de capital privado ejecutada en los proyectos aeroportuarios concesionados.",
  variables="Proyecto, período, inversión comprometida, inversión ejecutada, porcentaje de avance, concepto",
  obs="Junto con los registros 289 y 311, permite construir la serie de inversión privada por modo, insumo directo para la formación bruta de capital fijo y para el análisis de APP."),
 dict(num=289, nombre="Informe de inversión de capital privado - Modo Férreo", area="Financiero", subarea="Inversión privada",
  modo="Férreo", frecuencia="Semestral", base="SI", geobase="NO", cobertura="Nacional — corredores férreos",
  uso="SI", acceso="NO", pot=[1,1,1], uso_estad="ALTO",
  objetivo="Registrar la inversión de capital privado ejecutada en los proyectos férreos concesionados.",
  variables="Proyecto, período, inversión comprometida, inversión ejecutada, porcentaje de avance",
  obs="Componente férreo de la serie de inversión privada. Debe normalizarse con los registros 277 y 311 para garantizar comparabilidad entre modos."),
 dict(num=311, nombre="Informe de inversión de capital privado en bienes de uso público - modo portuario", area="Financiero", subarea="Inversión privada",
  modo="Puertos", frecuencia="Anual", base="SI", geobase="NO", cobertura="Nacional — concesiones portuarias",
  uso="N.A", acceso="N.A", pot=[1,1,1], uso_estad="ALTO",
  objetivo="Registrar la inversión de capital privado en bienes de uso público del modo portuario y su variación entre reportes.",
  variables="Concesión, inversión del reporte anterior, inversión del período, variación, bien de uso público",
  obs="Componente portuario de la serie de inversión privada. Su frecuencia anual limita el análisis de coyuntura; debe evaluarse su paso a semestral."),
 dict(num=263, nombre="Inventario de puentes (Carretero)", area="Técnico", subarea="Inventario de activos viales",
  modo="Carretero", frecuencia="Reversión", base="NO", geobase="NO", cobertura="Nacional — red concesionada",
  uso="NO", acceso="NO", pot=[1,1,0], uso_estad="ALTO",
  objetivo="Registrar los puentes de la red vial concesionada con su ubicación, características técnicas y estado de conservación.",
  variables="Proyecto, corredor, kilómetro, nombre del puente, longitud, luz, número de luces, tipo estructural, estado, año de construcción",
  obs="Registro de altísimo valor para la gestión de activos y la seguridad estructural, hoy sin base de datos ni caracterización. Debe consolidarse con los inventarios de túneles (261), drenajes (264) y vías de acceso (223) en un único inventario de activos viales georreferenciado."),
 dict(num=261, nombre="Inventario de túneles", area="Técnico", subarea="Inventario de activos viales",
  modo="Carretero", frecuencia="Reversión", base="NO", geobase="NO", cobertura="Nacional — red concesionada",
  uso="NO", acceso="NO", pot=[1,1,0], uso_estad="ALTO",
  objetivo="Registrar los túneles de la red concesionada con su ubicación, características y sistemas de operación.",
  variables="Proyecto, corredor, kilómetro, nombre, longitud, sección, sistemas de ventilación e iluminación, estado",
  obs="Componente crítico del inventario de activos por su implicación en seguridad y costo de mantenimiento. Misma recomendación de consolidación que el registro 263."),
 dict(num=223, nombre="Inventario Vías de Acceso", area="Técnico", subarea="Inventario de activos viales",
  modo="Carretero", frecuencia="Reversión", base="NO", geobase="NO", cobertura="Nacional — red concesionada",
  uso="NO", acceso="NO", pot=[1,1,0], uso_estad="MEDIO",
  objetivo="Registrar las vías de acceso asociadas a los proyectos con su estado de conservación.",
  variables="Proyecto, vía, longitud, estado (bueno / malo), tipo de superficie",
  obs="La variable de estado está expresada de forma binaria (bueno/malo), lo que impide medir gradación del deterioro. Debe adoptarse un índice de estado vial."),
 dict(num=57, nombre="Inventario contratos comerciales", area="Técnico", subarea="Explotación comercial",
  modo="Aeroportuario", frecuencia="Mensual", base="SI", geobase="SI",
  cobertura="Nacional — aeropuertos concesionados", uso="SI", acceso="NO", pot=[1,1,1], uso_estad="ALTO",
  objetivo="Registrar los contratos comerciales asociados a la explotación económica de los activos concesionados.",
  variables="Contrato, tercero, NIT, área ocupada, actividad económica, canon mensual, valor del contrato, fecha de inicio y terminación, cartera, mora",
  obs="Uno de los registros mejor caracterizados del inventario: tiene base de datos, base geográfica, desagregación y uso estadístico declarado. Su brecha es la ausencia de CIIU para la actividad económica y de DIVIPOLA estandarizada."),
 dict(num=45, nombre="Consolidado evaluación de percepción uso del sistema férreo", area="Técnico", subarea="Satisfacción del usuario",
  modo="Férreo", frecuencia="Anual", base="SI", geobase="NO", cobertura="Nacional — corredores férreos",
  uso="NO", acceso="NO", pot=[1,1,0], uso_estad="MEDIO",
  objetivo="Medir la percepción y satisfacción de los usuarios respecto al servicio ferroviario en dimensiones de atención, estado de vía, tiempo, señalización, seguridad vial y costos.",
  variables="Usuario, fecha de encuesta, corredor, dimensión evaluada, calificación, observaciones",
  obs="Registro de percepción con valor para la política de servicio al usuario. Requiere documentar el diseño muestral y la ficha técnica de la encuesta para que sus resultados sean inferencialmente válidos."),

 dict(num=16, nombre="Inventario Sistema Eléctrico", area="Técnico", subarea="Inventario de activos aeroportuarios",
  modo="Aeroportuario", frecuencia="Periódica", base="SI", geobase="NO", cobertura="Nacional — aeropuertos concesionados",
  uso="SI", acceso="NO", pot=[1,1,0], uso_estad="MEDIO",
  objetivo="Registrar los componentes del sistema eléctrico aeroportuario con su estado y ubicación.",
  variables="Aeropuerto, componente, ubicación, estado, capacidad, fecha de inspección",
  obs="Hace parte de la familia de inventarios técnicos aeroportuarios (16 a 18, 51 a 55), que comparten la misma brecha: sin base consolidada ni tipología única de activos."),
 dict(num=18, nombre="Inventario Infraestructura Pista de Aterrizaje", area="Técnico", subarea="Inventario de activos aeroportuarios",
  modo="Aeroportuario", frecuencia="Periódica", base="SI", geobase="NO", cobertura="Nacional — aeropuertos concesionados",
  uso="SI", acceso="NO", pot=[1,1,0], uso_estad="MEDIO",
  objetivo="Registrar la infraestructura de pistas aeroportuarias concesionadas y su estado de conservación.",
  variables="Aeropuerto, pista, longitud, ancho, tipo de superficie, estado, fecha de inspección",
  obs="Componente central de la seguridad operacional aeroportuaria. Debe homologarse con los demás inventarios aeroportuarios para constituir un inventario único de activos."),
 dict(num=20, nombre="Informe del proyecto - modo aeroportuario", area="Técnico", subarea="Seguimiento de proyectos",
  modo="Aeropuertos", frecuencia="Mensual", base="SI", geobase="NO", cobertura="Nacional — concesiones aeroportuarias",
  uso="SI", acceso="NO", pot=[1,1,1], uso_estad="ALTO",
  objetivo="Consolidar la información de seguimiento técnico, financiero, ambiental y social de los proyectos aeroportuarios.",
  variables="Proyecto, avance físico, avance financiero, estado ambiental, estado social, hallazgos, alertas",
  obs="Es el registro integrador del modo aeroportuario y el único que ofrece una vista multidimensional del proyecto. Su homologación con el informe ejecutivo carretero (106) permitiría un informe ejecutivo único por modo."),
 dict(num=106, nombre="Informe ejecutivo carretero", area="Técnico", subarea="Seguimiento de proyectos",
  modo="Carretero", frecuencia="Mensual", base="NO", geobase="NO", cobertura="Nacional — concesiones carreteras",
  uso="NO", acceso="NO", pot=[1,1,1], uso_estad="ALTO",
  objetivo="Consolidar el estado de trámites ambientales, disponibilidad predial, valor del contrato y avance de los proyectos carreteros.",
  variables="Proyecto, porcentaje de trámites ambientales, porcentaje de disponibilidad predial, valor inicial del contrato, avance físico, avance financiero",
  obs="Registro integrador del modo carretero con variables de seguimiento de alto valor. No declara base de datos, lo que impide su explotación agregada; debe vincularse a ANIscopio."),
 dict(num=146, nombre="Relación de accidentes en tramo", area="Técnico", subarea="Seguridad vial",
  modo="Todos los modos de transporte", frecuencia="Mensual", base="NO", geobase="NO",
  cobertura="Nacional — tramos en operación", uso="NO", acceso="NO", pot=[1,1,1], uso_estad="ALTO",
  objetivo="Controlar la relación de accidentes ocurridos en cada tramo o unidad funcional de los proyectos.",
  variables="Proyecto, tramo, unidad funcional, fecha, número de accidentes, heridos, fallecidos, tipo de siniestro",
  obs="Núcleo del futuro registro de siniestralidad vial de la ANI (junto con 147, 148 y 174). Responde a los ODS 3.6 y 11.2 y al Plan Nacional de Seguridad Vial. Requiere definiciones armonizadas con ANSV y Medicina Legal y uso de CIE-10 para lesiones."),
 dict(num=147, nombre="Trazabilidad anual acumulada de accidentes en tramo / UF", area="Técnico", subarea="Seguridad vial",
  modo="Todos los modos de transporte", frecuencia="Anual", base="NO", geobase="NO",
  cobertura="Nacional — tramos en operación", uso="NO", acceso="NO", pot=[1,1,1], uso_estad="MEDIO",
  objetivo="Registrar la trazabilidad anual acumulada del porcentaje de accidentes en tramo y unidad funcional.",
  variables="Proyecto, tramo, año, accidentes acumulados, porcentaje, variación anual",
  obs="Agregado anual del registro 146: aporta la serie, pero al expresarse en porcentaje sin denominador explícito no es verificable."),
 dict(num=174, nombre="SIAC 8 Aspectos operativos y accidentalidad en el proyecto", area="Técnico", subarea="Seguridad vial",
  modo="Carretero", frecuencia="Mensual", base="SI", geobase="NO", cobertura="Nacional — proyectos carreteros",
  uso="SI", acceso="NO", pot=[1,1,1], uso_estad="ALTO",
  objetivo="Registrar los aspectos operativos del proyecto y los indicadores de accidentalidad (heridos y fallecidos).",
  variables="Proyecto, período, accidentes, heridos, fallecidos, aspectos operativos, observaciones",
  obs="Formato SIAC que sí aporta información de accidentalidad con fuente contractual. Debe articularse con los registros 146 a 148 para conformar un único registro de siniestralidad."),
 dict(num=159, nombre="Semáforo predial", area="Predial", subarea="Disponibilidad predial",
  modo="Todos los modos de transporte", frecuencia="Mensual", base="NO", geobase="NO",
  cobertura="Nacional — proyectos en ejecución", uso="NO", acceso="NO", pot=[1,1,0], uso_estad="MEDIO",
  objetivo="Presentar el estado de disponibilidad predial mediante un semáforo de predios disponibles y no disponibles.",
  variables="Proyecto, predios disponibles, predios no disponibles, porcentaje, semáforo",
  obs="Instrumento de comunicación gerencial, no un registro de detalle. Su valor exige vincularlo a la sábana predial (274) para que el semáforo sea trazable."),
 dict(num=140, nombre="Reporte de accidentes / incidentes del concesionario en frentes de obra", area="Técnico", subarea="Seguridad y salud en el trabajo",
  modo="Todos los modos de transporte", frecuencia="Mensual", base="NO", geobase="NO",
  cobertura="Nacional — frentes de obra activos", uso="NO", acceso="NO", pot=[1,1,0], uso_estad="MEDIO",
  objetivo="Registrar los accidentes e incidentes laborales ocurridos en los frentes de obra de los proyectos.",
  variables="Proyecto, frente de obra, fecha, tipo de evento, gravedad, trabajadores afectados, causa",
  obs="Registro de seguridad y salud en el trabajo, complementario al de siniestralidad vial. Requiere adoptar la clasificación de accidentalidad laboral y reportar días perdidos."),
 dict(num=130, nombre="Evaluación de percepción uso de los puertos", area="Técnico", subarea="Satisfacción del usuario",
  modo="Puertos", frecuencia="Anual", base="NO", geobase="NO", cobertura="Nacional — zonas portuarias",
  uso="NO", acceso="NO", pot=[1,1,0], uso_estad="BAJO",
  objetivo="Medir la percepción de los usuarios sobre el uso de los puertos.",
  variables="Zona portuaria, usuario, dimensión evaluada, calificación buena / mala",
  obs="Escala dicotómica (buena/mala) que impide análisis de gradación. Debe adoptarse una escala Likert y documentarse el diseño muestral."),
 dict(num=122, nombre="Consolidado evaluación percepción uso de los puertos", area="Técnico", subarea="Satisfacción del usuario",
  modo="Puertos", frecuencia="Anual", base="NO", geobase="NO", cobertura="Nacional — zonas portuarias",
  uso="NO", acceso="NO", pot=[1,1,0], uso_estad="BAJO",
  objetivo="Consolidar los resultados de la evaluación de percepción del uso de los puertos.",
  variables="Zona portuaria, dimensión, resultado consolidado, período",
  obs="Agregado del registro 130, con la misma limitación de escala. No debe priorizarse mientras no se rediseñe el instrumento de base."),
 dict(num=301, nombre="Informe mensual de Seguimiento al Proyecto", area="Técnico", subarea="Seguimiento de proyectos",
  modo="Carretero", frecuencia="Mensual", base="NO", geobase="NO", cobertura="Nacional — concesiones carreteras",
  uso="N.A", acceso="N.A", pot=[1,1,1], uso_estad="ALTO",
  objetivo="Documentar el seguimiento mensual del avance de los proyectos carreteros concesionados.",
  variables="Proyecto, avance físico, avance financiero, hitos, alertas, compromisos",
  obs="Registro de seguimiento con alto valor, pero sin base de datos ni caracterización de uso estadístico. Es el insumo natural del tablero de proyectos y debe migrarse a ANIscopio."),
 dict(num=168, nombre="Administración de permisos de concesión portuaria", area="Técnico", subarea="Permisos portuarios",
  modo="Puertos", frecuencia="Eventual", base="NO", geobase="NO", cobertura="Nacional — zonas portuarias",
  uso="NO", acceso="NO", pot=[1,1,0], uso_estad="MEDIO",
  objetivo="Registrar las actas de seguimiento a los permisos y concesiones portuarias.",
  variables="Permiso, concesionario, zona portuaria, número de actas, estado, fecha",
  obs="Registro de control administrativo con potencial limitado. Su utilidad estadística exige normalizar el catálogo de tipos de permiso."),
 dict(num=63, nombre="Verificación del pago de contraprestación portuaria", area="Técnico", subarea="Contraprestaciones",
  modo="Puertos", frecuencia="Trimestral", base="SI", geobase="NO", cobertura="Nacional — concesiones portuarias",
  uso="NO", acceso="NO", pot=[1,1,1], uso_estad="MEDIO",
  objetivo="Verificar y hacer seguimiento al pago de las contraprestaciones portuarias.",
  variables="Concesión, período, valor de contraprestación, valor pagado, saldo, estado",
  obs="Registro fiscal del modo portuario, comparable con el FOSEVI (10) y con el recaudo (290) en su lógica de conciliación. Requiere instructivo y reglas de validación."),
 dict(num=12, nombre="Pendientes ambientales", area="Ambiental", subarea="Licenciamiento ambiental",
  modo="Todos los modos de transporte", frecuencia="Mensual", base="SI", geobase="NO",
  cobertura="Nacional — proyectos con obligaciones ambientales", uso="SI", acceso="NO", pot=[1,1,0], uso_estad="MEDIO",
  objetivo="Registrar las obligaciones ambientales pendientes de atención y cumplimiento en los proyectos.",
  variables="Proyecto, obligación, estado, fecha de vencimiento, responsable, avance",
  obs="Complementa el registro 13 desde la perspectiva de pendientes. Ambos deben consolidarse en un único registro de obligaciones ambientales con catálogo normalizado."),
 dict(num=153, nombre="Control de obligaciones del instrumento de manejo ambiental", area="Ambiental", subarea="Licenciamiento ambiental",
  modo="Todos los modos de transporte", frecuencia="Mensual", base="NO", geobase="NO",
  cobertura="Nacional — proyectos con instrumento de manejo ambiental", uso="NO", acceso="NO", pot=[1,1,0], uso_estad="MEDIO",
  objetivo="Controlar el cumplimiento de las obligaciones del instrumento de manejo ambiental en los medios abiótico, biótico y socioeconómico.",
  variables="Proyecto, medio (abiótico, biótico, socioeconómico), obligación, porcentaje de cumplimiento, porcentaje de avance",
  obs="Tercer registro de la familia ambiental (12, 13, 153, 220) sin consolidación entre ellos: la recomendación es constituir un único registro ambiental con catálogo de obligaciones."),
 dict(num=315, nombre="Diagnóstico Socioeconómico", area="Social", subarea="Diagnóstico territorial",
  modo="Carretero", frecuencia="Anual", base="SI", geobase="NO", cobertura="Nacional — área de influencia de proyectos",
  uso="N.A", acceso="N.A", pot=[1,1,1], uso_estad="MEDIO",
  objetivo="Caracterizar los impactos socioprediales y las condiciones socioeconómicas del área de influencia de los proyectos.",
  variables="Proyecto, municipio, población, hogares, impactos socioprediales, indicadores socioeconómicos",
  obs="Registro con alto potencial para análisis territorial y de impacto distributivo. Requiere desagregación por sexo, edad y grupo étnico, y adopción de DIVIPOLA."),
 dict(num=305, nombre="Plan de Inversiones General - Puertos", area="Financiero", subarea="Inversión",
  modo="Puertos", frecuencia="Anual", base="NO", geobase="NO", cobertura="Nacional — concesiones portuarias",
  uso="N.A", acceso="N.A", pot=[1,1,1], uso_estad="MEDIO",
  objetivo="Registrar el plan de inversión del modo portuario y su porcentaje de ejecución.",
  variables="Concesión, valor del plan de inversión, porcentaje ejecutado, porcentaje por ejecutar, período",
  obs="Aporta la visión de programación de la inversión portuaria. Debe vincularse a los registros de inversión privada (277, 289, 311) para una serie completa por modo."),

 dict(num=61, nombre="Liquidación de Contratos APP y Concesión", area="Contractual", subarea="Liquidación contractual",
  modo="Todos los modos de transporte", frecuencia="Eventual", base="SI", geobase="NO",
  cobertura="Nacional — contratos liquidados", uso="SI", acceso="NO", pot=[1,1,1], uso_estad="MEDIO",
  objetivo="Registrar la información asociada al proceso de liquidación de los contratos APP y de concesión.",
  variables="Contrato, fecha de terminación, estado de liquidación, acta, saldo final, observaciones",
  obs="Registro del cierre del ciclo contractual. Su valor estadístico está en medir duración efectiva y resultados finales de las concesiones, insumo para el diseño de nuevos contratos."),
]

# --------------------------------------------------------------- indicadores --
# Indicadores de calidad para los registros con caracterización breve, derivados
# de sus propios atributos declarados (base de datos, objetivo y variables).
for _r in RA_BREVES:
    _r.setdefault("completitud", "Buena" if (_r.get("base") == "SI" and _r.get("variables")) else "Aceptable")
    _r.setdefault("cobertura_q", "Aceptable" if _r.get("cobertura") else "Deficiente")
    _r.setdefault("consistencia", "Aceptable" if _r.get("base") == "SI" else "Deficiente")
    _r.setdefault("coherencia", "Aceptable" if _r.get("base") == "SI" else "Deficiente")
    _r.setdefault("fuente", "")
    _r.setdefault("vp", "")
    _r.setdefault("dependencia", "")
    _r.setdefault("cargo", "Profesional del GIT responsable")
    _r.setdefault("desag", "Proyecto" if _r.get("geobase") == "NO" else "Proyecto, municipio, departamento")
    _r.setdefault("grupos", "NO")
    _r.setdefault("cuales", "N.A")
    _r.setdefault("medios", "ANIscopio" if _r.get("base") == "SI" else "SharePoint")
    _r.setdefault("plan", [])
