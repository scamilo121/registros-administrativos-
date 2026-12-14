# -*- coding: utf-8 -*-
"""
Pre-diligenciamiento del inventario y diagnóstico de registros administrativos
misionales de la Agencia Nacional de Infraestructura (ANI).

FUENTE DE LA EVIDENCIA: documentación pública de la ANI (fichas metodológicas y
manuales de la Operación Estadística de Tráfico y Recaudo del modo carretero
SEPG-I-011, SEPG-M-007, SEPG-M-008; informes de difusión OETR; informes de
rendición de cuentas; normograma del sector transporte) y lineamientos del DANE.

NATURALEZA: borrador técnico de experto. Las valoraciones 0/1 de condiciones y
0-3 de atributos son estimaciones sustentadas en la evidencia pública disponible
y DEBEN validarse contra la documentación interna del área responsable de cada
registro (Anexo A del DANE) antes de su formalización. El campo
'observaciones' de cada registro declara el nivel de certeza.
"""

REGISTROS = [
    # ------------------------------------------------------------------ RA-01
    dict(
        id="RA-01",
        nombre="Tráfico, tarifas y recaudo en estaciones de peaje (SIAC 7 / ANIscopio)",
        dependencia="Subdirección de Planeación y Gestión — GIT Planeación; GIT TIC (ANIscopio)",
        proceso="Seguimiento a la operación de proyectos de concesión carretera",
        objetivo=("Registrar mensualmente el volumen de tráfico, las tarifas aplicadas y el recaudo por categoría "
                  "vehicular en cada estación de peaje, como insumo del seguimiento contractual y de la Operación "
                  "Estadística de Tráfico y Recaudo del modo carretero (OETR)."),
        norma=("Ley 105 de 1993; Ley 1508 de 2012; Decreto 4165 de 2011; contratos de concesión y sus apéndices "
               "técnicos; resoluciones de peaje del Ministerio de Transporte"),
        unidad="Tránsito vehicular por estación de peaje, categoría y mes",
        variables=("Concesión, contrato, estación de peaje, latitud y longitud, año y mes, categoría vehicular "
                   "(básica, especial, exentos Ley 727 de 2001, evasores), tarifa, tráfico, recaudo, contribución "
                   "al Fondo de Seguridad Vial, TPD"),
        periodicidad="Mensual",
        cobertura="Nacional",
        instrumento="Formulario electrónico SIAC 7 (SEPG-F-041) diligenciado por la interventoría; cargue en ANIscopio",
        sistema="ANIscopio — módulo de tráfico, tarifas y recaudo (legado: SIAC en Excel)",
        uso_actual="Producción de estadística derivada",
        tema="Transporte — infraestructura carretera concesionada",
        uso_potencial="Producción de estadística derivada; Contraste de información",
        demanda_txt=("OETR mensual y anual; indicadores de costos de transporte y competitividad; proyecciones de "
                     "tráfico para estructuración de nuevos APP; seguimiento contractual y financiero de peajes"),
        responsable="Coordinador(a) de la OETR — GIT Planeación",
        observaciones=("Alta certeza: registro documentado públicamente en la ficha metodológica SEPG-I-011 y en los "
                       "manuales SEPG-M-007 (crítica) y SEPG-M-008 (sistema y usuario). Operación estadística formalizada "
                       "bajo NTC PE 1000:2020 con 123 estaciones en seguimiento."),
        condiciones=[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        atributos=[3, 3, 3, 3, 2, 2, 3],
        just_calidad=("AT1: la OETR responde a demanda sectorial explícita. AT2: proceso normalizado con NTC PE 1000:2020 "
                      "y manuales de crítica y de sistema. AT3: cierre mensual con calendario y publicación de difusión. "
                      "AT4: bases y boletines publicados en el portal institucional. AT5: la clasificación de categorías "
                      "vehiculares no es plenamente homologable con la de otros modos ni con series previas a 2014. "
                      "AT6: la validación depende del reporte de la interventoría, con controles de rango y cuadre de "
                      "recaudo pero sin prueba de consistencia contra el sistema de recaudo del concesionario. "
                      "AT7: 100 % de completitud de reportes en 2025 y cobertura de las estaciones en seguimiento."),
        sc_potencial=95, sc_demanda=95, sc_factibilidad=95,
        just_prioridad=("Registro ancla del sistema estadístico de la entidad: máxima demanda y factibilidad. Su brecha "
                        "no es de diseño sino de comparabilidad de categorías y de contraste con fuentes de recaudo "
                        "electrónico, por lo que su prioridad es de consolidación y no de rescate."),
        diag=dict(
            caracterizacion=("Registro de operación continua alimentado por las interventorías de cada concesión a través "
                             "del formato SIAC 7, migrado al módulo de tráfico, tarifas y recaudo de ANIscopio (2021). "
                             "Su unidad de observación es el tránsito vehicular por estación de peaje y categoría "
                             "tarifaria, con desagregación mensual y cobertura nacional sobre la red vial concesionada "
                             "(123 estaciones en seguimiento en 2025). Es el insumo único de la OETR, operación "
                             "estadística que produce estadística derivada bajo los lineamientos del SEN."),
            fortalezas=[
                "Las 13 condiciones técnicas mínimas están cubiertas: existe fundamento normativo en la Ley 105 de 1993, "
                "la Ley 1508 de 2012 y los contratos de concesión, y el registro se produce de forma continua desde 2014.",
                "Diseño instrumental documentado: formulario SEPG-F-041 con tres apartados (identificación, componente "
                "de tarifas-tráfico-recaudo y resumen), manual de crítica SEPG-M-007 y manual de sistema y usuario SEPG-M-008.",
                "Trazabilidad metodológica verificable: ficha metodológica SEPG-I-011 alineada con las ocho fases de la "
                "NTC PE 1000:2020, con cronograma mensual y fecha de corte de la base.",
                "Difusión efectiva: boletines mensuales y anuales publicados, con series históricas desde enero de 2014, "
                "lo que satisface el atributo de accesibilidad.",
                "Completitud sobresaliente: en 2025 se reportó el 100 % de los reportes de las estaciones en seguimiento.",
            ],
            oportunidades=[
                "AT5 Coherencia — la canasta de categorías vehiculares (básica, especial, exentos, evasores) no está "
                "homologada con clasificaciones de otros modos ni con la serie previa a 2014, lo que impide comparaciones "
                "de largo plazo y entre fuentes. Causa: definiciones contractuales heterogéneas entre concesiones. Efecto: "
                "rupturas de serie y riesgo de interpretación errónea en análisis de competitividad.",
                "AT6 Precisión — la validación se apoya en el reporte de la interventoría y en controles de rango, sin "
                "contraste sistemático contra el recaudo electrónico del concesionario. Causa: ausencia de un proceso de "
                "cruce con la fuente transaccional. Efecto: el recaudo declarado puede diferir del efectivamente facturado "
                "sin que el registro lo detecte.",
                "AT2 Credibilidad (parcial) — no se documenta públicamente un plan de aseguramiento de la calidad con "
                "auditoría externa periódica de los conteos. Efecto: la confiabilidad descansa en el rol de la interventoría "
                "y no en un control independiente verificable.",
                "AT7 Completitud (margen) — la cobertura se mide sobre estaciones en seguimiento, no sobre el universo de "
                "estaciones de la red concesionada, lo que puede inducir una lectura de completitud del 100 % que en "
                "realidad es relativa al marco de seguimiento.",
            ],
            conclusion=("Apto para uso estadístico (IC 91,7). Es el registro más maduro del inventario y el candidato natural "
                        "a convertirse en referente interno de buenas prácticas. Su plan no busca rediseñarlo sino cerrar "
                        "brechas de comparabilidad y de control independiente."),
            recomendaciones=[
                "Construir y publicar una tabla de homologación de categorías vehiculares con equivalencia hacia atrás "
                "(serie 2003-2013) y con la clasificación usada por otros modos.",
                "Incorporar al manual de crítica un cruce obligatorio muestra contra el recaudo electrónico del concesionario "
                "y reportar la tasa de diferencia como indicador de calidad.",
                "Documentar el marco de cobertura (universo de estaciones frente a estaciones en seguimiento) en la ficha "
                "metodológica y en los boletines.",
            ]),
        acciones=[
            dict(hallazgo="Ausencia de tabla de homologación de categorías vehiculares que permita comparación con la serie 2003-2013 y con otros modos.",
                 ref="AT5 Coherencia",
                 accion="Elaborar y publicar la tabla de homologación de categorías vehiculares con equivalencias históricas y multimodales.",
                 producto="Tabla de homologación aprobada y anexa a la ficha metodológica SEPG-I-011",
                 resp="GIT Planeación — OETR",
                 ini="2027-01-15", fin="2027-04-30",
                 recursos="Equipo técnico OETR; revisión jurídica de definiciones contractuales",
                 indicador="Tabla publicada y aplicada en el 100 % de los boletines del semestre",
                 evidencia="Resolución o acto de adopción y anexo técnico publicado",
                 estado="No iniciado"),
            dict(hallazgo="La validación del recaudo no se contrasta con la fuente transaccional del concesionario.",
                 ref="AT6 Precisión",
                 accion="Incorporar al manual de crítica un cruce obligatorio contra el recaudo electrónico y un indicador de diferencia.",
                 producto="Versión actualizada de SEPG-M-007 con el procedimiento de cruce",
                 resp="GIT Planeación — OETR",
                 ini="2027-02-01", fin="2027-07-31",
                 recursos="Acceso a datos del concesionario; analista de datos",
                 indicador="Tasa de diferencia recaudo declarado / recaudo electrónico ≤ 1 % mensual",
                 evidencia="Manual aprobado y reporte mensual del indicador",
                 estado="No iniciado"),
        ]),

    # ------------------------------------------------------------------ RA-02
    dict(
        id="RA-02",
        nombre="Registro de contratos de concesión y APP (expediente contractual)",
        dependencia="Subdirección de Estructuración / Secretaría General — Gestión Contractual",
        proceso="Estructuración, adjudicación y administración de contratos de concesión y APP",
        objetivo=("Consolidar los datos de identificación, alcance, plazos, valores, aportes y obligaciones de cada "
                  "contrato de concesión o APP, para la administración contractual y el seguimiento del programa de "
                  "infraestructura concesionada."),
        norma=("Ley 80 de 1993; Ley 1150 de 2007; Ley 1508 de 2012; Decreto 1082 de 2015; Decreto 4165 de 2011; "
               "actos de adjudicación y contratos"),
        unidad="Contrato de concesión o APP (unidad de reporte: contrato)",
        variables=("Número y objeto del contrato, concesionario, plazo, valor, aportes ANI y Nación, miles de millones de "
                   "pesos, modo de transporte, departamentos y municipios del corredor, estado del contrato, fecha de "
                   "adjudicación y de inicio de operación, ingresos esperados"),
        periodicidad="Eventual / por demanda",
        cobertura="Nacional",
        instrumento="Expediente contractual electrónico y formatos de seguimiento contractual",
        sistema="SECOP II; repositorio documental institucional; ANIscopio (ficha del proyecto)",
        uso_actual="Seguimiento de política pública",
        tema="Transporte — inversión en infraestructura",
        uso_potencial="Marco o directorio estadístico; Producción de estadística derivada; Contraste de información",
        demanda_txt=("Seguimiento a la inversión en infraestructura (DNP, Ministerio de Transporte, CONFIS); cuentas "
                     "nacionales y formación bruta de capital fijo; informes al Congreso; indicadores de APP en el "
                     "marco de la OCDE y de compromisos internacionales"),
        responsable="Subdirector(a) de Estructuración / Coordinador(a) de Gestión Contractual",
        observaciones=("Certeza media-alta: la existencia del expediente contractual es indiscutible, pero el grado de "
                       "estructuración como base de datos única para uso estadístico debe verificarse con el área. "
                       "Requiere revisión de la distinción entre registro administrativo y repositorio documental."),
        condiciones=[1, 0, 1, 0, 0, 1, 1, 0, 1, 0, 1, 0, 0],
        atributos=[3, 2, 1, 1, 2, 1, 1],
        just_calidad=("AT1: altísima relevancia para medir inversión en infraestructura. AT2: la información contractual es "
                      "pública y auditable, pero no existe proceso estadístico documentado. AT3: la actualización es "
                      "eventual y dependiente de hitos contractuales, sin calendario. AT4: accesible vía SECOP II, sin "
                      "metadatos ni diccionario. AT5: la clasificación de modos y de estados contractuales no está "
                      "normalizada en un catálogo único. AT6: datos declarados sin reglas de validación automatizadas. "
                      "AT7: cobertura del universo contractual, pero con variables críticas incompletas (avance físico y "
                      "financiero)."),
        sc_potencial=92, sc_demanda=90, sc_factibilidad=80,
        just_prioridad=("Máximo potencial por su capacidad de alimentar un marco de proyectos de infraestructura y la "
                        "medición de la inversión, con factibilidad alta porque la información ya existe en el expediente "
                        "y en SECOP II. La brecha es de normalización, no de captura: es el 'quick win' de mayor retorno "
                        "del inventario."),
        diag=dict(
            caracterizacion=("Registro de naturaleza contractual que documenta cada vínculo entre la Nación —a través de la "
                             "ANI— y un concesionario. La unidad de observación es el contrato; sus variables describen "
                             "objeto, plazo, valor, aportes públicos, modo de transporte, territorio del corredor y estado. "
                             "Su producción es eventual, atada a hitos de estructuración, adjudicación y modificación "
                             "contractual, y hoy se soporta en el expediente electrónico y en SECOP II sin una capa de "
                             "normalización estadística."),
            fortalezas=[
                "C1 y C2 cumplidas: cada contrato tiene fundamento normativo propio y objeto documentado en el acto de adjudicación.",
                "Cobertura completa del universo contractual: no hay contrato de la Agencia que no esté en el expediente.",
                "Fuente de altísimo valor para medir inversión comprometida, distribución territorial de la inversión y "
                "composición modal del programa concesionado.",
                "C7 y C9 disponibles: existencia de formatos de seguimiento y de sistemas (SECOP II, ANIscopio) que ya "
                "almacenan los datos.",
            ],
            oportunidades=[
                "C3 y C10 — no hay diccionario de datos ni catálogo de variables del expediente contractual. Causa: el "
                "expediente se organiza con criterio jurídico-documental, no estadístico. Efecto: cada consulta exige "
                "lectura manual del documento y los resultados no son reproducibles.",
                "C4 y AT3 — la periodicidad de actualización es eventual, sin calendario ni fecha de corte. Causa: el "
                "registro se actualiza cuando ocurre un hecho contractual. Efecto: cualquier serie temporal se construye "
                "con rezagos heterogéneos y no es comparable entre vigencias.",
                "C5 y C6 — no existe marco conceptual ni uso sistemático de clasificaciones (modo de transporte, DIVIPOLA "
                "del corredor, CIIU del concesionario). Efecto: imposibilidad de agregar por territorio o por sector.",
                "C11 a C13 — no se identifica una base de datos única consolidada con reglas de validación, control de "
                "versiones y respaldo documentado. Causa: convivencia de repositorio documental y sistema transaccional. "
                "Efecto: riesgo de discrepancias entre el dato contractual y el reportado.",
                "AT7 — variables de avance físico y financiero no se registran en el mismo conjunto, lo que impide medir "
                "ejecución real frente a compromiso.",
            ],
            conclusion=("Requiere mejoras (IC 56,7). El registro no es apto aún para uso estadístico oficial, pero es el de "
                        "mayor potencial del inventario: con normalización de variables y adopción de clasificaciones puede "
                        "convertirse en el marco de proyectos de infraestructura de la entidad en un horizonte de dos "
                        "vigencias."),
            recomendaciones=[
                "Diseñar el diccionario de datos del expediente contractual con las variables mínimas para uso estadístico "
                "y adoptar DIVIPOLA y la clasificación modal del Ministerio de Transporte.",
                "Definir una fecha de corte trimestral y un calendario de consolidación, independiente de los hitos contractuales.",
                "Construir una tabla única de contratos con reglas de validación (unicidad de número de contrato, "
                "coherencia valor-plazo-aportes) y control de versiones.",
                "Incorporar el avance físico y financiero como variables del mismo conjunto para habilitar indicadores de "
                "ejecución.",
            ]),
        acciones=[
            dict(hallazgo="El expediente contractual carece de diccionario de datos y de catálogo de variables para uso estadístico.",
                 ref="C10 / C3",
                 accion="Diseñar el diccionario de datos del registro con definición, dominio y reglas de validación de cada variable.",
                 producto="Diccionario de datos aprobado bajo el modelo DANE (Anexo D)",
                 resp="Subdirección de Estructuración — Gestión Contractual",
                 ini="2027-01-20", fin="2027-05-31",
                 recursos="Profesional de planeación; apoyo metodológico; revisión jurídica",
                 indicador="100 % de las variables del registro definidas y validadas con el área",
                 evidencia="Diccionario aprobado por acto administrativo interno",
                 estado="No iniciado"),
            dict(hallazgo="No existe base de datos única consolidada del universo contractual con reglas de validación.",
                 ref="C11 / AT6",
                 accion="Consolidar una tabla maestra de contratos con reglas de validación y control de versiones.",
                 producto="Tabla maestra de contratos con bitácora de cambios y validaciones",
                 resp="Oficina de Tecnología — Gestión Contractual",
                 ini="2027-03-01", fin="2027-09-30",
                 recursos="Desarrollo en el sistema de información; analista de datos",
                 indicador="Cero duplicados de número de contrato; 100 % de registros con valor y plazo diligenciados",
                 evidencia="Modelo de datos y reporte de validación",
                 estado="No iniciado"),
            dict(hallazgo="Periodicidad eventual sin calendario ni fecha de corte, lo que impide construir series comparables.",
                 ref="C4 / AT3",
                 accion="Establecer corte trimestral con calendario publicado y fecha de cierre de la base.",
                 producto="Calendario de consolidación aprobado y publicado",
                 resp="Subdirección de Estructuración",
                 ini="2027-02-01", fin="2027-06-30",
                 recursos="Sin costo adicional",
                 indicador="Cuatro cortes anuales publicados en las fechas del calendario",
                 evidencia="Calendario y actas de cierre de cada corte",
                 estado="No iniciado"),
            dict(hallazgo="Variables de avance físico y financiero no integradas al registro, lo que impide medir ejecución.",
                 ref="AT7 / C3",
                 accion="Integrar avance físico y financiero al conjunto de datos contractual.",
                 producto="Variables de ejecución incorporadas al registro y a la tabla maestra",
                 resp="Subdirección de Planeación y Gestión",
                 ini="2027-05-01", fin="2027-12-15",
                 recursos="Coordinación con supervisión e interventorías",
                 indicador="Indicador de ejecución física y financiera calculable para el 100 % de contratos vigentes",
                 evidencia="Reporte trimestral de ejecución generado desde la base",
                 estado="No iniciado"),
        ]),

    # ------------------------------------------------------------------ RA-03
    dict(
        id="RA-03",
        nombre="Inventario de estaciones de peaje y de conteo (registro georreferenciado)",
        dependencia="Subdirección de Planeación y Gestión — GIT Planeación",
        proceso="Seguimiento a la operación de recaudo y de aforo vehicular",
        objetivo=("Identificar y georreferenciar cada estación de peaje y de conteo de la red concesionada, con sus "
                  "atributos de operación, para soportar el seguimiento del recaudo y el análisis de tráfico."),
        norma=("Ley 105 de 1993; contratos de concesión; resoluciones de peaje del Ministerio de Transporte; "
               "Decreto 4165 de 2011"),
        unidad="Estación de peaje o de conteo (unidad de reporte: estación)",
        variables=("Código de estación, nombre, concesión, modo, latitud, longitud, departamento y municipio (DIVIPOLA), "
                   "categorías tarifarias, sentido, número de carriles, fecha de inicio de operación, estado"),
        periodicidad="Eventual / por demanda",
        cobertura="Nacional",
        instrumento="Formato de registro de estaciones y cargue en el módulo geográfico de ANIscopio",
        sistema="ANIscopio — componente de sistema de información geográfica",
        uso_actual="Marco o directorio estadístico",
        tema="Transporte — infraestructura carretera concesionada",
        uso_potencial="Marco o directorio estadístico; Producción de estadística derivada; Completitud de variables",
        demanda_txt=("Marco para la OETR; análisis espacial de tráfico y de accidentalidad; planeación de nuevos peajes; "
                     "cruces con información predial y de siniestralidad"),
        responsable="Coordinador(a) de la OETR — GIT Planeación",
        observaciones=("Certeza media-alta: el inventario existe y está georreferenciado en ANIscopio; su formalización "
                       "como registro administrativo independiente, con diccionario y reglas de actualización, debe "
                       "confirmarse."),
        condiciones=[1, 1, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1],
        atributos=[3, 3, 3, 2, 3, 2, 2],
        just_calidad=("AT1: es el marco sobre el que se construye toda la estadística de tráfico. AT2: información "
                      "verificable contra el contrato y la resolución de peaje. AT3: disponibilidad permanente en "
                      "ANIscopio con actualización en el momento del cambio. AT4: acceso restringido a usuarios "
                      "institucionales, sin publicación de metadatos. AT5: códigos DIVIPOLA consistentes y buena "
                      "coherencia interna. AT6: validación de rangos de coordenadas, sin control de duplicidad "
                      "sistemático. AT7: cobertura del universo de estaciones en operación, con atributos de carriles "
                      "y capacidad incompletos."),
        sc_potencial=85, sc_demanda=85, sc_factibilidad=90,
        just_prioridad=("Potencial alto como marco estadístico y factibilidad muy alta por tratarse de un conjunto "
                        "pequeño, estable y ya digitalizado. Su brecha es de documentación y apertura, no de captura."),
        diag=dict(
            caracterizacion=("Directorio de estaciones de peaje y de conteo con atributos operativos y localización "
                             "geográfica, alojado en el componente SIG de ANIscopio. Su unidad es la estación y su "
                             "producción es eventual, activada por la entrada en operación, el cambio de tarifa o el "
                             "cierre de una estación. Funciona de hecho como marco estadístico de la OETR, aunque no "
                             "está formalizado con ese propósito."),
            fortalezas=[
                "Georreferenciación con latitud y longitud y codificación territorial, lo que habilita análisis espacial "
                "y cruces con otras fuentes.",
                "Coherencia interna alta: los códigos de estación y de concesión son estables y consistentes entre vigencias.",
                "Cobertura del universo de estaciones en operación, condición necesaria para cualquier marco estadístico.",
                "Disponibilidad permanente en ANIscopio, con actualización en el momento del hecho administrativo.",
            ],
            oportunidades=[
                "C5 y C10 — no hay marco conceptual ni diccionario de datos del directorio: los atributos existen en el "
                "sistema pero no están especificados. Causa: el registro se diseñó para la operación y no para su "
                "explotación estadística. Efecto: cada usuario interpreta las variables de manera distinta.",
                "AT4 — acceso restringido a usuarios institucionales y sin metadatos publicados. Causa: ausencia de una "
                "política de datos abiertos para el directorio. Efecto: subutilización y dependencia de solicitudes "
                "formales para investigación.",
                "AT6 — la validación se limita a rangos de coordenadas, sin control sistemático de duplicidad ni de "
                "consistencia entre la estación y su concesión. Efecto: riesgo de registros duplicados tras cambios "
                "de operador.",
                "AT7 — atributos de capacidad (número de carriles, sentido, equipamiento) incompletos, lo que impide "
                "normalizar el tráfico por capacidad instalada.",
            ],
            conclusion=("Apto para uso estadístico (IC 88,3) como directorio. Su valor no está en sí mismo sino en que "
                        "habilita los demás registros: formalizarlo como marco estadístico es la acción de mayor "
                        "apalancamiento del inventario."),
            recomendaciones=[
                "Formalizar el directorio como marco estadístico con diccionario de datos y nota metodológica publicada.",
                "Publicar el listado de estaciones con atributos no sensibles en el portal de datos abiertos.",
                "Implementar control de duplicidad por combinación estación-concesión y bitácora de cambios de operador.",
                "Completar los atributos de capacidad para habilitar indicadores de saturación.",
            ]),
        acciones=[
            dict(hallazgo="El directorio de estaciones no cuenta con marco conceptual ni diccionario de datos formalizado.",
                 ref="C5 / C10",
                 accion="Formalizar el directorio como marco estadístico con diccionario de datos y nota metodológica.",
                 producto="Documento de marco estadístico y diccionario de datos publicado",
                 resp="GIT Planeación — OETR",
                 ini="2027-01-15", fin="2027-06-30",
                 recursos="Equipo OETR",
                 indicador="Directorio formalizado y referenciado en la ficha metodológica",
                 evidencia="Documento aprobado y publicado en el portal institucional",
                 estado="No iniciado"),
            dict(hallazgo="Atributos de capacidad de la estación incompletos, lo que impide análisis de saturación.",
                 ref="AT7",
                 accion="Completar y validar los atributos de capacidad, sentido y equipamiento de cada estación.",
                 producto="Directorio con el 100 % de atributos de capacidad diligenciados",
                 resp="GIT Planeación",
                 ini="2027-03-01", fin="2027-08-31",
                 recursos="Verificación en campo con interventorías",
                 indicador="Porcentaje de estaciones con capacidad registrada = 100 %",
                 evidencia="Reporte de validación del directorio",
                 estado="No iniciado"),
        ]),

    # ------------------------------------------------------------------ RA-04
    dict(
        id="RA-04",
        nombre="Recaudo de peaje y contribuciones (Fondo de Seguridad Vial y otras sobretasas)",
        dependencia="Subdirección Financiera — Tesorería y GIT Planeación",
        proceso="Gestión financiera y seguimiento del recaudo de la red concesionada",
        objetivo=("Registrar el recaudo efectivo por peaje y por contribuciones asociadas (Fondo de Seguridad Vial y "
                  "otras sobretasas), para el control financiero de las concesiones y la conciliación de aportes."),
        norma=("Ley 105 de 1993; Ley 1508 de 2012; Ley 1702 de 2013; resoluciones de peaje del Ministerio de Transporte; "
               "contratos de concesión"),
        unidad="Recaudo mensual por estación y por concepto",
        variables=("Estación, concesión, mes, concepto (peaje, contribución FSV, sobretasa), valor recaudado, valor "
                   "facturado, valor transferido, saldo, fecha de transferencia, categoría vehicular"),
        periodicidad="Mensual",
        cobertura="Nacional",
        instrumento="Reportes financieros de concesionario e interventoría; conciliación con el módulo de recaudo",
        sistema="ANIscopio (módulo de recaudo); sistema financiero institucional",
        uso_actual="Seguimiento de política pública",
        tema="Transporte — financiamiento de infraestructura",
        uso_potencial="Producción de estadística derivada; Contraste de información",
        demanda_txt=("Seguimiento al recaudo y a las transferencias al Fondo de Seguridad Vial; estimación de ingresos "
                     "esperados de concesiones; conciliaciones con la Dirección General de Crédito Público y Tesoro Nacional"),
        responsable="Subdirector(a) Financiero(a)",
        observaciones=("Certeza media: el recaudo es un dato financiero verificable, pero su existencia como registro "
                       "administrativo estructurado, distinto del flujo contable, debe confirmarse con la Subdirección "
                       "Financiera."),
        condiciones=[1, 1, 1, 1, 0, 1, 1, 0, 1, 0, 1, 1, 1],
        atributos=[3, 2, 3, 2, 2, 2, 2],
        just_calidad=("AT1: el recaudo es la variable de cierre financiero de la concesión. AT2: cifras conciliables con "
                      "contabilidad y con el recaudo del concesionario. AT3: cierre mensual alineado con la OETR. "
                      "AT4: disponible para usuarios internos, sin publicación desagregada. AT5: la clasificación de "
                      "conceptos no siempre separa peaje de contribución. AT6: conciliación manual, con diferencias "
                      "gestionadas caso a caso. AT7: cobertura de todos los peajes en operación, con rezago en "
                      "estaciones de recaudo manual."),
        sc_potencial=88, sc_demanda=90, sc_factibilidad=75,
        just_prioridad=("Alta demanda institucional por su efecto fiscal y en el Fondo de Seguridad Vial, con "
                        "factibilidad media porque exige articulación con el área financiera y con el concesionario. "
                        "Su mejora se concentra en la separación de conceptos y en la conciliación automatizada."),
        diag=dict(
            caracterizacion=("Registro de flujo financiero mensual que asocia a cada estación de peaje los valores "
                             "recaudados, facturados y transferidos por concepto. Su unidad de observación es el recaudo "
                             "mensual por estación y concepto, con cobertura nacional sobre la red concesionada. Se "
                             "alimenta de reportes del concesionario e interventoría y se concilia con el área financiera."),
            fortalezas=[
                "Cierre mensual sincronizado con la OETR, lo que garantiza oportunidad y consistencia temporal.",
                "Cifras auditables: cada valor es conciliable con la contabilidad institucional y con el recaudo del concesionario.",
                "Cobertura completa de las estaciones en operación.",
                "Existencia de proceso de conciliación documentado entre áreas, aunque manual.",
            ],
            oportunidades=[
                "C8 y C10 — sin instructivo de diligenciamiento ni diccionario de datos, la clasificación de conceptos "
                "queda a criterio del reportante. Efecto: peaje y contribución al FSV se mezclan y no es posible aislar "
                "el recaudo propio de la concesión.",
                "AT5 — la falta de separación de conceptos rompe la comparabilidad con las series de la OETR y con los "
                "reportes al Fondo de Seguridad Vial. Causa: origen contable del dato frente a origen operativo del tráfico.",
                "AT6 — conciliación manual con diferencias gestionadas caso a caso, sin umbral ni indicador de tolerancia. "
                "Efecto: el esfuerzo operativo crece con el número de estaciones y el riesgo de error no es medible.",
                "AT4 — ausencia de publicación desagregada, lo que limita el uso por parte de investigadores y de otras "
                "entidades del sector.",
            ],
            conclusion=("Apto con reservas (IC 78,3). La calidad del dato financiero es alta, pero su estructura no permite "
                        "explotación estadística desagregada por concepto. La brecha es de normalización contable, no de "
                        "confiabilidad."),
            recomendaciones=[
                "Separar en el registro los conceptos de peaje, contribución al FSV y otras sobretasas con códigos únicos.",
                "Documentar el instructivo de reporte y el diccionario de datos asociado a cada concepto.",
                "Automatizar la conciliación con umbrales de tolerancia e indicador de diferencia mensual.",
                "Publicar el recaudo agregado por estación y concepto en el portal institucional.",
            ]),
        acciones=[
            dict(hallazgo="Peaje y contribuciones se registran sin separación por concepto, lo que impide aislar el recaudo propio.",
                 ref="AT5 / C3",
                 accion="Rediseñar la estructura del registro con códigos únicos por concepto y categoría.",
                 producto="Estructura de datos normalizada y aplicada en todos los reportes",
                 resp="Subdirección Financiera — Tesorería",
                 ini="2027-02-01", fin="2027-07-31",
                 recursos="Analista financiero; apoyo de TIC",
                 indicador="100 % de los registros con concepto codificado de forma unívoca",
                 evidencia="Estructura aprobada y primer reporte mensual generado con la nueva codificación",
                 estado="No iniciado"),
            dict(hallazgo="Conciliación manual sin umbral de tolerancia ni indicador de diferencia.",
                 ref="AT6",
                 accion="Automatizar la conciliación recaudo-contabilidad con umbrales e indicador de diferencia.",
                 producto="Rutina de conciliación automática y tablero de diferencias",
                 resp="Subdirección Financiera",
                 ini="2027-04-01", fin="2027-10-31",
                 recursos="Desarrollo en el sistema financiero",
                 indicador="Diferencia conciliada ≤ 0,5 % mensual y 100 % de casos con trazabilidad",
                 evidencia="Tablero de conciliación mensual",
                 estado="No iniciado"),
        ]),

    # ------------------------------------------------------------------ RA-05
    dict(
        id="RA-05",
        nombre="Aforos y conteo vehicular en estaciones de conteo",
        dependencia="Subdirección de Planeación y Gestión — GIT Planeación",
        proceso="Medición del tráfico en la red concesionada",
        objetivo=("Medir el volumen y la composición del tráfico vehicular en estaciones de conteo, para caracterizar "
                  "la demanda de la red y alimentar los análisis de tráfico y de capacidad."),
        norma=("Ley 105 de 1993; contratos de concesión (obligaciones de aforo); manuales de la OETR"),
        unidad="Paso vehicular clasificado por tipo, en estación de conteo y período",
        variables=("Estación de conteo, fecha, franja horaria, tipo de vehículo, sentido, volumen, velocidad, "
                   "ocupación, condiciones de medición"),
        periodicidad="Continua (tiempo real)",
        cobertura="Nacional",
        instrumento="Conteos manuales y automáticos (espiras, lazos, cámaras) reportados por la interventoría",
        sistema="ANIscopio; repositorios de la interventoría",
        uso_actual="Contraste de información",
        tema="Transporte — operación de la red vial",
        uso_potencial="Producción de estadística derivada; Marco o directorio estadístico; Contraste de información",
        demanda_txt=("Modelación de demanda para estructuración de nuevos proyectos; análisis de capacidad y de "
                     "congestión; indicadores de movilidad; validación del tráfico facturado en peajes"),
        responsable="Coordinador(a) de la OETR — GIT Planeación",
        observaciones=("Certeza media: los aforos existen por obligación contractual, pero su estandarización, "
                       "cobertura y almacenamiento como base única deben verificarse; es el registro con mayor "
                       "heterogeneidad técnica del inventario."),
        condiciones=[1, 1, 1, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0],
        atributos=[3, 2, 2, 1, 1, 1, 1],
        just_calidad=("AT1: información crítica para modelar demanda y dimensionar infraestructura. AT2: la medición "
                      "depende del método de cada interventoría. AT3: existe dato cercano al tiempo real pero su "
                      "consolidación es irregular. AT4: datos dispersos en repositorios de interventorías. AT5: la "
                      "clasificación vehicular varía entre proyectos. AT6: sin reglas de validación ni pruebas de "
                      "exactitud del equipo de conteo. AT7: cobertura limitada a estaciones existentes, con vacíos "
                      "en corredores nuevos."),
        sc_potencial=92, sc_demanda=88, sc_factibilidad=75,
        just_prioridad=("Potencial muy alto porque habilita la planeación de infraestructura y el contraste del tráfico "
                        "facturado; la brecha es enorme y la factibilidad razonable, lo que lo convierte en la "
                        "intervención de mayor impacto del inventario."),
        diag=dict(
            caracterizacion=("Conjunto de mediciones de tráfico realizadas en estaciones de conteo mediante métodos "
                             "manuales y automáticos, con obligación contractual de reporte por parte de las "
                             "interventorías. Su unidad es el paso vehicular clasificado por tipo en una estación y "
                             "período determinados. La producción es continua en la fuente, pero la consolidación "
                             "institucional es irregular y heterogénea entre proyectos."),
            fortalezas=[
                "Existe obligación contractual de aforo, lo que garantiza la generación continua del dato en la fuente.",
                "La información responde a una necesidad técnica real: modelación de demanda y dimensionamiento de "
                "capacidad.",
                "Hay disponibilidad de tecnología de conteo automático en varios corredores, lo que reduce el error humano.",
                "El registro puede contrastar el tráfico facturado en peajes, aportando credibilidad al RA-01.",
            ],
            oportunidades=[
                "C6 y C10 — no hay clasificación vehicular única ni diccionario de datos. Causa: cada contrato define su "
                "propio esquema de conteo. Efecto: los datos no son agregables entre corredores y la comparación "
                "internacional es imposible.",
                "C8 y C9 — ausencia de instructivo común y de herramienta única de captura: cada interventoría usa "
                "formatos y equipos distintos. Efecto: heterogeneidad de método que se confunde con variación real del tráfico.",
                "C11 a C13 — no existe base consolidada, proceso de validación documentado ni respaldo institucional. "
                "Efecto: la información puede perderse al terminar el contrato de interventoría, con riesgo de "
                "irreversibilidad de la serie histórica.",
                "AT6 — sin pruebas de exactitud del equipo ni reglas de validación de rangos, el error de medición no "
                "es estimable, lo que impide declarar la precisión del dato.",
                "AT7 — la cobertura depende de las estaciones existentes y no de un diseño de muestra o de marco, lo que "
                "impide inferencia sobre corredores sin aforo.",
            ],
            conclusion=("Requiere mejoras (IC 56,7). Registro de altísimo valor estratégico con calidad técnica "
                        "insuficiente: la heterogeneidad de métodos impide hoy usarlo como fuente oficial. Su "
                        "fortalecimiento debe ser la primera prioridad de inversión estadística de la entidad."),
            recomendaciones=[
                "Adoptar una clasificación vehicular única, homologada con la del RA-01 y con estándares internacionales.",
                "Diseñar un instructivo común de aforo y una plataforma única de cargue con reglas de validación automáticas.",
                "Definir un diseño de cobertura basado en marco (estaciones por corredor y por tipo de vía) y documentarlo.",
                "Establecer pruebas periódicas de exactitud de los equipos de conteo y reportar el error de medición.",
                "Consolidar la serie histórica en una base institucional que no dependa del contrato de interventoría.",
            ]),
        acciones=[
            dict(hallazgo="No existe clasificación vehicular única; cada contrato define su esquema de conteo.",
                 ref="C6 / AT5",
                 accion="Adoptar una clasificación vehicular única homologada con la del registro de peajes y con estándares internacionales.",
                 producto="Clasificación vehicular oficial adoptada mediante acto administrativo",
                 resp="GIT Planeación — OETR",
                 ini="2027-01-15", fin="2027-05-31",
                 recursos="Mesa técnica con interventorías y Ministerio de Transporte",
                 indicador="100 % de los proyectos reportando con la clasificación única",
                 evidencia="Acto de adopción y reporte de aplicación",
                 estado="No iniciado"),
            dict(hallazgo="Ausencia de instructivo común y de plataforma única de captura de aforos.",
                 ref="C8 / C9",
                 accion="Diseñar el instructivo único de aforo y habilitar el módulo de cargue en ANIscopio.",
                 producto="Instructivo de aforo y módulo de cargue operativo",
                 resp="GIT Planeación — GIT TIC",
                 ini="2027-02-15", fin="2027-09-30",
                 recursos="Desarrollo de software; capacitación a interventorías",
                 indicador="100 % de las interventorías cargando por el módulo único",
                 evidencia="Manual publicado y registro de cargues",
                 estado="No iniciado"),
            dict(hallazgo="Inexistencia de base consolidada con validación y respaldo, con riesgo de pérdida de la serie histórica.",
                 ref="C11 / C12 / C13",
                 accion="Consolidar la base institucional de aforos con reglas de validación, control de versiones y respaldo.",
                 producto="Base única de aforos con diccionario y política de respaldo",
                 resp="Oficina de Tecnología — GIT Planeación",
                 ini="2027-06-01", fin="2027-12-15",
                 recursos="Infraestructura de almacenamiento; analista de datos",
                 indicador="Serie histórica consolidada y respaldada; cero pérdidas de datos por cierre de contrato",
                 evidencia="Modelo de datos, bitácora de respaldo y acta de entrega",
                 estado="No iniciado"),
            dict(hallazgo="No se realizan pruebas de exactitud de los equipos de conteo ni se reporta el error de medición.",
                 ref="AT6",
                 accion="Implementar un protocolo de verificación de exactitud de equipos con reporte periódico del error.",
                 producto="Protocolo de verificación y reporte trimestral de error de medición",
                 resp="GIT Planeación",
                 ini="2027-07-01", fin="2027-12-15",
                 recursos="Contratación de pruebas de calibración",
                 indicador="Error de conteo estimado y publicado para el 100 % de las estaciones automáticas",
                 evidencia="Informes de verificación por estación",
                 estado="No iniciado"),
        ]),

    # ------------------------------------------------------------------ RA-06
    dict(
        id="RA-06",
        nombre="Gestión predial: adquisición y liberación de predios para proyectos",
        dependencia="Subdirección de Gestión Predial",
        proceso="Gestión predial de proyectos de infraestructura",
        objetivo=("Registrar los predios requeridos, adquiridos y liberados para la ejecución de los proyectos, con su "
                  "estado jurídico y su localización, para garantizar la disponibilidad del suelo."),
        norma=("Ley 388 de 1997; Ley 1682 de 2013; Ley 1508 de 2012; Decreto 1077 de 2015; contratos de concesión"),
        unidad="Predio (unidad de reporte: predio por proyecto)",
        variables=("Número predial, matrícula inmobiliaria, área, ubicación (DIVIPOLA), propietario o poseedor, estado "
                   "del proceso (identificado, en negociación, adquirido, liberado), valor de indemnización, fecha de "
                   "entrega, afectación parcial o total, proyecto"),
        periodicidad="Eventual / por demanda",
        cobertura="Departamental",
        instrumento="Ficha predial, actas de negociación y de entrega; expediente predial",
        sistema="Sistema de información predial institucional; repositorio documental",
        uso_actual="No tiene uso estadístico",
        tema="Transporte — suelo y territorio",
        uso_potencial="Marco o directorio estadístico; Producción de estadística derivada; Completitud de variables",
        demanda_txt=("Seguimiento al avance predial de los proyectos (indicador crítico de cronograma); información "
                     "catastral y de ordenamiento territorial; análisis de impactos sociales y de reasentamiento"),
        responsable="Subdirector(a) de Gestión Predial",
        observaciones=("Certeza media: la gestión predial es una función misional documentada, pero la existencia de un "
                       "registro administrativo estructurado con variables homogéneas debe verificarse; puede tratarse "
                       "de expedientes por predio sin consolidación estadística."),
        condiciones=[1, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0, 0, 0],
        atributos=[3, 1, 1, 1, 1, 1, 1],
        just_calidad=("AT1: es el indicador que más frecuentemente explica el atraso de los proyectos. AT2: la "
                      "información es jurídicamente verificable pero no hay proceso estadístico. AT3: sin calendario "
                      "de consolidación ni fecha de corte. AT4: datos en expedientes físicos o digitales no "
                      "estructurados. AT5: la codificación predial y la DIVIPOLA no se aplican de forma homogénea. "
                      "AT6: sin reglas de validación, con valores de indemnización heterogéneos. AT7: cobertura del "
                      "universo de predios de los proyectos en ejecución, con atributos incompletos."),
        sc_potencial=88, sc_demanda=80, sc_factibilidad=65,
        just_prioridad=("Potencial alto por su capacidad de explicar el desempeño de los proyectos y de alimentar "
                        "análisis territoriales; factibilidad media porque exige articular expedientes dispersos y "
                        "superar la lógica documental del área. La brecha de calidad es la más amplia del inventario."),
        diag=dict(
            caracterizacion=("Registro de carácter jurídico-territorial que documenta la situación de cada predio "
                             "afectado por un proyecto: identificación catastral, propietario, estado del proceso de "
                             "adquisición y valores. Su unidad de observación es el predio por proyecto y su producción "
                             "es eventual, atada al avance de la gestión predial. La información reside en fichas y "
                             "actas del expediente, sin una base consolidada con fines estadísticos."),
            fortalezas=[
                "Fundamento normativo sólido y específico (Ley 1682 de 2013 y Decreto 1077 de 2015) que obliga a documentar cada predio.",
                "Información jurídicamente verificable a través de folios de matrícula y actas, con alta trazabilidad documental.",
                "Relevancia estratégica indiscutible: la gestión predial es un determinante reconocido del cronograma de los proyectos.",
                "Existencia de expediente por predio, que garantiza que el dato primario está registrado.",
            ],
            oportunidades=[
                "C3 y C10 — no hay diccionario de datos ni definición homogénea de estados del proceso predial. Causa: "
                "cada área o contrato usa su propia nomenclatura. Efecto: no es posible calcular un indicador único de "
                "avance predial comparable entre proyectos.",
                "C7 y C9 — ausencia de instrumento normalizado y de herramienta única: la información se captura en "
                "fichas y actas con estructura variable. Efecto: la consolidación exige trabajo manual y es propensa a error.",
                "C11 a C13 — no existe base única consolidada ni proceso de validación, control de versiones o respaldo "
                "estructurado. Causa: el expediente es la unidad de archivo, no la base de datos. Efecto: riesgo de "
                "pérdida de información y de inconsistencias entre proyectos.",
                "AT3 y AT5 — sin fecha de corte ni codificación territorial estandarizada, la información no es "
                "comparable en el tiempo ni agregable por departamento o municipio.",
                "AT7 — variables de área, afectación y valor de indemnización presentan vacíos que impiden estimar el "
                "costo predial unitario por kilómetro o por proyecto.",
            ],
            conclusion=("No apto para uso estadístico en su estado actual (IC 46,7). Su información es de interés "
                        "nacional y estratégico, por lo que se requiere un plan de fortalecimiento del registro: "
                        "migrar del expediente a una base de datos estructurada con estados normalizados."),
            recomendaciones=[
                "Definir un catálogo único de estados del proceso predial y un diccionario de datos con dominios cerrados.",
                "Migrar el expediente a una base de datos estructurada, con el número predial como llave y control de calidad.",
                "Adoptar DIVIPOLA y la codificación catastral como estándares obligatorios de localización.",
                "Definir cortes trimestrales con indicador de avance predial comparable entre proyectos.",
            ]),
        acciones=[
            dict(hallazgo="No existe catálogo único de estados del proceso predial, lo que impide un indicador comparable de avance.",
                 ref="C3 / C10",
                 accion="Definir el catálogo de estados prediales y el diccionario de datos con dominios cerrados.",
                 producto="Catálogo de estados y diccionario de datos aprobados",
                 resp="Subdirección de Gestión Predial",
                 ini="2027-01-20", fin="2027-06-30",
                 recursos="Equipo jurídico y técnico predial",
                 indicador="Indicador de avance predial calculable y comparable en el 100 % de proyectos",
                 evidencia="Documento aprobado y primer reporte comparativo",
                 estado="No iniciado"),
            dict(hallazgo="La información predial reside en expedientes y no en una base de datos consolidada.",
                 ref="C11 / AT4",
                 accion="Construir la base de datos predial institucional con el número predial como llave y reglas de validación.",
                 producto="Base de datos predial consolidada y validada",
                 resp="Subdirección de Gestión Predial — Oficina de Tecnología",
                 ini="2027-03-01", fin="2027-12-15",
                 recursos="Desarrollo o licenciamiento; digitalización de expedientes",
                 indicador="100 % de predios de proyectos vigentes registrados en la base",
                 evidencia="Reporte de cargue y acta de validación",
                 estado="No iniciado"),
            dict(hallazgo="Sin fecha de corte ni codificación territorial estandarizada, la información no es comparable en el tiempo ni agregable por territorio.",
                 ref="AT3 / AT5",
                 accion="Establecer cortes trimestrales y adoptar DIVIPOLA y codificación catastral como estándares obligatorios.",
                 producto="Calendario de cortes y guía de codificación territorial",
                 resp="Subdirección de Gestión Predial",
                 ini="2027-04-01", fin="2027-09-30",
                 recursos="Sin costo adicional",
                 indicador="Cuatro cortes anuales publicados con agregación departamental y municipal",
                 evidencia="Reportes trimestrales con desagregación territorial",
                 estado="No iniciado"),
        ]),

    # ------------------------------------------------------------------ RA-07
    dict(
        id="RA-07",
        nombre="Informes de interventoría y registro de supervisión contractual",
        dependencia="Subdirección de Planeación y Gestión — GIT de Supervisión",
        proceso="Supervisión e interventoría de contratos",
        objetivo=("Registrar los informes de interventoría y los actos de supervisión, como evidencia del cumplimiento "
                  "técnico, financiero y jurídico de los contratos."),
        norma=("Ley 80 de 1993; Ley 1150 de 2007; Ley 1474 de 2011; Decreto 1082 de 2015; contratos de interventoría"),
        unidad="Informe de interventoría (unidad de reporte: contrato-período)",
        variables=("Contrato, interventor, período, concepto de cumplimiento, avance físico y financiero, hallazgos, "
                   "observaciones, estado, recomendaciones"),
        periodicidad="Mensual",
        cobertura="Nacional",
        instrumento="Informes de interventoría en formatos propios de cada interventor",
        sistema="Repositorio documental institucional; SECOP II",
        uso_actual="No tiene uso estadístico",
        tema="Transporte — control y supervisión",
        uso_potencial="Contraste de información; Completitud de variables",
        demanda_txt=("Seguimiento al desempeño de los contratos; evaluaciones de gestión y de riesgo contractual; "
                     "insumos de control interno y de auditoría"),
        responsable="Coordinador(a) de Supervisión e Interventoría",
        observaciones=("Certeza media: el reporte de interventoría es obligatorio y verificable, pero su valor como "
                       "registro administrativo es bajo en su estado actual porque no existe estructura de datos; "
                       "predomina el documento narrativo."),
        condiciones=[1, 1, 1, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0],
        atributos=[2, 1, 1, 1, 1, 1, 1],
        just_calidad=("AT1: relevancia media, orientada al control más que a la producción estadística. AT2: la "
                      "información es de origen contractual pero heterogénea. AT3: periodicidad mensual declarada, sin "
                      "calendario institucional de consolidación. AT4: documentos en repositorio, sin datos "
                      "estructurados. AT5: conceptos de cumplimiento definidos por cada interventor. AT6: sin "
                      "validación ni verificación de consistencia entre informes. AT7: cobertura de contratos "
                      "vigentes con vacíos en contratos terminados."),
        sc_potencial=75, sc_demanda=70, sc_factibilidad=55,
        just_prioridad=("Potencial medio: aporta al control y al contraste, pero no es la fuente natural de una "
                        "estadística sectorial. Factibilidad baja por la dispersión de formatos de interventoría. "
                        "Se recomienda abordarlo como caso de 'mejora táctica' posterior."),
        diag=dict(
            caracterizacion=("Conjunto de informes narrativos mensuales elaborados por las interventorías, con "
                             "información de avance físico y financiero, hallazgos y recomendaciones por contrato. Su "
                             "unidad es el informe de contrato-período y su producción es mensual pero heterogénea. "
                             "Predomina el documento sobre el dato: no existe una estructura de variables que permita "
                             "explotación estadística directa."),
            fortalezas=[
                "Obligación contractual de reporte mensual, lo que asegura continuidad y cobertura del universo de contratos.",
                "Contiene información de avance físico y financiero que no existe en otros registros de la entidad.",
                "Trazabilidad documental completa: cada informe es verificable y auditable.",
                "Fuente natural de contraste para validar otros registros (tráfico, predial, contractual).",
            ],
            oportunidades=[
                "C7 y C10 — ausencia de formato normalizado y de diccionario: cada interventor define su estructura de "
                "informe. Efecto: extraer un dato agregado exige lectura manual y no es reproducible.",
                "C5 y C6 — sin marco conceptual ni clasificaciones, los conceptos de cumplimiento y de hallazgo no son "
                "comparables. Efecto: no es posible medir desempeño contractual con un indicador único.",
                "C11 a C13 — no hay base consolidada de variables extraídas de los informes, ni validación, ni control "
                "de versiones. Efecto: la información existe pero es inutilizable para análisis agregado.",
                "AT3 y AT7 — la periodicidad mensual no se materializa en un calendario institucional de consolidación, "
                "y los contratos terminados quedan fuera de la cobertura efectiva.",
            ],
            conclusion=("Requiere mejoras (IC 40,0). No es apto para uso estadístico y su prioridad es baja frente a "
                        "otros registros, pero contiene variables de ejecución que lo convierten en fuente de "
                        "contraste indispensable una vez normalizado."),
            recomendaciones=[
                "Diseñar un formato único de informe de interventoría con campos estructurados y catálogo de hallazgos.",
                "Extraer y almacenar las variables de avance físico y financiero en una tabla de seguimiento contractual.",
                "Integrar esta tabla al registro de contratos (RA-02) para habilitar indicadores de ejecución.",
            ]),
        acciones=[
            dict(hallazgo="Cada interventor define la estructura de su informe, lo que impide extraer datos agregados.",
                 ref="C7 / C10",
                 accion="Diseñar un formato único de informe de interventoría con campos estructurados y catálogo de hallazgos.",
                 producto="Formato único aprobado e incorporado en los contratos de interventoría",
                 resp="GIT de Supervisión",
                 ini="2027-04-01", fin="2027-10-31",
                 recursos="Mesa técnica con interventores; revisión jurídica",
                 indicador="100 % de informes recibidos en el formato único",
                 evidencia="Formato adoptado y muestra de informes conformes",
                 estado="No iniciado"),
            dict(hallazgo="La información de avance físico y financiero no se extrae a una tabla de seguimiento, por lo que no es explotable.",
                 ref="C11 / AT7",
                 accion="Construir la tabla de seguimiento contractual con las variables de ejecución extraídas de los informes.",
                 producto="Tabla de seguimiento contractual integrada al registro de contratos",
                 resp="GIT de Supervisión — GIT Planeación",
                 ini="2027-07-01", fin="2027-12-15",
                 recursos="Analista de datos",
                 indicador="Indicador de ejecución disponible para el 100 % de contratos vigentes",
                 evidencia="Tabla publicada y reporte trimestral de ejecución",
                 estado="No iniciado"),
        ]),

    # ------------------------------------------------------------------ RA-08
    dict(
        id="RA-08",
        nombre="Banco de proyectos de infraestructura y proyectos en estructuración",
        dependencia="Subdirección de Estructuración",
        proceso="Estructuración de proyectos y planeación de la inversión",
        objetivo=("Registrar los proyectos de infraestructura en estudio, estructuración y licitación, con su estado, "
                  "alcance, costo estimado y fuente de financiación, para la planeación del programa."),
        norma=("Ley 1508 de 2012; Decreto 1082 de 2015; Decreto 4165 de 2011; CONPES de APP"),
        unidad="Proyecto de infraestructura (unidad de reporte: proyecto)",
        variables=("Código del proyecto, nombre, modo, alcance (kilómetros, capacidad), departamentos y municipios, "
                   "estado (perfil, prefactibilidad, factibilidad, estructuración, licitación, adjudicado), costo "
                   "estimado, fuente de financiación, estudios disponibles, fecha estimada de adjudicación"),
        periodicidad="Mensual",
        cobertura="Nacional",
        instrumento="Ficha de proyecto y reporte de avance de estructuración",
        sistema="ANIscopio; banco de proyectos institucional; sistema de seguimiento de la inversión",
        uso_actual="Seguimiento de política pública",
        tema="Transporte — planeación de la inversión",
        uso_potencial="Marco o directorio estadístico; Producción de estadística derivada; Completitud de variables",
        demanda_txt=("Seguimiento al plan de inversión y a la meta de proyectos estructurados; reportes al DNP y al "
                     "Ministerio de Transporte; informes de gestión y rendición de cuentas; análisis de la cartera de APP"),
        responsable="Subdirector(a) de Estructuración",
        observaciones=("Certeza media-alta: existe banco de proyectos y seguimiento de estructuración; la "
                       "normalización de estados y la homologación con el banco nacional de proyectos deben verificarse."),
        condiciones=[1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 0],
        atributos=[3, 2, 2, 1, 2, 1, 1],
        just_calidad=("AT1: alta relevancia para la planeación y el seguimiento de metas de gobierno. AT2: información "
                      "de gestión verificable, sin proceso estadístico formal. AT3: reporte mensual de avance, sin "
                      "fecha de corte publicada. AT4: disponible internamente, sin metadatos públicos. AT5: los estados "
                      "del proyecto no están normalizados frente al banco nacional. AT6: costos estimados sin reglas de "
                      "validación ni control de versiones. AT7: cobertura del universo de proyectos en estructuración, "
                      "con vacíos en proyectos en perfil."),
        sc_potencial=85, sc_demanda=80, sc_factibilidad=75,
        just_prioridad=("Potencial alto para medir la cartera de infraestructura y su madurez; factibilidad alta porque "
                        "existe un banco de proyectos digitalizado. Su mejora es de normalización de estados y de "
                        "clasificaciones, con esfuerzo acotado."),
        diag=dict(
            caracterizacion=("Registro de planeación que documenta el ciclo de vida de cada proyecto, desde el perfil "
                             "hasta la adjudicación, con su alcance, costo estimado y fuente de financiación. Su unidad "
                             "es el proyecto y su producción es mensual. Se soporta en el banco de proyectos "
                             "institucional y en ANIscopio, con normalización parcial de estados."),
            fortalezas=[
                "Cobertura del universo de proyectos en estructuración, condición básica para un marco estadístico.",
                "Producción mensual con seguimiento de avance, lo que aporta oportunidad.",
                "Existencia de marco conceptual parcial (categorías del ciclo de proyecto) y de soporte tecnológico.",
                "Alta pertinencia para el seguimiento de metas de gobierno y de la inversión comprometida.",
            ],
            oportunidades=[
                "C6 y AT5 — los estados del proyecto no están homologados con el banco nacional de proyectos ni con las "
                "categorías de la Ley 1508 de 2012. Causa: nomenclatura de gestión interna. Efecto: no es posible "
                "consolidar la cartera de infraestructura con el nivel nacional.",
                "C8 y C10 — sin instructivo de diligenciamiento ni diccionario, la ficha de proyecto se llena con "
                "criterios variables. Efecto: costos y alcances no comparables entre proyectos.",
                "AT6 — los costos estimados no tienen reglas de validación ni control de versiones, por lo que un "
                "cambio de supuesto no es trazable. Efecto: las cifras de inversión esperada no son reproducibles.",
                "AT4 — ausencia de publicación de metadatos sobre la metodología de estimación de costos y de estados.",
            ],
            conclusion=("Requiere mejoras (IC 61,7). Registro con buen nivel de estructura y alta pertinencia, cuya "
                        "limitación es de homologación de clasificaciones y de trazabilidad de las estimaciones. Con "
                        "ajustes acotados puede alcanzar el umbral de aptitud."),
            recomendaciones=[
                "Homologar los estados del proyecto con el banco nacional de proyectos y con las categorías de la Ley 1508 de 2012.",
                "Documentar el instructivo de diligenciamiento y el diccionario de datos de la ficha de proyecto.",
                "Implementar control de versiones de costos y alcances con registro de supuestos.",
                "Publicar la nota metodológica de estimación de costos y de estados del proyecto.",
            ]),
        acciones=[
            dict(hallazgo="Los estados del proyecto no están homologados con el banco nacional de proyectos ni con las categorías legales.",
                 ref="C6 / AT5",
                 accion="Homologar los estados del proyecto con el banco nacional de proyectos y con las categorías de la Ley 1508 de 2012.",
                 producto="Tabla de equivalencia de estados adoptada",
                 resp="Subdirección de Estructuración",
                 ini="2027-02-01", fin="2027-06-30",
                 recursos="Coordinación con DNP",
                 indicador="Cartera consolidable con el nivel nacional en el 100 % de proyectos",
                 evidencia="Tabla de homologación y primer reporte consolidado",
                 estado="No iniciado"),
            dict(hallazgo="Sin control de versiones de costos y alcances, las cifras de inversión esperada no son reproducibles.",
                 ref="AT6 / C10",
                 accion="Documentar el instructivo y el diccionario de datos e implementar control de versiones de costos y alcances.",
                 producto="Diccionario de datos y bitácora de versiones de la ficha de proyecto",
                 resp="Subdirección de Estructuración",
                 ini="2027-04-01", fin="2027-10-31",
                 recursos="Analista de planeación",
                 indicador="100 % de cambios de costo con supuesto, fecha y responsable registrados",
                 evidencia="Bitácora de versiones y nota metodológica publicada",
                 estado="No iniciado"),
        ]),

    # ------------------------------------------------------------------ RA-09
    dict(
        id="RA-09",
        nombre="Siniestralidad vial en corredores concesionados",
        dependencia="Subdirección de Planeación y Gestión — GIT de Seguridad Vial",
        proceso="Seguimiento a la seguridad vial de los corredores concesionados",
        objetivo=("Registrar los siniestros viales ocurridos en los corredores concesionados, con sus características y "
                  "consecuencias, para el seguimiento de la política de seguridad vial y de las obligaciones "
                  "contractuales asociadas."),
        norma=("Ley 1503 de 2011; Ley 1702 de 2013; Ley 2050 de 2020; contratos de concesión (programas de seguridad "
               "vial); Plan Nacional de Seguridad Vial"),
        unidad="Siniestro vial (unidad de reporte: evento con víctimas)",
        variables=("Fecha y hora, ubicación (coordenadas y DIVIPOLA), corredor y kilómetro, tipo de siniestro, tipo de "
                   "vehículo, número de fallecidos, lesionados y heridos, condiciones de la vía, causa probable, "
                   "actor vial, grupo etario y sexo de las víctimas"),
        periodicidad="Mensual",
        cobertura="Nacional",
        instrumento="Reporte de siniestros de la interventoría y de los organismos de tránsito; cruce con fuentes del sector",
        sistema="ANIscopio; bases de la Agencia Nacional de Seguridad Vial y del Instituto Nacional de Medicina Legal",
        uso_actual="No tiene uso estadístico",
        tema="Transporte — seguridad vial y salud pública",
        uso_potencial="Producción de estadística derivada; Contraste de información; Completitud de variables",
        demanda_txt=("ODS 3.6 y 11.2; Plan Nacional de Seguridad Vial; seguimiento a las obligaciones contractuales de "
                     "seguridad vial; informes al Congreso y a la ciudadanía; articulación con la ANSV"),
        responsable="Coordinador(a) de Seguridad Vial",
        observaciones=("Certeza media: existen reportes de siniestralidad por obligación contractual y programas de "
                       "seguridad vial, pero la consolidación como registro administrativo con variables homogéneas "
                       "debe confirmarse. Su valor potencial es el más alto del inventario por su vínculo con ODS."),
        condiciones=[1, 1, 1, 1, 0, 1, 1, 0, 1, 0, 1, 0, 0],
        atributos=[3, 1, 1, 1, 1, 1, 0],
        just_calidad=("AT1: altísima relevancia por su vínculo directo con ODS 3.6 y con la política de seguridad vial. "
                      "AT2: la fuente es fragmentada y de calidad desigual entre corredores. AT3: sin calendario de "
                      "consolidación; los reportes dependen de la interventoría. AT4: sin publicación ni metadatos. "
                      "AT5: la definición de siniestro y de víctima no es homogénea entre fuentes (tránsito, "
                      "interventoría, Medicina Legal). AT6: sin reglas de validación ni control de subregistro. "
                      "AT7: cobertura incompleta de siniestros sin víctimas y de eventos no reportados a la autoridad."),
        sc_potencial=95, sc_demanda=92, sc_factibilidad=55,
        just_prioridad=("Máximo potencial por su conexión con compromisos internacionales y política de gobierno, con "
                        "brecha de calidad severa. Su factibilidad es media-baja porque depende de fuentes externas "
                        "(tránsito, Medicina Legal), lo que lo convierte en un proyecto estratégico que exige gestión "
                        "interinstitucional."),
        diag=dict(
            caracterizacion=("Registro de eventos de siniestralidad vial en los corredores concesionados, alimentado "
                             "por reportes de interventoría y por información de organismos de tránsito. Su unidad es "
                             "el siniestro con víctimas y su producción es mensual pero heterogénea. La definición de "
                             "siniestro y de víctima no está armonizada con las fuentes del sector, lo que compromete "
                             "la comparabilidad."),
            fortalezas=[
                "Fundamento normativo claro y vigente (Ley 1503 de 2011, Ley 2050 de 2020 y programas contractuales de seguridad vial).",
                "Pertinencia máxima: responde directamente a los ODS 3.6 y 11.2 y al Plan Nacional de Seguridad Vial.",
                "Existencia de reporte contractual que asegura generación continua del dato básico.",
                "Potencial de contraste con las fuentes de la Agencia Nacional de Seguridad Vial y de Medicina Legal, "
                "lo que permitiría validación cruzada.",
            ],
            oportunidades=[
                "C5 y AT5 — no hay marco conceptual armonizado: siniestro, víctima y lesionado se definen de forma "
                "distinta entre la interventoría, los organismos de tránsito y el sector salud. Causa: ausencia de "
                "definiciones adoptadas formalmente. Efecto: las cifras no son comparables y no pueden reportarse "
                "como oficiales.",
                "C6 — no se usan clasificaciones estándar de accidentalidad ni la CIE-10 para lesiones. Efecto: "
                "imposibilidad de cruzar con las estadísticas nacionales de salud y de tránsito.",
                "AT6 y AT7 — no existen reglas de validación ni control de subregistro. Causa: dependencia de reporte "
                "de terceros. Efecto: la cobertura real es desconocida y el indicador puede subestimar la siniestralidad.",
                "C11 a C13 — sin base única consolidada, validación ni respaldo: la serie depende de los reportes y no "
                "está asegurada su conservación.",
                "AT3 y AT4 — sin calendario ni publicación: la información no llega oportunamente a los usuarios ni "
                "es accesible para investigación.",
            ],
            conclusion=("No apto para uso estadístico en su estado actual (IC 43,3). Es, sin embargo, el registro de mayor "
                        "valor público del inventario por su relación con la vida y la salud de los usuarios de la vía. "
                        "Requiere un proyecto estratégico de fortalecimiento con componente interinstitucional."),
            recomendaciones=[
                "Adoptar formalmente las definiciones de siniestro, víctima y lesionado del sector y la clasificación CIE-10 para lesiones.",
                "Establecer convenio de intercambio con la ANSV, los organismos de tránsito y Medicina Legal para "
                "validación cruzada y control de subregistro.",
                "Consolidar una base única georreferenciada por kilómetro del corredor, con reglas de validación.",
                "Publicar un tablero periódico de siniestralidad por corredor, con nota metodológica y advertencia de cobertura.",
            ]),
        acciones=[
            dict(hallazgo="Definiciones de siniestro y de víctima no armonizadas entre interventoría, tránsito y sector salud.",
                 ref="C5 / AT5",
                 accion="Adoptar formalmente las definiciones del sector y la clasificación CIE-10 para lesiones.",
                 producto="Documento de definiciones adoptado y aplicado en los reportes",
                 resp="GIT de Seguridad Vial",
                 ini="2027-01-15", fin="2027-06-30",
                 recursos="Mesa técnica con ANSV y Ministerio de Transporte",
                 indicador="100 % de reportes con definiciones homologadas",
                 evidencia="Documento aprobado y muestra de reportes conformes",
                 estado="No iniciado"),
            dict(hallazgo="No existe intercambio formal con ANSV, organismos de tránsito y Medicina Legal, lo que impide controlar el subregistro.",
                 ref="AT6 / AT7",
                 accion="Suscribir convenio de intercambio de información y ejecutar cruce anual de registros.",
                 producto="Convenio suscrito y reporte de cruce con tasa de coincidencia",
                 resp="GIT de Seguridad Vial — Oficina Jurídica",
                 ini="2027-02-01", fin="2027-09-30",
                 recursos="Gestión jurídica y técnica interinstitucional",
                 indicador="Tasa de coincidencia entre fuentes ≥ 90 % y subregistro estimado y publicado",
                 evidencia="Convenio y reporte de cruce de registros",
                 estado="No iniciado"),
            dict(hallazgo="No existe base única georreferenciada ni reglas de validación de siniestros.",
                 ref="C6 / C11 / C12",
                 accion="Consolidar base única georreferenciada por kilómetro de corredor con reglas de validación.",
                 producto="Base de siniestralidad consolidada y georreferenciada",
                 resp="GIT de Seguridad Vial — GIT TIC",
                 ini="2027-04-01", fin="2027-12-15",
                 recursos="Desarrollo en ANIscopio; analista SIG",
                 indicador="100 % de siniestros con coordenada y kilómetro validados",
                 evidencia="Base y reporte de validación geográfica",
                 estado="No iniciado"),
        ]),

    # ------------------------------------------------------------------ RA-10
    dict(
        id="RA-10",
        nombre="Inventario de activos de infraestructura concesionada (red, puentes, túneles)",
        dependencia="Subdirección de Planeación y Gestión — GIT Técnico",
        proceso="Gestión de activos y seguimiento de la infraestructura",
        objetivo=("Registrar los activos de infraestructura entregados y en operación —calzadas, puentes, túneles, "
                  "señalización e iluminación—, para la gestión del ciclo de vida y la reversión de los proyectos."),
        norma=("Ley 105 de 1993; Ley 1508 de 2012; contratos de concesión (inventario y reversión de activos); "
               "Decreto 4165 de 2011"),
        unidad="Activo de infraestructura (unidad de reporte: activo por corredor)",
        variables=("Código de activo, tipo (calzada, puente, túnel, señalización, iluminación), corredor, kilometraje, "
                   "longitud, año de construcción, estado de conservación, fecha de recibo, condición de reversión"),
        periodicidad="Anual",
        cobertura="Nacional",
        instrumento="Inventario técnico y actas de recibo de obra",
        sistema="ANIscopio (componente SIG); repositorio de actas",
        uso_actual="No tiene uso estadístico",
        tema="Transporte — infraestructura y activos",
        uso_potencial="Marco o directorio estadístico; Producción de estadística derivada",
        demanda_txt=("Formación bruta de capital fijo; medición de la red vial concesionada por tipo de activo; "
                     "planeación de mantenimiento y de inversión; informes de rendición de cuentas"),
        responsable="GIT Técnico — Subdirección de Planeación y Gestión",
        observaciones=("Certeza baja-media: la existencia de inventarios técnicos y actas de recibo es segura, pero su "
                       "consolidación como registro administrativo único debe verificarse; puede estar fragmentado "
                       "por contrato y por acta."),
        condiciones=[1, 1, 1, 1, 0, 1, 0, 0, 1, 0, 1, 0, 0],
        atributos=[2, 1, 1, 1, 1, 1, 1],
        just_calidad=("AT1: relevancia alta para medir stock de capital y para la planeación del mantenimiento. "
                      "AT2: información dispersa en actas y contratos, con calidad desigual. AT3: periodicidad anual "
                      "declarada, sin calendario. AT4: no hay acceso estructurado ni metadatos. AT5: la tipología de "
                      "activos no está normalizada. AT6: sin reglas de validación ni verificación física sistemática. "
                      "AT7: cobertura parcial, concentrada en proyectos con actas de recibo recientes."),
        sc_potencial=80, sc_demanda=70, sc_factibilidad=60,
        just_prioridad=("Potencial alto para medir acervo de infraestructura y su estado; factibilidad media por la "
                        "fragmentación documental. Su mejora habilita la medición de inversión realizada y la "
                        "proyección de costos de mantenimiento."),
        diag=dict(
            caracterizacion=("Registro de activos físicos de los corredores concesionados, documentado en inventarios "
                             "técnicos y actas de recibo de obra. Su unidad es el activo por corredor y su producción es "
                             "anual o eventual, atada al recibo de obra y a la reversión. La información se encuentra "
                             "fragmentada por contrato y no existe una tipología única de activos."),
            fortalezas=[
                "Fundamento normativo y contractual claro: la obligación de inventario y reversión está en los contratos.",
                "Cobertura de los activos recibidos mediante acta, con respaldo documental verificable.",
                "Alta pertinencia para la gestión del ciclo de vida y para la medición de la inversión realizada.",
                "Soporte tecnológico disponible (componente SIG de ANIscopio) para la georreferenciación de activos.",
            ],
            oportunidades=[
                "C3 y C6 — no existe tipología única de activos ni clasificación normalizada. Causa: cada contrato define "
                "sus ítems de inventario. Efecto: no es posible agregar la red por tipo de activo ni comparar entre corredores.",
                "C10 y C11 — sin diccionario de datos ni base única consolidada: la información vive en actas y "
                "expedientes. Efecto: el cálculo del stock de capital exige trabajo manual y no es reproducible.",
                "C12 y C13 — sin proceso de validación ni estrategia de conservación: el inventario no se actualiza "
                "sistemáticamente. Efecto: el dato envejece y pierde utilidad para mantenimiento.",
                "AT7 — cobertura parcial: no todos los activos en operación están inventariados con el mismo nivel de detalle.",
            ],
            conclusion=("Requiere mejoras (IC 40,0). Registro con alto valor para la medición del acervo de capital, pero "
                        "sin estructura de datos que lo haga explotable. Se recomienda abordarlo después de los registros "
                        "de mayor prioridad, aprovechando su componente SIG."),
            recomendaciones=[
                "Definir una tipología única de activos homologada con los ítems contractuales y con estándares técnicos.",
                "Consolidar una base única georreferenciada de activos con el código de activo como llave.",
                "Establecer un protocolo de actualización anual con verificación física muestral.",
                "Vincular el inventario con la información de inversión y de mantenimiento para calcular costo por activo.",
            ]),
        acciones=[
            dict(hallazgo="No existe tipología única de activos ni clasificación normalizada entre contratos.",
                 ref="C3 / C6",
                 accion="Definir la tipología única de activos homologada con los ítems contractuales y estándares técnicos.",
                 producto="Catálogo de activos adoptado",
                 resp="GIT Técnico",
                 ini="2027-03-01", fin="2027-08-31",
                 recursos="Mesa técnica con interventorías",
                 indicador="100 % de los contratos reportando con el catálogo único",
                 evidencia="Catálogo aprobado y reporte de aplicación",
                 estado="No iniciado"),
            dict(hallazgo="La información de activos vive en actas y expedientes, sin base consolidada ni actualización sistemática.",
                 ref="C11 / C12",
                 accion="Consolidar la base georreferenciada de activos con protocolo de actualización anual.",
                 producto="Base de activos consolidada con protocolo de actualización",
                 resp="GIT Técnico — GIT TIC",
                 ini="2027-06-01", fin="2027-12-15",
                 recursos="Analista SIG; digitalización de actas",
                 indicador="100 % de activos en operación registrados y verificados",
                 evidencia="Base, protocolo y acta de verificación física muestral",
                 estado="No iniciado"),
        ]),

    # ------------------------------------------------------------------ RA-11
    dict(
        id="RA-11",
        nombre="Mano de obra local y retornos socioeconómicos de los proyectos",
        dependencia="Subdirección de Planeación y Gestión — GIT Social",
        proceso="Gestión social y relacionamiento territorial",
        objetivo=("Registrar el empleo generado por los proyectos y los programas de vinculación de mano de obra local, "
                  "para el seguimiento de los compromisos sociales y de los retornos territoriales."),
        norma=("Ley 1508 de 2012; Ley 1682 de 2013; contratos de concesión (compromisos sociales); CONPES de empleo"),
        unidad="Trabajador vinculado a un proyecto (unidad de reporte: vinculación laboral)",
        variables=("Proyecto, contratista, municipio de residencia, sexo, edad, nivel educativo, ocupación (CIUO), "
                   "tipo de contrato, fecha de vinculación y desvinculación, salario, condición de mano de obra local"),
        periodicidad="Trimestral",
        cobertura="Distrital / municipal",
        instrumento="Reporte de vinculación laboral del contratista y de la interventoría",
        sistema="Repositorio documental; no se identifica sistema único de registro",
        uso_actual="No tiene uso estadístico",
        tema="Transporte — empleo e impacto social",
        uso_potencial="Producción de estadística derivada; Contraste de información",
        demanda_txt=("Seguimiento a los compromisos sociales de los contratos; indicadores de empleo local y de género "
                     "(ODS 8.5); informes de rendición de cuentas; demandas de las comunidades y de las veedurías"),
        responsable="Coordinador(a) del GIT Social",
        observaciones=("Certeza baja-media: existe obligación contractual de reporte social y programas de mano de obra "
                       "local, pero no se identifica un registro administrativo estructurado; el nivel de evidencia "
                       "pública es limitado y debe verificarse con el área social."),
        condiciones=[1, 1, 1, 1, 0, 0, 1, 0, 1, 0, 0, 0, 0],
        atributos=[2, 1, 1, 1, 1, 1, 0],
        just_calidad=("AT1: relevancia alta para la política social y de empleo, con vínculo a ODS 8.5. AT2: la fuente "
                      "es el reporte del contratista, sin verificación independiente. AT3: sin calendario consolidado. "
                      "AT4: sin acceso estructurado. AT5: las variables de ocupación y de localidad no usan "
                      "clasificaciones estándar. AT6: sin reglas de validación ni cruce con seguridad social. AT7: "
                      "cobertura parcial, concentrada en proyectos con mayor visibilidad social."),
        sc_potencial=78, sc_demanda=72, sc_factibilidad=50,
        just_prioridad=("Potencial relevante por su dimensión social y de género; factibilidad baja porque exige "
                        "articulación con contratistas y con el sistema de seguridad social. Se ubica en la franja de "
                        "mejora táctica."),
        diag=dict(
            caracterizacion=("Registro de vinculación laboral asociada a la ejecución de los proyectos, alimentado por "
                             "reportes de contratistas y verificados por la interventoría. Su unidad es el trabajador "
                             "vinculado y su producción es trimestral en el mejor de los casos. No se identifica un "
                             "sistema único ni clasificaciones estándar de ocupación, lo que limita su explotación."),
            fortalezas=[
                "Existencia de compromisos sociales contractuales que obligan al reporte de mano de obra local.",
                "Alta pertinencia para políticas de empleo, de género y de desarrollo territorial (ODS 8.5).",
                "Potencial de cruce con el sistema de seguridad social para validar la veracidad de las vinculaciones.",
                "Cobertura de los proyectos con mayor exigencia social, que son los de mayor visibilidad pública.",
            ],
            oportunidades=[
                "C6 — no se usan clasificaciones estándar de ocupación (CIUO-08), actividad (CIIU) ni educación "
                "(CINE-2011). Causa: formatos contractuales propios. Efecto: no es comparable con las estadísticas "
                "nacionales de empleo.",
                "C5 y C10 — sin marco conceptual ni diccionario, variables como 'mano de obra local' se definen por "
                "municipio de residencia o por área de influencia según el contrato. Efecto: el indicador de "
                "localidad no es comparable entre proyectos.",
                "C8 y C9 — ausencia de instructivo y de herramienta única de captura: el reporte se hace en formatos "
                "de contratista. Efecto: consolidación manual y alto riesgo de error.",
                "AT6 y AT7 — sin validación ni cruce con seguridad social, no es posible estimar el subregistro ni la "
                "veracidad de la vinculación declarada.",
            ],
            conclusion=("Requiere mejoras (IC 36,7). No apto para uso estadístico. Su valor es fundamentalmente "
                        "cualitativo en el estado actual; para convertirlo en fuente estadística se requiere "
                        "normalización de variables y verificación externa."),
            recomendaciones=[
                "Adoptar CIUO-08, CINE-2011 y la clasificación de sexo y edad del DANE en el reporte de vinculación.",
                "Definir operativamente 'mano de obra local' y documentarlo en el instructivo de reporte.",
                "Implementar cruce de verificación con el sistema de seguridad social (planilla integrada).",
                "Establecer un formato único de reporte trimestral con reglas de validación.",
            ]),
        acciones=[
            dict(hallazgo="No se usan clasificaciones estándar de ocupación, educación ni sexo y edad del DANE.",
                 ref="C6",
                 accion="Adoptar CIUO-08, CINE-2011 y las clasificaciones de sexo y edad del DANE en el reporte de vinculación.",
                 producto="Formato de reporte con clasificaciones estándar adoptado",
                 resp="GIT Social",
                 ini="2027-03-01", fin="2027-08-31",
                 recursos="Asistencia técnica metodológica",
                 indicador="100 % de reportes con variables clasificadas según estándar",
                 evidencia="Formato aprobado y muestra de reportes",
                 estado="No iniciado"),
            dict(hallazgo="El reporte de vinculación no se verifica contra el sistema de seguridad social, lo que impide conocer su veracidad.",
                 ref="AT6 / AT7",
                 accion="Implementar cruce de verificación con la planilla integrada de liquidación de aportes.",
                 producto="Procedimiento de cruce y reporte de tasa de coincidencia",
                 resp="GIT Social — Subdirección de Planeación",
                 ini="2027-06-01", fin="2027-12-15",
                 recursos="Acceso a datos de PILA; analista",
                 indicador="Tasa de coincidencia de vinculaciones ≥ 90 %",
                 evidencia="Reporte de cruce trimestral",
                 estado="No iniciado"),
        ]),

    # ------------------------------------------------------------------ RA-12
    dict(
        id="RA-12",
        nombre="Garantías, pólizas y compromisos contractuales",
        dependencia="Secretaría General — Gestión Contractual",
        proceso="Administración de garantías y riesgos contractuales",
        objetivo=("Registrar las garantías y pólizas constituidas por los contratistas y su vigencia, para la protección "
                  "del patrimonio público y la gestión del riesgo contractual."),
        norma=("Ley 80 de 1993; Ley 1150 de 2007; Decreto 1082 de 2015; contratos y sus modificaciones"),
        unidad="Garantía o póliza (unidad de reporte: amparo por contrato)",
        variables=("Contrato, contratista, aseguradora, número de póliza, tipo de amparo, valor asegurado, vigencia, "
                   "estado, siniestros reportados"),
        periodicidad="Mensual",
        cobertura="Nacional",
        instrumento="Registro de garantías y reporte de la aseguradora",
        sistema="Sistema de gestión contractual; repositorio documental",
        uso_actual="Seguimiento de política pública",
        tema="Transporte — gestión del riesgo contractual",
        uso_potencial="Contraste de información",
        demanda_txt=("Control interno y auditoría; gestión de riesgos institucionales; informes a la Contraloría; "
                     "análisis de capacidad del mercado asegurador"),
        responsable="Coordinador(a) de Gestión Contractual",
        observaciones=("Certeza media: el registro de garantías existe por exigencia legal y contractual; su valor "
                       "estadístico es bajo y su interés es fundamentalmente de control."),
        condiciones=[1, 1, 1, 1, 1, 1, 1, 0, 1, 0, 1, 0, 0],
        atributos=[2, 2, 2, 1, 1, 1, 1],
        just_calidad=("AT1: relevancia baja para fines estadísticos; alta para control. AT2: información verificable "
                      "contra pólizas y contratos. AT3: actualización mensual alineada con la gestión contractual. "
                      "AT4: acceso interno, sin metadatos. AT5: la tipología de amparos no está normalizada. AT6: sin "
                      "reglas de validación de vigencias ni alertas. AT7: cobertura de contratos vigentes con vacíos "
                      "en contratos liquidados."),
        sc_potencial=55, sc_demanda=60, sc_factibilidad=70,
        just_prioridad=("Potencial bajo para uso estadístico: su interés es de control administrativo. Factibilidad "
                        "alta por tratarse de un conjunto pequeño y digitalizado. Se mantiene en seguimiento sin "
                        "inversión específica."),
        diag=dict(
            caracterizacion=("Registro de amparos contractuales con identificación de aseguradora, tipo de amparo, "
                             "valor y vigencia. Su unidad es la garantía por contrato y su producción es mensual. "
                             "Se soporta en el sistema de gestión contractual y en el repositorio documental, con "
                             "tipología de amparos no normalizada."),
            fortalezas=[
                "Fundamento normativo y contractual explícito que obliga a la constitución y registro de garantías.",
                "Información verificable contra la póliza física y el contrato, con bajo riesgo de error material.",
                "Actualización mensual alineada con el ciclo de gestión contractual.",
                "Bajo volumen y alta digitalización, lo que facilita cualquier intervención de mejora.",
            ],
            oportunidades=[
                "C6 y C10 — la tipología de amparos no está normalizada ni documentada en un diccionario. Efecto: no es "
                "posible analizar la estructura de riesgo por tipo de amparo.",
                "C12 y C13 — no se identifican reglas de validación de vigencias ni alertas tempranas de vencimiento. "
                "Efecto: el control depende de revisión manual y existe riesgo de amparo vencido no detectado.",
                "AT5 — la ausencia de catálogo impide comparar la estructura de garantías entre proyectos o vigencias.",
                "AT4 — sin metadatos ni publicación, el registro no aporta a la transparencia ni al análisis externo.",
            ],
            conclusion=("Requiere mejoras (IC 50,0). No es un registro con potencial estadístico relevante; su mejora "
                        "se justifica por razones de control del riesgo y no de producción estadística. Se clasifica "
                        "en prioridad 3."),
            recomendaciones=[
                "Normalizar la tipología de amparos con un catálogo único y un diccionario de datos.",
                "Implementar alertas automáticas de vencimiento y reglas de validación de vigencia.",
                "Publicar el estado agregado de garantías como ejercicio de transparencia contractual.",
            ]),
        acciones=[
            dict(hallazgo="La tipología de amparos no está normalizada ni documentada en un diccionario de datos.",
                 ref="C6 / C10",
                 accion="Diseñar el catálogo único de amparos y el diccionario de datos del registro.",
                 producto="Catálogo de amparos y diccionario aprobados",
                 resp="Secretaría General — Gestión Contractual",
                 ini="2027-05-01", fin="2027-10-31",
                 recursos="Equipo contractual",
                 indicador="100 % de garantías clasificadas con el catálogo único",
                 evidencia="Catálogo aprobado y reporte de clasificación",
                 estado="No iniciado"),
            dict(hallazgo="No existen reglas de validación de vigencias ni alertas tempranas de vencimiento.",
                 ref="C12",
                 accion="Implementar validación automática de vigencias y alertas tempranas de vencimiento.",
                 producto="Módulo de alertas y reporte de amparos por vencer",
                 resp="Secretaría General — Oficina de Tecnología",
                 ini="2027-07-01", fin="2027-12-15",
                 recursos="Desarrollo en el sistema contractual",
                 indicador="Cero amparos vencidos sin gestión registrada",
                 evidencia="Reporte mensual de alertas y actas de gestión",
                 estado="No iniciado"),
        ]),
]
