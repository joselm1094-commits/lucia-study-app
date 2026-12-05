# Integridad, presupuesto y ejecución valen un 2,7 % del PIB

**Respuesta corta.** A 5 de diciembre de 2026, lo que más favorecería a España frente al resto del mundo no es un cambio de régimen ni una apuesta fiscal grande. Es un paquete de reformas de **aplicación** que mantiene la monarquía parlamentaria y la proporcionalidad y les añade cinco piezas: integridad blindada, contratación abierta, presupuestos plurianuales aprobados a tiempo, más capacidad de ejecución y deliberación ciudadana con obligación de respuesta. Con elasticidades conservadoras, cerrar la mitad de la brecha institucional con Alemania elevaría el PIB a largo plazo un **2,1 % / 2,7 % / 4,1 % (bajo/central/alto), unos 35.000 / 45.000 / 70.000 M€ al año** a PIB de 2025 [cálculo]. Las medidas antifraude y de contratación aportarían además **4.600 / 11.600 / 27.400 M€ anuales** al saldo público [cálculo]. Ninguna de las dos cifras puede sumarse sin descontar solapamientos. La restricción que manda es la fiscal: **a políticas constantes no hay margen**, antes de gastar o rebajar impuestos falta un ajuste de 10.000-15.000 M€, y solo después de hacerlo aparecen **8.000-11.000 M€ anuales** de margen [cálculo]. La aritmética del 29-N encaja con este diagnóstico. PP+UPN+Vox (186 escaños) pueden aprobar en 2027 casi todo el paquete, porque basta ley ordinaria u orgánica. Les faltan 24 diputados para los 3/5 (210), así que todo lo que toca la Constitución, el TC o los vocales juristas del CGPJ exige pactar con un PSOE que estará dirigido por una gestora hasta marzo o septiembre de 2027. La evidencia causal cubre pocas piezas: auditorías aleatorias, competencia en licitaciones, factura electrónica y justicia civil a escala provincial. Casi todo lo demás es correlacional, y el paquete como conjunto no se ha evaluado en ningún país. Este informe evalúa diseños, no partidos, y no recomienda votar a nadie.

**Convenciones.** **[citado]** indica un dato con fuente enlazada, a menudo secundaria (prensa o resumen de buscador cuando así se indica). **[cálculo]** es la salida de los scripts de los investigadores, que reejecuté con `python3 -I` y cuyos resultados coinciden con las notas. **[inferencia]** es un juicio propio a partir de datos citados. **[supuesto]** marca un parámetro elegido por los investigadores sin fuente publicada. El PIB nominal de 2025 es de **1.690.012 M€** ([Eurostat](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nama_10_gdp?geo=ES&unit=CP_MEUR&na_item=B1GQ&sinceTimePeriod=2019)) y sirve de base salvo que se diga otra cosa. El escrutinio general del 29-N no ha terminado (las juntas tienen hasta el 7 de diciembre), y las cifras de escaños son las publicadas tras el voto CERA.

## España decide mal por falta de consenso, no por falta de capacidad

El hallazgo que reordena la agenda es que **España no está mal en la norma escrita, sino en la aplicación, la fragmentación autonómica y la percepción**. En el indicador de regulación de producto de la OCDE (PMR 2023, de jure) España puntúa **1,16, puesto 12 de 56**: casi igual que Alemania (1,21), mejor que la media (1,59) y mejor que Alemania en carga administrativa (1,19 frente a 1,87) ([OCDE SDMX PMR](https://sdmx.oecd.org/public/rest/data/OECD.ECO.GCRD,DSD_PMR@DF_PMR,/all?format=csvfilewithlabels)) [citado, cálculo de los investigadores sobre la API]. En calidad regulatoria percibida (WGI 2024), en cambio, es la peor de su grupo de comparación: **0,56 frente a 1,35** de Alemania ([Banco Mundial, WGI](https://api.worldbank.org/v2/country/ESP;DEU;DNK/indicator/GOV_WGI_RQ.EST?format=json&source=3&date=2024)) [citado]. El PMR mide la regulación estatal y no recoge la heterogeneidad entre comunidades. Esa heterogeneidad es justo la prioridad que el FMI asigna a España: "inter-regional trade barriers and regulatory heterogeneity" ([FMI, nota ECOFIN 2025](https://www.imf.org/-/media/files/miscellaneous/background-notes/imf-background-note-eu-national-level-priorities-to-lift-growth-ecofin-september-2025.pdf)) [citado]. Hay además señales de deterioro reciente: la carga administrativa del PMR empeoró de 0,83 en 2018 (puesto 1) a 1,19 en 2023, y el WGI regulatorio bajó de 0,65 a 0,56 entre 2023 y 2024 [citado]. **[Inferencia]**: derogar normas estatales en bloque ataca el margen equivocado. El margen está en la unidad de mercado, en la ejecución y en la previsibilidad.

En capacidad de gobierno pasa lo mismo. El SGI 2024 sitúa a España en el **puesto 11 en "Governing with Foresight"** y 7 en políticas sostenibles, pero en el **14 en construcción de consensos** y el 17 en rendición de cuentas ([SGI 2024 Spain](https://sgi-network.org/2024/Spain)) [citado]. En eficacia gubernamental del WGI está en torno a 75-76 sobre 100 ([Banco Mundial](https://data.worldbank.org/indicator/GOV_WGI_GE_SC?locations=ES)) [citado]. La administración funciona razonablemente. Lo que falla es el acuerdo político, y eso se mide así:

| Indicador de bloqueo (2015-2026) | Valor | Fuente |
|---|---|---|
| Elecciones generales | 6 en 11 años, una cada 2,2 años | [cálculo] sobre fechas públicas |
| Días entre elección e investidura | **684** cerrados (690 con el periodo abierto tras el 29-N) | [Congreso](https://www.congreso.es/es/cem/sesiones-de-investidura) [cálculo] |
| Proporción del periodo sin Gobierno investido | **17,1 %** con 684 días; **17,2 %** con 690 sobre 4.003 días | [cálculo] |
| Días con presupuesto prorrogado | ~2.187 de 4.383, **49,9 %** | [API BOE](https://www.boe.es/datosabiertos/api/legislacion-consolidada) [cálculo] |
| Ejercicios sin ley de PGE | 2019, 2020, 2024, 2025, 2026 (5 de 12) | [API BOE](https://www.boe.es/datosabiertos/api/legislacion-consolidada) [citado] |
| XV legislatura: decretos-ley frente a leyes | **57 frente a 33** (ratio 1,73; Aznar VII: 0,22; Rajoy X: 0,45) | [Economist & Jurist](https://www.economistjurist.es/?p=258588), contrastado con la numeración del BOE [citado] |
| Decretos-ley dictados tras la disolución de octubre de 2026 | al menos 15 (RDL 30 a 44/2026) | [API BOE](https://www.boe.es/datosabiertos/api/legislacion-consolidada) [cálculo] |
| Iniciativas decaídas con la disolución | 305-309 | [Euronews](https://es.euronews.com/2026/10/08/el-otro-29-n-las-leyes-y-promesas-del-gobierno-de-coalicion-que-decaen-con-la-convocatoria); [Legal Today](https://www.legaltoday.com/sin-categoria/disolucion-de-las-cortes-la-agenda-anticorrupcion-decae-pero-el-reloj-europeo-sigue-corriendo-2026-10-12/) [citado] |

Una corrección a la nota: el 17,2 % corresponde a 690 días, no a 684. Con los 684 días cerrados, la proporción es del 17,1 %. Ambas cifras miden hasta la votación de investidura, así que los días reales en funciones son algo más. La comparación internacional precisa el diagnóstico. **Bélgica (541 días en 2010-2011) y Países Bajos tardan más en formar gobierno** ([Guinness](https://www.guinnessworldrecords.com/world-records/96893-longest-time-without-a-government-in-peacetime); [Quartz](https://qz.com/1112509/the-dutch-took-a-record-long-225-days-to-form-a-government/)) [citado], y Alemania sumó unos 316 días en tres formaciones [cálculo, en parte no verificado]. Lo distintivo de España es la combinación de cuatro rasgos: repeticiones electorales (el art. 99.5 CE convierte el bloqueo en elecciones), una prórroga presupuestaria automática que hace el bloqueo casi gratuito para el Gobierno, la ausencia de acuerdos presupuestarios con la oposición como los que Portugal consiguió en 2025 y 2026 con la abstención del PS ([RTP](https://www.rtp.pt/noticias/economia/orcamento-do-estado-para-2025-aprovado-em-votacao-final-global-com-abstencao-do-ps_e1618224); [Renascença](https://rr.pt/noticia/politica/2025/11/27/governo-e-cds-isolados-abstencao-do-ps-viabiliza-orcamento-do-estado-na-votacao-final-global/449598/)) y el decreto-ley como válvula de escape [inferencia]. En junio de 2026 hubo 178 votos para pedir la dimisión del presidente, pero no para investir a otro ([Ara](https://es.ara.cat/politica/congreso-aprueba-votos-pp-junts-sanchez-someta-cuestion-confianza_1_5779793.html)) [citado]. Es una **mayoría negativa sin mayoría positiva** [inferencia].

El coste visible de esta inestabilidad es pequeño, y por eso se tolera. Repetir unas elecciones costó unos 170 M€ en 2019 ([Maldita](https://maldita.es/maldita-te-explica/cuanto-van-a-costar-las-nuevas-elecciones-como-seran-y-cuanto-han-costado-los-cinco-meses-sin-gobierno/)), y el 29-N superaría los 270 M€ ([Euronews](https://es.euronews.com/2026/10/08/elecciones-espana-presupuesto-superara-270-millones), solo titular) [citado]. Funcas describe la prórroga como "freno menor" al gasto ([Funcas](https://www.funcas.es/descargar/227230/)) [citado]. El coste relevante es de oportunidad y de control: uso del Fondo de Contingencia para tapar créditos infradotados, que denunció la AIReF ([El Español](https://www.elespanol.com/invertia/economia/macroeconomia/20260617/gobierno-usa-fondo-emergencias-tapar-agujeros-prorroga-presupuestaria-airef/1003744289458_0.html)), presupuestos prorrogados modificados por decreto ([El Español](https://www.elespanol.com/espana/politica/20260323/sanchez-usa-decreto-anticrisis-modificar-presupuestos-prorrogados-gastar-sin-control-congreso/1003744179777_0.amp.html)) e inversión aplazada por incertidumbre [citado]. El FMI atribuye a la incertidumbre de política económica **14 pp del déficit inexplicado de inversión en maquinaria y equipo** de España tras la pandemia ([FMI SIP/2025/76](https://www.imf.org/-/media/files/publications/selected-issues-papers/2025/english/sipea2025076.pdf)) [citado, correlacional]. **No existe ninguna cifra oficial en euros del coste de los gobiernos en funciones o de la prórroga**: ni de la AIReF, ni del Banco de España, ni de Funcas. Por eso este informe no atribuye un número propio al bloque de gobernabilidad.

## Qué gana España con cada bloque, en euros y en PIB

**Cómo leer las cifras.** Hay dos magnitudes de naturaleza distinta. Las **ganancias de nivel de PIB a largo plazo** llegan en 10-25 años; a cinco años solo se ve una fracción (Égert y Gal estiman +0,7 % de PIB per cápita a 5 años para una reforma típica del PMR ([OECD Ecoscope](https://oecdecoscope.blog/2017/01/12/weighing-up-the-growth-dividends-from-structural-reforms/))). Los **flujos fiscales anuales** son ahorro de gasto o ingreso, y llegan en 2-5 años. No se suman entre sí.

**Qué elasticidades usar.** Las cifras transversales de Kaufmann-Kraay-Mastruzzi (renta ×2 a ×3 por desviación típica de gobernanza) y de Rodrik-Subramanian-Trebbi (×6,4) describen la diferencia entre Bolivia y Corea, no la mejora marginal de un país rico ([MPRA 8219](https://mpra.ub.uni-muenchen.de/8219/1/MPRA_paper_8219.pdf); [NBER w9305](https://www.nber.org/system/files/working_papers/w9305/w9305.pdf)) [citado]. Aplicadas a España darían +19 % a +28 % del PIB, un orden de magnitud de más, así que solo sirven de **techo teórico**. La base es la estimación *within* de Égert para la OCDE: **+5,2 % (estado de derecho) a +7,7 % (efectividad del gobierno) de renta per cápita por desviación típica** ([Égert, IJF](https://www.ijf.hr/files/file/konferencije/prezentacije/egert.pdf)) [citado, correlacional de panel].

| Bloque | Qué se mide | Bajo | Central | Alto | Naturaleza y evidencia |
|---|---|---|---|---|---|
| **1. Calidad regulatoria e institucional** (cerrar la mitad de la brecha WGI de calidad regulatoria con Alemania: 0,395 DT) | PIB a largo plazo | +2,05 % (34.700 M€) | +2,51 % (42.400 M€) | +3,04 % (51.400 M€) | Nivel; Égert *within*, correlacional [cálculo] |
| 1 bis. Media de las cuatro dimensiones WGI (0,36 DT) | PIB a largo plazo | +1,87 % | +2,29 % | +2,77 % | Contraste de robustez [cálculo] |
| **2. Justicia civil de primera instancia** (de 444 a 247 días) | PIB a largo plazo | +0,33 % (5.500 M€) | +0,81 % (13.700 M€) | +1,94 % (32.700 M€) | Tamaño de empresa causal en Italia; paso a PIB por **supuesto** ε = 0,05/0,10/0,20 [cálculo] |
| 2 bis. Contraste con datos de provincias españolas (tamaño +0,6-2,8 %) | PIB a largo plazo | +0,03 % | — | +0,55 % | Indica que lo defendible es el rango bajo-central [cálculo] |
| **3. Contratación pública** (modelo del bloque institucional) | Ahorro de gasto anual | 0,01 % (150 M€) | 0,16 % (2.800 M€) | 1,09 % (18.500 M€) | Central con **supuesto** del 50 % licitable [cálculo] |
| **Suma prudente institucional: 3 + máx(1, 2)** | PIB a largo plazo | **2,06 % (34.900 M€)** | **2,67 % (45.200 M€)** | **4,13 % (69.900 M€)** | La suma ingenua sería 2,39 / 3,48 / 6,07 % [cálculo] |
| **4. Integridad y antifraude** (contratación + brecha de IVA + economía sumergida) | Saldo fiscal anual | **4.605 M€ (0,27 %)** | **11.629 M€ (0,69 %)** | **27.432 M€ (1,62 %)** | Desglose abajo [cálculo] |
| 5. Recaudación inducida por el bloque institucional central | Ingreso anual a largo plazo | — | 16.700-19.000 M€ | — | 45.200 M€ × presión fiscal del 37-42 % (**supuesto**, véase riesgos) [cálculo] |
| 6. Gobernabilidad (investidura, presupuesto, control del decreto-ley) | PIB | sin cifra | décimas de PIB en los episodios de bloqueo, sobre todo por inversión | sin cifra | Sin estimación oficial; EPU correlacional [inferencia] |

En la tabla se usa el escenario de calidad regulatoria del bloque 1 porque es la brecha mayor y mejor documentada. La media de las cuatro dimensiones da casi lo mismo, lo que indica que el resultado no depende de elegir esa dimensión [inferencia].

**Desglose del bloque 4.** Contratación: 434 / 1.290 / 5.828 M€. Sale de tres palancas: bajar el licitador único del 33 % al 28 % de la UE (al 20 % de Alemania en el escenario alto), añadir entre 0,25 y 1 licitador en los contratos con dos o más ofertas y pasar a abierto parte del negociado sin publicidad. Brecha de IVA: **1.636 / 3.579 / 4.704 M€**, al bajarla del 7,6 % al 6,0 / 4,1 / 3,0 %. Economía sumergida: **2.535 / 6.760 / 16.900 M€**, al aflorar 1 / 2 / 4 pp del PIB con un tipo efectivo del 15-25 % sin IVA [cálculo]. Los insumos son estos: España tiene un **33 % de licitaciones con oferta única frente al 28 % del país mediano de la UE** y el 20 % de Alemania, y adjudica solo por precio en el 19 % de los casos frente al 54 % ([Single Market Scoreboard](https://single-market-scoreboard.ec.europa.eu/index.php/countries/spain_en)) [citado]. **Cada licitador adicional rebaja el precio un ~2 %** en la contratación estatal ([CNMC, E/CNMC/004/18](https://www.cnmc.es/la-cnmc-publica-un-estudio-sobre-los-procedimientos-de-contratacion-publica-en-espana-373651)), entre un 2,5 % y un 3 % en Dinamarca ([KFST](https://kfst.dk/media/bmgjjy3w/the-impact-of-competition-for-public-contracts-on-public-finances.pdf)) [citado]. La **brecha de IVA es del 7,6 % (7.771 M€) en 2023**, frente al 9,5 % de la UE y al 3,0-3,6 % de Finlandia y Portugal ([Comisión Europea, VAT gap](https://taxation-customs.ec.europa.eu/taxation/vat/fight-against-vat-fraud/vat-gap_en)) [citado]. El salto desde el 4,1 % de 2022 aconseja usar promedios de varios años [inferencia].

**Advertencias de doble contabilidad.** Son cinco, y las cifras de esta sección solo valen si se respetan:

1. El "estado de derecho" del WGI ya incorpora la eficacia judicial, así que los bloques 1 y 2 se solapan. Por eso se toma el máximo de los dos.
2. El "control de la corrupción" y la "calidad regulatoria" incorporan la contratación, así que el bloque 3 está dentro del 1. Además, el bloque 3 y la parte de contratación del bloque 4 miden lo mismo con métodos distintos (véase el párrafo siguiente).
3. El canal del tamaño empresarial del bloque 2 es el mismo que explica la brecha de productividad del BBVA y que el 1,5-2,5 % del PIB que Fedea atribuye a la fragmentación autonómica ([El Debate](https://www.eldebate.com/economia/20260404/fragmentacion-autonomica-cuesta-hasta-36000-millones-ano-economia-espanola_403010_amp.html), un solo think tank, no verificado en el original). No debe sumarse encima.
4. El ahorro en contratación es en parte renta de empresas privadas, es decir, una transferencia y no una pérdida de PIB.
5. En el escenario 6 de deuda (sección de financiación), las líneas "fraude 0,3 %" y "eficiencia 0,3 %" son la traducción fiscal del bloque 4 y de las revisiones de gasto. No se añaden a los 11.600 M€.

**Qué prevalece cuando las notas discrepan.** Hay cuatro discrepancias:

- **Peso de la contratación pública.** Una nota da el 10,9 % del PIB (OCDE, 2024, leído en la API) y otra el 11,6 % (OCDE, 2021). **Prevalece el 10,9 %** por ser más reciente y de fuente primaria ([OCDE SDMX](https://sdmx.oecd.org/public/rest/data/OECD.GOV.GIP,DSD_GOV@DF_GOV_PPROC_2025,/all?format=csvfilewithlabels)). Solo afecta al escenario alto del bloque 4.
- **Ahorro en contratación.** El bloque 3 (2.800 M€ central) y el bloque 4 (1.290 M€ central) estiman lo mismo. **Prevalece el del bloque 4 para el saldo fiscal**, porque parte del volumen registrado por la OIReScon (113.091 M€ licitados en 2024) en lugar del supuesto del 50 % licitable, y separa palancas que no se solapan. Los datos de la OIReScon llegan por un resumen secundario que debe recontrastarse.
- **Cifra de la CNMC.** Los "47.500 M€" (4,6 % del PIB) de la CNMC no son una estimación de ahorro. Son el 25 % de sobrecoste que Transparency International observa en **casos de corrupción**, aplicado mecánicamente al 18,5 % del PIB ([CNMC, PRO/CNMC/001/15](https://cnmc.es/file/123729/download)) [citado]. El informe previo citaba la variante de 2017 (40.000-48.000 M€) sin esta matización. Queda corregido: es un **techo retórico**. Una cota más defendible del coste directo de la corrupción en contratación es el 3-4,4 % de PwC/Ecorys sobre lo licitado, unos **3.400-5.000 M€** [cálculo].
- **Coste de la corrupción en España.** Los 90.000 M€/año de los Verdes/EFA (2018) son especulativos ([Público](https://www.publico.es/economia/corrupcion-espana-pierda-90-000-millones-ano.html)) [citado] y no se usan.

## El paquete: qué puede hacerse en 2027, qué exige al PSOE y qué no saldrá

**La aritmética real.** El Congreso queda así tras el voto CERA: **PP 132 + UPN-PP 2, PSOE 117, Vox 52**, ERC 11, Frente Amplio 10, EH Bildu 7, Junts 5, Adelante Andalucía 4, Compromís 3, PNV 3, BNG 2 y CC 2 ([Demócrata](https://www.democrata.es/elecciones-generales-espana/nuevo-resultado-elecciones-29n-voto-cera/)) [citado]. Los umbrales y bloques relevantes son estos [cálculo]:

- **PP+UPN+Vox suman 186**: superan la mayoría absoluta (176), pero les faltan **24 para los 3/5 (210)** y 48 para los 2/3 (234).
- **El PSOE solo no bloquea los 3/5**, porque la minoría de bloqueo es de 141. Sí bloquea los 2/3: 117 es exactamente la minoría de bloqueo.
- En la práctica, sumar 24 escaños de otros grupos sin el PSOE es improbable: Junts, PNV y CC solo aportan 10 [inferencia].
- **Senado**: el PP tiene mayoría absoluta en solitario (151 de 267). Los 3/5 son **161, no 160** (160,2 redondeado al alza) ([Demócrata](https://www.democrata.es/en/general-elections-spain/pp-and-vox-achieve-an-absolute-majority-in-the-senate-but-fall-far-short-of-the-three-fifths-needed-to-renew-the-constitutional-court/)) [citado]. PP+Vox suman 156. En teoría podrían llegar a 163 con senadores regionalistas, pero el cuello de botella sigue en el Congreso [inferencia].

**El calendario.** Sánchez dimitió el 30-nov, el PSOE funciona con una gestora presidida por Armengol desde el 5-dic, y las Cortes se constituyen el 23-dic ([El Constitucional](https://www.elconstitucional.es/en/ecm/find/when-psoe-choose-sanchez-successor-timeline_11645_102.html); [COPE](https://www.cope.es/actualidad/espana/al-minuto/sigue-directo-comite-federal-psoe-aprueba-gestora-pilotar-transicion-salida-sanchez-20261205_3488243.html)) [citado]. Cualquier pacto de 3/5 se desplaza, como pronto, a la segunda mitad de 2027 [inferencia]. Si Vox apoya desde fuera del Gobierno, cada ley orgánica depende de sus votos, porque el PP solo suma 134 [cálculo].

**Cómo se ordena la tabla.** Las medidas van ordenadas por retorno, coste y viabilidad. La columna de mayoría indica el requisito legal y si la aritmética de 2027 lo cubre. La evidencia es **causal** (diseño experimental o cuasi-experimental), **correlacional** (panel o comparación entre países) o **supuesto** (parámetro sin fuente).

### (a) Lo que puede aprobar el nuevo Gobierno con su mayoría en 2027

| # | Medida | Norma a cambiar | Mayoría (aritmética post-29N) | Coste (−) o ahorro/ingreso (+) anual | Efecto en PIB o corrupción | Plazo | Evidencia |
|---|---|---|---|---|---|---|---|
| 1 | **PGE 2027 y 2028 con la consolidación de la AIReF (~15.000 M€) y un marco de gasto plurianual vinculante** | Ley 47/2003 General Presupuestaria; leyes de PGE | Simple; cubierta con PP+UPN+Vox (186); sin Vox, PP+UPN (134) pierde si los 164 restantes votan no | Ajuste: 0,8-0,9 % del PIB (≈15.000 M€) | Evita una quinta prórroga y el incumplimiento con la UE; es la condición del resto | 2027 | Exigencia legal UE [citado]; efecto sobre la incertidumbre, correlacional |
| 2 | **Contratación abierta por defecto**: menos contratos menores y negociado sin publicidad, datos abiertos de ofertas (OCDS), OIReScon con estatuto independiente | Ley 9/2017 de Contratos del Sector Público | Simple; cubierta | **+434 / +1.290 / +5.828 M€** | Menos licitador único (del 33 % hacia el 28-20 %) | 2-5 años | Econométrica nacional (CNMC) y correlacional (Dinamarca, Finlandia) |
| 3 | **Auditoría aleatoria y publicada** de contratos y subvenciones (Tribunal de Cuentas e IGAE), con plazos y seguimiento judicial | LO 2/1982 del Tribunal de Cuentas | LO (176); cubierta si vota Vox | +270 a +630 M€ (ilustrativo, **no sumado**: solapa con la fila 2) | −7,9 % de actos de corrupción, −12,7 % con auditorías repetidas | 1-3 años | **Causal** ([Avis, Ferraz y Finan, NBER w22443](https://www.nber.org/papers/w22443); Olken) |
| 4 | **Factura electrónica B2B y control del IVA** sin nuevos retrasos de calendario | Ley 18/2022 y normativa del IVA [norma concreta por verificar] | Simple; cubierta | **+1.636 / +3.579 / +4.704 M€** (las empresas soportan un coste de adaptación >750 M€) | Brecha de IVA del 7,6 % hacia el 4,1 % | 2-4 años | **Cuasi-causal** en Italia (600-1.000 M€ en 2019) ([CESifo WP10227](https://www.cesifo.org/DocDL/cesifo1_wp10227.pdf)) |
| 5 | Afloramiento de economía sumergida (cruce de datos, inspección, pagos digitales) | Ley General Tributaria; normativa de la Seguridad Social | Simple; cubierta | **+2.535 / +6.760 / +16.900 M€** | 1-4 pp del PIB aflorado | 3-6 años | **Supuesto**: sin precedente causal documentado |
| 6 | **Justicia civil y mercantil de primera instancia**: medios, especialización, plazos | LOPJ (LO) y LEC; dotación en los PGE | LO (176); cubierta si vota Vox | Coste no cuantificado en las notas | +0,3 / +0,8 / +1,9 % del PIB a largo plazo (rango defendible: bajo-central) | 3-10 años | Causal para el tamaño de empresa ([BdE DT 1303](https://ideas.repec.org/p/bde/wpaper/1303.html); [FMI WP/14/32](https://www.imf.org/external/pubs/ft/wp/2014/wp1432.pdf)); **supuesto** para el paso a PIB |
| 7 | **Unidad de mercado**: leyes de mercado abierto, cooperación horizontal entre comunidades, reconocimiento mutuo ligado a la nueva financiación autonómica | Ley 20/2013 (LGUM, con el límite de la STC 79/2017); LOFCA | Simple / LO; cubierta, pero requiere acuerdo político con las comunidades en el CPFF | Coste bajo | Es el núcleo del bloque 1 (+2,0 / +2,5 / +3,0 %) | 5-15 años | Correlacional (Égert; FMI) |
| 8 | **Estatuto del Fiscal General**: mandato no coincidente con la legislatura, causas tasadas de cese, comparecencia de idoneidad; **después**, instrucción fiscal | Ley 50/1981 (EOMF) [carácter orgánico por verificar]; LECrim | Simple o LO; cubierta | Coste bajo | Más independencia de facto | 1-2 años | Correlacional ([van Aaken, Feld y Voigt](https://econpapers.repec.org/RePEc:oup:amlawe:v:12:y:2010:i:1:p:204-244)) |
| 9 | **Agencia de Integridad** con nombramiento por 3/5 previsto en su propia ley, mandato único y presupuesto propio; CTBG con potestad sancionadora; declaraciones de patrimonio públicas y verificables; registro de lobbies | LO de Integridad Pública; Ley 19/2013 | Simple o LO; cubierta para crearla. Los nombramientos a 3/5 exigirán al PSOE | Coste no cuantificado | Sin elasticidad causal: no se traduce a euros | 1-3 años | Correlacional ([Djankov et al., NBER w14703](https://www.nber.org/papers/w14703.pdf)); agencias aisladas sin efecto demostrado |
| 10 | **Gobierno en funciones y decreto-ley**: límites materiales a los RDL en funciones y control reforzado de la Diputación Permanente | Ley 50/1997 del Gobierno; Reglamento del Congreso | Simple / absoluta del Pleno; cubierta | Coste nulo | Más control ex post; menos RDL derogados (15 decaídos desde 2018) | 2027 | **Inferencia** (Tsebelis, Fukuyama) |
| 11 | **Capacidad de ejecución**: agencias con autonomía para fondos y PERTE, pedir más préstamos SAFE, acelerar permisos de red e interconexión | Normas administrativas; Ley del Sector Eléctrico | Simple o reglamento; cubierta | Coste bajo. Financiación barata: España solo pidió **1.000 M€ de 150.000 M€** de SAFE ([Escudo Digital](https://www.escudodigital.com/defensa/espana-castigada-con-una-de-las-asignaciones-mas-bajas-de-la-comision-para-impulsar-la-defensa-de-europa.html)) | El PERTE Chip tiene ~20 % adjudicado de 12.250 M€ ([El Independiente](https://www.elindependiente.com/economia/2026/04/24/espana-queda-chips-pinchazo-fondos-europeos/)); ganancia por euro probablemente alta | 1-3 años | Inferencia |
| 12 | **Interconexiones eléctricas** (tras el Golfo de Bizkaia, de 2,8 a 5 GW) | Planificación de red; financiación del BEI y del CEF | Administrativa | Inversión de 13.750-27.450 M€ en una década, en gran parte fuera del presupuesto | Arbitraje de Bizkaia: 96-324 M€/año, sin contar seguridad de suministro ni atracción industrial | 2028 en adelante | Modelo con costes unitarios **no verificados** |
| 13 | **Defensa al 2,5 % del PIB en 2030** con alto contenido nacional y europeo | Leyes de PGE; programas plurianuales | Simple; cubierta | **−6.760 a −8.450 M€/año** a PIB de 2025 (≈8.400 M€ en 2030) | Efecto de demanda del +0,3 % al +0,95 % del PIB (multiplicador 0,6-1,9), que se agota si el gasto para | 2027-2030 | Modelo/correlacional ([BCE](https://www.ecb.europa.eu/press/economic-bulletin/articles/2025/html/ecb.ebart202506_01~d41c118e13.en.html); [FMI WP/26/53](https://www.imf.org/-/media/files/publications/wp/2026/english/wpiea2026053-source-pdf.pdf.md)) |
| 14 | **Uso del margen tras la consolidación** (8.000-11.000 M€): una rebaja fiscal de ≤0,5 % del PIB **o** I+D pública hacia el 2,2 % (4.000-6.000 M€ si el sector público financia un 33-50 % del aumento) | Leyes tributarias; PGE | Simple; cubierta | −8.000 a −11.000 M€ como máximo | I+D: retorno a largo plazo sin estimación española; rebaja: sin valoración independiente | Desde 2028 | **Supuesto** en ambos casos |
| 15 | **Listas desbloqueadas** con voto preferente opcional y umbral de reordenación, con piloto en las circunscripciones de magnitud media | LOREG (LO) | LO (176); cubierta, pero cambia el árbitro electoral | Coste nulo | Sin efecto medido en la corrupción; más voz para el elector | 2027-2029 | Correlacional ambigua (Chang y Golden; experimento de Paraguay) |
| 16 | **Asamblea ciudadana sorteada con respuesta motivada obligatoria en plazo** y reforma de la ILP (debate de totalidad con defensa oral) | Reglamento del Congreso; LO 3/1984 | Absoluta del Pleno / LO; cubierta | Coste bajo, no cuantificado | Legitimidad; agenda en temas bloqueados | 2027-2028 | Experimental en legitimidad (Germann et al.); casos (Irlanda 2018) |
| 17 | Vocales judiciales del CGPJ elegidos por los jueces (medida 72 del PP y 100 de Vox) | LOPJ (LO) | LO (176); **aritméticamente** cubierta | Coste nulo | Lo valoran las instituciones europeas; durabilidad sujeta al TC | 2027 | Recomendaciones europeas, no evidencia de resultado. **Riesgo de legitimidad** si se aprueba por un solo bloque |

Con mayoría absoluta y Vox votando a favor, en 2027 son aprobables las filas 1 a 17 [inferencia].

**Lectura de la tabla (a).** Las filas 1 a 5 forman el **núcleo de alto retorno y bajo coste**: abren 4.600-27.400 M€ anuales de saldo y son la palanca financiera del resto [cálculo]. La fila 3 es la mejor identificada de todo el paquete. En el estudio brasileño, el **72 % del efecto pasaba por el canal judicial** y el contagio a municipios vecinos solo aparecía donde había medios locales ([J-PAL](https://www.povertyactionlab.org/print/pdf/node/2327?lang=en)) [citado]. Por eso solo funciona junto con la fila 6 (justicia rápida) y con la publicación de resultados [inferencia].

Las filas 8, 15 y 17 tocan al **árbitro**: fiscalía, sistema electoral y órgano de gobierno judicial. La regla de oro del modelo híbrido sigue siendo que el árbitro no se reforme por un solo bloque [inferencia]. Con 186 escaños esas leyes son posibles, pero su durabilidad depende del TC, cuya renovación exige 3/5, y de la valoración europea. Si se tramitan, lo prudente es buscar el voto del PSOE o, al menos, una evaluación externa y una cláusula de revisión [inferencia].

### (b) Lo que exige pacto con el PSOE (3/5: 210 diputados y 161 senadores)

| # | Medida | Norma | Mayoría | Coste/ahorro | Efecto | Plazo | Evidencia |
|---|---|---|---|---|---|---|---|
| 18 | **Investidura por mayoría relativa en segunda votación** (o candidaturas simultáneas) para cortar las repeticiones electorales | CE art. 99 (art. 167) | 3/5: 186 + PSOE = 303; referéndum si lo piden 35 diputados (Vox, con 52, o la izquierda sin el PSOE, con 37, pueden pedirlo cada uno por su cuenta) | Ahorra 170-270 M€ por repetición evitada | Habría evitado probablemente las repeticiones de 2016 y 2019, pero traslada el bloqueo al presupuesto | Segunda mitad de 2027 como pronto | Inferencia contrafactual; parlamentarismo negativo en los nórdicos (correlacional) |
| 19 | **Regla de continuidad presupuestaria**: cuestión de confianza ligada al presupuesto o techo de gasto durante la prórroga, en lugar de disolución automática tras dos prórrogas | CE art. 134.4 (art. 167) y LGP | 3/5 para la parte constitucional; la parte legal, simple | Coste nulo | Hace caro el bloqueo sin multiplicar elecciones | 2027-2028 | Inferencia; sin estudio comparado del "punto de reversión" presupuestario |
| 20 | Renovación de los **vocales juristas del CGPJ** (8) y de los **magistrados del TC** (4 por el Congreso y 4 por el Senado, estos con renovación pendiente desde diciembre de 2025) | CE art. 122.3 y 159; LOPJ; LOTC | 3/5 en cada Cámara: Congreso 210 (PSOE imprescindible); Senado 161 (PP+Vox 156) | Coste nulo | Desbloquea los órganos de control | 2027 | Exigencia constitucional |
| 21 | Aforamientos (art. 71), nombramiento del FGE (art. 124.4), bloqueo del CGPJ (art. 122.3) | CE (art. 167) | 3/5 + posible referéndum | Coste nulo | Integridad percibida | 2028 en adelante | Baja: sin datos comparados |
| 22 | Nivel compensatorio que atenúe el sesgo provincial | CE art. 68 (art. 167) | 3/5 | Coste nulo | Proporcionalidad | Solo con simulaciones oficiales previas | Sin simulaciones publicadas |

### (c) Lo inviable a corto plazo

| Medida | Por qué |
|---|---|
| Cambiar la forma de Estado, los derechos fundamentales o el Título preliminar (art. 168) | Exige 2/3 (234), disolución y referéndum; el PSOE (117) bloquea [cálculo] |
| Presidencialismo | Toca el Título II: art. 168. Evidencia disputada (Linz, Cheibub, Terry) |
| Prima al ganador al estilo griego | Choca con el art. 68.3; según la Universidad de Granada exigiría unos 70 escaños más y superaría el máximo de 400 ([UGR](https://www.ugr.es/~sistemaelectoral/constitucion.htm)) [citado] |
| Sistema mayoritario uninominal | Art. 167 sobre el art. 68 y sin apoyo del PSOE; Reino Unido 2024 tiene un índice de Gallagher de 23,6 |
| Rebajas fiscales de 64.000-85.000 M€ | Legalmente salen con mayoría simple, pero son **fiscalmente inviables**: deuda del 130-140 % en 2036 (sección siguiente) |
| Defensa al 3,5 % sin financiación nueva | Rompe el 3 % de déficit hacia 2033-2036; la cláusula de escape solo cubre 2025-2028 |

## Financiarlo dentro de las reglas: la combinación realista deja la deuda en el 89 %

**Punto de partida** [citado]:

- **Deuda del 100,5 % del PIB**, **déficit del 2,4 %**, saldo primario ≈0 y tipo implícito del 2,49 % en 2025 ([Eurostat PDE](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/gov_10dd_edpt1?geo=ES&unit=PC_GDP&sector=S13&na_item=B9&na_item=GD&na_item=D41PAY&sinceTimePeriod=2019)).
- El bono a 10 años está al **3,85 %** ([Merca2](https://www.merca2.es/prima-de-riesgo/), vía buscador). Como el tipo marginal supera al implícito, la factura de intereses subirá sola conforme se refinancie la deuda [cálculo].
- El plan fiscal pactado con la UE fija un crecimiento máximo del gasto neto del **3,2 % (2027) y 3,0 % (2028)**. La Comisión ve un 5,1 % en 2026. La cláusula de escape por defensa solo cubre 2025-2028 ([DOUE C/2026/3922](https://www.boe.es/doue/2026/3922/Z00001-00012.pdf)).

**Espacio fiscal** [cálculo]. A políticas constantes es **negativo**. Faltan unos 10.000 M€ para cumplir la salvaguarda de deuda y 14.000 M€ para mantener el déficit por debajo del 3 %; la AIReF habla de unos 15.000 M€ en 2027-2028 ([El Independiente](https://www.elindependiente.com/economia/2026/05/14/airef-advierte-ajuste-necesario-15-000-millones-critica-falta-ambicion-gobierno/amp/)). La propia presidenta de la AIReF lo resumió así: "Mucho margen fiscal, a políticas constantes, no parece haber" ([Artículo 14](https://www.articulo14.es/economia/la-airef-advierte-del-escaso-margen-para-invertir-en-infraestructuras-20261104.html)) [citado]. Tras la consolidación aparece un margen de **+8.000 M€** (salvaguarda de deuda) a **+11.000 M€** (déficit ≤3 %) anuales. Ese margen desaparece con +100 pb de tipos (−1.000 a −2.000 M€) y se vuelve muy negativo con −0,5 pp de crecimiento (−14.000 a −20.000 M€) [cálculo].

**Escenarios de deuda.** La tabla procede del modelo de los investigadores, que reejecuté. Es determinista y de una sola ecuación, con supuestos propios de deflactor, tipo marginal, ajuste stock-flujo y elasticidades [cálculo].

| Escenario | Deuda 2030 | Deuda 2036 | Déficit 2030 | Déficit 2036 | Deuda 2036 con +100 pb | con −0,5 pp de crecimiento | con ambos |
|---|---|---|---|---|---|---|---|
| 1. Políticas constantes | 95,4 | 98,1 | 3,1 | 4,0 | 103,7 | 113,2 | 119,3 |
| 2. Consolidación AIReF (1,4 pp en total hasta 2031) | 92,5 | 87,2 | 1,8 | 2,3 | 92,5 | 102,1 | 107,9 |
| 3a. Rebaja de 64.000 M€ (cifra de Vox) | 106,2 | **130,0** | 6,9 | 8,4 | 136,5 | 145,6 | 152,7 |
| 3b. Rebaja del 1 % del PIB (ilustrativa) | 98,4 | 107,0 | 4,1 | 5,2 | 112,8 | 122,2 | 128,6 |
| 3c. Rebaja de 85.000 M€ (Hacienda sobre el IRPF de Vox) | 109,5 | **139,7** | 8,1 | 9,8 | 146,5 | 155,6 | 162,9 |
| 4a. Defensa al 3,5 % sin compensar | 96,6 | 105,7 | 3,7 | 5,5 | 111,5 | 120,9 | 127,2 |
| 4b. Defensa al 2,5 % sin compensar | 96,2 | 101,3 | 3,5 | 4,4 | 107,0 | 116,4 | 122,6 |
| 5. Reformas (eficiencia 0,5 + fraude 0,5 + potencial +0,4 pp) | 92,5 | 83,8 | 1,9 | 1,7 | 89,0 | 98,4 | 104,1 |
| **6. Combinación realista** | **93,4** | **89,0** | **2,4** | **2,5** | **94,3** | **103,7** | **109,6** |
| 6b. Realista con defensa al 3,5 % | 93,9 | 93,5 | 2,6 | **3,6** | 98,9 | 108,2 | 114,2 |

**El escenario 6 financia el paquete y sirve de ancla.** Sus componentes, traducidos a euros con el PIB del modelo, son estos [cálculo]:

- consolidación del 0,8 % del PIB en 2027-2028, unos 15.000 M€ (fila 1);
- defensa al 2,5 % en 2030, unos 8.400 M€ anuales (fila 13);
- rebaja fiscal del 0,5 %, unos 9.400 M€ (fila 14);
- eficiencia del gasto del 0,3 % y lucha contra el fraude del 0,3 %, unos 5.600 M€ cada una;
- crecimiento potencial +0,3 pp entre 2028 y 2031.

Tres comprobaciones de coherencia refuerzan su credibilidad [inferencia]:

1. El 0,6 % del PIB de fraude más eficiencia (~11.300 M€) coincide con el escenario central del bloque antifraude (11.600 M€), aunque este solo cubre el fraude. Por tanto, el escenario no supone más de lo que la nota anticorrupción considera central.
2. El +0,3 pp de potencial, en rampa entre 2028 y 2031 y mantenido hasta 2036, acumula un **+2,25 % de nivel de PIB en 2036**. Encaja con la suma prudente central del 2,7 % a largo plazo y con el "about a quarter of a percentage point" anual de productividad que el FMI atribuye a un paquete de reformas empresariales ([FMI Artículo IV 2026](https://www.imf.org/en/news/articles/2026/03/20/mcs032026-spain-2026-article-iv-mission/index.md)).
3. La rebaja del 0,5 % y un aumento de la I+D pública de 4.000-6.000 M€ tienen un coste del mismo orden. Sustituir una por otra deja la senda de deuda casi igual, así que elegir entre ellas es una decisión política, no fiscal.

El escenario cumple a la vez el descenso de la deuda y el déficit por debajo del 3 %. Pero falla con −0,5 pp de crecimiento: la deuda llega al 103,7 % en 2036. Y si se añade la defensa al 3,5 % (6b), el déficit supera el 3 % hacia 2033-2036 [cálculo].

## Por qué las alternativas rinden menos o arriesgan más

| Alternativa | Qué promete | Qué dicen las cifras | Veredicto [inferencia] |
|---|---|---|---|
| **Rebajas fiscales masivas** (64.000-85.000 M€, 3,6-4,7 % del PIB) | Crecimiento por oferta | Deuda del **130-140 %** en 2036 y déficit del 8-10 % [cálculo]. El efecto dinámico que alegan los partidos no tiene estimación independiente ([DatosClaros](https://datosclaros.es/comparador-de-programas-29n/)). Son entre 6 y 10 veces el margen real | Peor retorno por euro y mayor riesgo: la prima de riesgo y la regla de gasto actúan antes que el efecto de oferta |
| **Gasto masivo en defensa** (3,5 % sin compensar) | Industria y peso internacional | Cuesta 23.700-25.400 M€/año. Efecto de demanda del +0,9 % al +2,85 % del PIB, que se agota si el gasto para. Deuda del **105,7 %** en 2036 [cálculo]. Un metaanálisis de 67 estudios halla un efecto negativo en el crecimiento ([Banco de Finlandia](https://www.bofbulletin.fi/en/2025/5/will-higher-defence-spending-boost-euro-area-growth/)). Con alta importación, el multiplicador ronda 1 | El 2,5 % con contenido nacional, I+D dual y SAFE captura la mayor parte del beneficio a un tercio del coste |
| **Tecnocracia** (gobierno de expertos) | Mejores decisiones | España ya está en el puesto 11 del SGI en capacidad, y su déficit está en el consenso (puesto 14). No hay evaluación rigurosa de los gobiernos de Monti o Papademos | No ataca el cuello de botella; se aprovecha mejor como "cumplir o explicar" ante la AIReF |
| **Presidencialismo** | Ejecutivo fuerte | Exige el art. 168 (inviable). Evidencia disputada sobre la estabilidad. El bloqueo español es legislativo y presupuestario, no del ejecutivo, que ya está blindado por la censura constructiva | Coste jurídico máximo y beneficio no demostrado |
| **Sistema mayoritario o prima al ganador** | Mayorías claras | El índice de Gallagher pasaría del 5,67 de España al rango de Reino Unido (23,6). La prima griega convierte un 38 % de votos en mayoría absoluta y aun así necesitó una repetición en 2023 ([Wikipedia](https://en.wikipedia.org/wiki/June_2023_Greek_parliamentary_election)) | La investidura por mayoría relativa (fila 18) consigue la mayor parte del desbloqueo sin sacrificar la proporcionalidad |
| **Democracia directa extendida** | Control ciudadano | Reduce el gasto un 12-19 % en los cantones suizos, pero tiene efecto causal negativo sobre las minorías (+60 % de naturalizaciones cuando decidían concejos y no el voto popular) | Acotarla: asamblea con respuesta obligatoria e ILP reformada |

**[Inferencia]**: la comparación favorece al paquete por **retorno por euro de gasto público** y por **riesgo de cola**, no por el tamaño absoluto del beneficio. Las alternativas fiscales grandes prometen efectos de nivel parecidos (+1-3 % del PIB), pero cuestan entre 1,4 y 4,7 puntos de PIB al año y empujan la deuda por encima del 105 %. Las reformas de aplicación cuestan décimas y además generan saldo positivo.

## Cómo encajan los programas post-29N con la evidencia

**No existe todavía un acuerdo PP-Vox escrito.** El 3 de diciembre solo anunciaron un equipo negociador reducido y discreto, con el objetivo de cerrar en diciembre ([Infobae/Europa Press](https://www.infobae.com/espana/agencias/2026/12/03/feijoo-y-abascal-se-vieron-el-miercoles-para-empezar-a-negociar-un-gobierno-y-esperan-cerrarlo-lo-mas-pronto-posible/)) [citado]. Lo que puede evaluarse son los programas. El del PP ("Reconstrucción Nacional", presentado a su Junta Directiva el 1 de diciembre) y el "programa de mínimos" que Vox enunció el 30 de noviembre ([Voz Libre](https://vozlibre.com/actual/feijoo-presenta-genova-reconstruccion-nacional-quiero-ser-evaluado-66089/); [elDiario.es](https://www.eldiario.es/politica/abascal-evita-desvelar-si-pedira-entrar-gobierno-reclama-feijoo-prioridad-nacional-remigracion-rebajas-fiscales_1_13705192.html)) [citado]. La evaluación siguiente es de medidas, no de partidos [inferencia].

**Lo que encaja con la evidencia:**

- La **auditoría de gasto, contratos y subvenciones en 100 días** (PP) es coherente con la fila 3 si se convierte en programa permanente, con sorteo y publicación. Una auditoría única y dirigida no reproduce el mecanismo causal.
- Los **perfiles técnicos en los reguladores** y la independencia de RTVE, el CIS y Efe encajan con la integridad blindada.
- **Aprobar los PGE de 2027 y 2028 en 2027** (PP) es la fila 1. El valor de cualquier presupuesto depende de que incorpore los ~15.000 M€ de consolidación.

**Lo que encaja a medias:**

- La **disolución tras dos prórrogas** (PP) introduce un coste al bloqueo, pero puede multiplicar elecciones y da a la oposición un veto para provocarlas. La propuesta de 2025 incluía reforma constitucional ([Ara](https://es.ara.cat/politica/pp-llevara-pedro-sanchez-tc-no-presentar-presupuestos_1_5531897.html)), y como compromiso político es una autolimitación, no una norma.
- **"Cada norma nueva elimina tres"** (PP) y la **"desregulación"** (Vox) apuntan a la regulación estatal, donde España ya está en el puesto 12 de 56 del PMR. El margen está en la fragmentación autonómica y en la ejecución.
- Que los **jueces elijan a los 12 vocales judiciales** (PP y Vox) es aritméticamente viable con 186 y coincide con recomendaciones europeas. Pero la Comisión pide primero renovar el CGPJ, y los 8 juristas siguen exigiendo 3/5.

**Lo que choca con la evidencia:**

- Las **doce rebajas fiscales del PP**, sin coste publicado, y las **"bajadas fiscales"** de Vox (64.000 M€ según su propio plan de 2025) chocan con un espacio fiscal negativo a políticas constantes. Solo serían compatibles hasta el ~0,5 % del PIB y después de la consolidación (escenario 6).
- La **"prioridad nacional"** y la **"remigración"** de Vox plantean problemas con el art. 14 CE y con el Derecho de la UE si implican discriminar por nacionalidad en las prestaciones. No hay evidencia económica en las notas que las respalde.
- No se ha encontrado ninguna posición post-29N de PP ni Vox sobre el estatuto de la Fiscalía, la financiación de partidos o la contratación pública, que son las tres palancas con mejor relación entre retorno y coste del paquete.

## Riesgos y supuestos críticos

**Choques macroeconómicos** [cálculo]. Una caída del crecimiento de 0,5 pp pesa mucho más que una subida de tipos de 100 pb. Con +100 pb en las nuevas emisiones, la deuda del escenario 6 en 2036 sube del 89,0 % al **94,3 %**, porque la vida media de la deuda ronda los 8 años. Con −0,5 pp de crecimiento sube al **103,7 %**, y con ambos choques, al **109,6 %**. En los dos casos el margen de 8.000-11.000 M€ desaparece. Unos dos tercios de la sensibilidad al crecimiento proceden de un supuesto del modelo: la elasticidad del saldo al nivel del PIB (0,3), que refleja un gasto rígido. Sin ella, el escenario 6 con −0,5 pp quedaría en el 96,8 %. El orden de prioridades es claro: **asegurar primero el crecimiento potencial** (filas 2, 6, 7 y 11) y después decidir rebajas o gasto [inferencia].

**Supuestos sin fuente que marcaron los investigadores.** Son seis, y cada uno condiciona una cifra concreta:

1. **Proporción licitable del 50 %** de la contratación de la OCDE. Determina el escenario central del bloque 3 (2.800 M€). Por eso, para el saldo fiscal prevalece el cálculo de la nota anticorrupción, basado en el volumen registrado.
2. **Elasticidad de la productividad al tamaño empresarial** (ε = 0,05-0,20). De ella depende toda la traducción a PIB de la justicia civil. El contraste con datos de provincias españolas sugiere que la cifra realista está en la parte baja.
3. **Presión fiscal.** Una nota usa el 41-42 % y otra el 37-38 %, ambas sin verificar. La diferencia probablemente refleja conceptos distintos (ingresos públicos totales frente a presión fiscal) [inferencia]. Por eso la recaudación inducida se da como rango (16.700-19.000 M€).
4. **Eficiencia y fraude del 0,5 % del PIB cada uno** en el escenario 5 (0,3 % en el 6). Las revisiones de gasto de la AIReF no publican ningún total de ahorro identificado. El orden de magnitud sale de partidas concretas, como farmacia (1.000-2.000 M€) e incentivos poco eficaces (~2.000 M€) ([Hacienda/SEPG](https://www.sepg.pap.hacienda.gob.es/sitios/sepg/es-ES/Presupuestos/IRG/Documents/INFORME%20SPENDING%20REVIEW%202025%2031032025.pdf)) [citado].
5. **Coste de las interconexiones y capacidad de generación instalada**, ambos sin verificar.
6. **Tasa de afloramiento de la economía sumergida**, con estimaciones del 15,8-24 % del PIB según el método. Es el componente más grande e incierto del bloque antifraude.

**Riesgos políticos e institucionales** [inferencia]. Son cinco:

- **Reformar el árbitro con un solo bloque**: gana velocidad y pierde durabilidad.
- **Cooptación de las agencias de integridad**: el 3/5 puede degenerar en reparto de cuotas.
- **Sorteo cosmético** si la respuesta a la asamblea no es obligatoria.
- **Listas desbloqueadas que refuercen a los incumbentes** en distritos grandes.
- **Dependencia de Vox** para cada ley orgánica si apoya desde fuera del Gobierno.

Hay además un riesgo de secuencia. Si la instrucción pasa a la fiscalía antes de blindar el estatuto del Fiscal General, se reproduce el modo de fallo brasileño. Si la auditoría se publica sin justicia rápida, se pierde el 72 % del efecto.

## Qué evidencia es causal, cuál correlacional y qué sigue sin saberse

**Causal o cuasi-causal**, y por tanto aplicable con confianza moderada:

- Las **auditorías aleatorias y publicadas** reducen la corrupción (Avis-Ferraz-Finan, −7,9 % a −12,7 %; Olken, −8 pp de gasto desaparecido).
- La **justicia civil más rápida** aumenta el tamaño, la entrada y la inversión de las empresas (García-Posada y Mora-Sanguinetti con datos de provincias españolas; Giacomelli y Menon en Italia).
- La **factura electrónica** reduce la pérdida de IVA (Italia, cuasi-causal).
- La **elasticidad del precio al número de licitadores** es robusta dentro de cada país (CNMC, Dinamarca, Chequia), aunque tiene endogeneidad.

Su traslado a España es incierto en todos los casos.

**Correlacional**, que sirve para dimensionar pero no para prometer:

- las elasticidades de Égert entre calidad institucional y renta, que son la base del 2,1-4,1 %;
- los efectos de las agencias anticorrupción, las declaraciones de patrimonio (Djankov) y la independencia de la fiscalía (van Aaken);
- los efectos de la incertidumbre política sobre la inversión (Baker-Bloom-Davis, que advierten de que sus resultados "are not necessarily causal"; FMI 2025);
- los multiplicadores del gasto en defensa;
- la relación entre listas abiertas y corrupción.

**Supuesto puro**: el paso de tamaño empresarial a PIB, la proporción licitable, el afloramiento de la economía sumergida y la mejora del crecimiento potencial del escenario 6.

**Lo que sigue sin saberse:**

- cuánto cuestan en PIB los gobiernos en funciones y la prórroga presupuestaria en España, porque no hay ninguna estimación oficial;
- si una agencia de integridad española con el diseño propuesto reduciría la corrupción de alto nivel;
- el retorno a largo plazo de la I+D española al 2,2 % o al 3 %, sin estimación de QUEST ni del Banco de España;
- el contenido importado del gasto español en defensa, que es el parámetro que más condiciona su multiplicador;
- cuánto de la brecha regulatoria percibida es fragmentación autonómica y cuánto ruido de percepción;
- cómo interactúan las piezas, porque Égert sugiere complementariedad entre regulación y estado de derecho, pero no está modelada;
- y, sobre todo, si el paquete completo funciona, porque **ningún país lo ha aplicado y evaluado como conjunto**.

**Mi juicio** [inferencia] es que el paquete tiene probabilidad **media-alta** de mejorar el saldo fiscal en la parte baja-central del rango (5.000-12.000 M€ anuales), **media** de producir ganancias de PIB del orden del 1,5-2,5 % en 15 años y **baja-media** de mejorar de forma medible la corrupción de alto nivel y la gobernabilidad sin el pacto de 3/5.

## Conclusión

La cuantificación cambia la jerarquía del modelo híbrido anterior. Las piezas institucionales que parecían "blandas" (contratación abierta, auditoría aleatoria, factura electrónica, presupuestos plurianuales y capacidad de ejecución) resultan ser las únicas que **generan espacio fiscal en lugar de consumirlo**. Son, por tanto, la condición para cualquier otra prioridad, se trate de defensa, de I+D o de rebajas moderadas. A la vez, el hallazgo del PMR desplaza el foco de la desregulación estatal a la fragmentación autonómica y la ejecución. Y el escenario 6 muestra que la España posible en 2036 tiene una deuda cercana al 89 % y el déficit por debajo del 3 % solo si se cumplen dos condiciones a la vez: consolidación y reformas. Cualquier atajo, sea fiscal (rebajas masivas, defensa al 3,5 % sin compensar) o institucional (presidencialismo, prima al ganador), cuesta más de lo que rinde.

El 29-N ha creado una ventana asimétrica. Con 186 escaños, casi todo lo que más rinde puede aprobarse en 2027 sin tocar la Constitución, y la tentación será hacerlo deprisa, incluidas las reformas del árbitro. Lo que distinguirá un paquete duradero de uno reversible es que las reformas que generan ingresos se aprueben primero y se midan con diseño evaluable, y que las reformas de nombramientos y reglas del juego esperen al interlocutor del PSOE. Ese interlocutor no existirá antes de la primavera o el otoño de 2027. Nada de esto equivale a una recomendación de voto.
