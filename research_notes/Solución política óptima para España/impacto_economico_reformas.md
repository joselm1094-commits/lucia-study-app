# Cuantificación del impacto económico de reformas institucionales aplicables a España (notas a 5 de diciembre de 2026)

Alcance: elasticidades y magnitudes publicadas para pasar de "mejor institución" a "más PIB, inversión, empleo o ahorro", y cálculos explícitos para España. No repite lo ya cubierto en `research_notes/Mejor modelo político para España/` (tabla WGI 2024, Acemoglu et al. 2019, Suiza, Persson-Tabellini, BBVA tamaño, Fedea 1,5-2,5 % PIB, CEPEJ 444 días, CNMC 2017 48.000 M€). Esos datos se **reutilizan** como entradas.

Script de cálculo: `/tmp/claude-0/-home-user-lucia-study-app/54b369fb-1327-5fa6-a42a-f56c36e4550e/scratchpad/scripts/impacto_reformas.py` (ejecutado con `python3 -I`). Etiquetas: **[causal]** = identificación cuasi-experimental o IV creíble; **[correlacional]** = panel/transversal sin identificación limpia; **[modelo]** = simulación basada en elasticidades de otros; **[supuesto]** = parámetro elegido por mí, no publicado.

---

## 1. Calidad institucional y renta: magnitudes (Kaufmann-Kraay, RST, AJR, Hall-Jones, OCDE, FMI)

### Takeaway
Las estimaciones transversales con variables instrumentales dan efectos enormes (1 desviación típica (DT) de gobernanza = renta ×2 a ×6,4 a largo plazo), pero miden diferencias entre países muy distintos (Bolivia-Corea), no la mejora marginal de un país de renta alta. La estimación **within** (dentro de cada país, panel) de Égert (OCDE) es mucho más pequeña, **+5 % a +8 % de renta per cápita por 1 DT**, y es la que debe usarse para España como elasticidad conservadora. FMI y OCDE no publican para España una cifra de PIB por reforma institucional concreta. El FMI sí da +¼ pp/año de productividad tendencial para un paquete empresarial, y +5,7 % del PIB de la UE por cerrar la mitad de las brechas de política.

### Cited Findings
- **Kaufmann, Kraay y Mastruzzi (2005), "Measuring Governance Using Cross-Country Perceptions Data"**: "a realistic one-standard deviation improvement in governance would raise per capita incomes in the long run by a factor of two to three". Ejemplos de 1 DT: de Líbano a Italia o de Italia a Canadá. Se basa en estimaciones causales de otros (AJR 2000, Kaufmann-Kraay 2002, Alcalá-Ciccone). Los indicadores WGI están normalizados con "a mean of zero and a standard deviation of one in each period", así que **1 punto WGI ≈ 1 DT entre países** — [MPRA 8219](https://mpra.ub.uni-muenchen.de/8219/1/MPRA_paper_8219.pdf). El mismo texto repite "a two- to three-fold difference in income levels in the long run". **[transversal-IV; magnitud entre países, no marginal]**
- Kaufmann, Kraay y Zoido-Lobatón (1999), "Governance Matters": 1 DT en cualquiera de los indicadores se asocia a una renta per cápita **entre 2,5 y 4 veces** mayor (resumen del buscador; no leí el PDF). Kaufmann y Kraay (2002), "Growth without Governance": efecto causal fuerte de gobernanza a renta y efecto débil o negativo de renta a gobernanza — [Banco Mundial](https://openknowledge.worldbank.org/handle/10986/19206); [EconPapers WPS 2928](https://econpapers.repec.org/RePEc:wbk:wbrwps:2928)
- **Rodrik, Subramanian y Trebbi (NBER w9305, 2002; J. Econ. Growth 2004)**: "an increase in institutional quality of one standard deviation, corresponding roughly to the difference between measured institutional quality in Bolivia and South Korea, produces a 2 log-points rise in per-capita incomes, or a 6.4-fold difference". Las instituciones se instrumentan con la mortalidad de colonos; la especificación preferida explica la mitad de la varianza de rentas. El comercio y la geografía no tienen efecto directo significativo — [NBER w9305](https://www.nber.org/system/files/working_papers/w9305/w9305.pdf). **[IV transversal]**
- **Égert (OCDE), "Public policy reforms and their impact on productivity, investment and employment: New evidence from OECD and non-OECD countries"** (presentación en el Instituto de Hacienda Pública de Zagreb). Tabla "Reform effects – supply-side channels", muestra mundial, política medida como 1 DT, efecto total sobre la renta per cápita:
  - efectividad del gobierno: **7,7 % within** / 51,8 % between;
  - estado de derecho: **5,2 % within** / 44,7 % between;
  - estabilidad política: 6,6 % / 27,6 %;
  - corrupción: 5,9 % / 40,2 %;
  - coste de hacer cumplir contratos: 1,1 % / 10,3 %;
  - tiempo de insolvencia: 7,1 % / 18,6 %;
  - PMR global: 10,4 % within (vía capital y empleo, no PTF);
  - PMR barreras al comercio e inversión: 21,3 % between.

  Las regresiones de umbral indican que "PMR has a stronger negative link with productivity if the rule of law is weak" — [Égert, presentación IJF](https://www.ijf.hr/files/file/konferencije/prezentacije/egert.pdf). **[correlacional panel; within = variación temporal dentro del país, más cercana a una reforma real]**. No está verificado si la DT es la del panel within o la transversal.
- Égert y Gal (2016), OCDE WP 1354, "The quantification of structural reforms in OECD countries: a new framework": la reforma del PMR "típica" (mejora media observada en dos años) da **+0,7 % de PIB per cápita a 5 años**, el mayor efecto directo. Las PAMEL, la cuña fiscal laboral, el salario mínimo y el permiso de maternidad dan +0,3-0,5 % cada una. A largo plazo los efectos del PMR, la protección del empleo y las PAMEL son "considerablemente mayores" (sin cifra en el blog) — [OECD Ecoscope 2017](https://oecdecoscope.blog/2017/01/12/weighing-up-the-growth-dividends-from-structural-reforms/); [OCDE WP](https://www.oecd.org/economics/the-quantification-of-structural-reforms-in-oecd-countries_2d887027-en). **[modelo]**
- **FMI, nota de referencia para el ECOFIN (sept. 2025)**: cerrar el 50 % de las brechas de política prioritarias frente a la "frontera" elevaría el producto potencial de la UE en torno a **5,7 % a medio plazo**, el equivalente a cerrar casi el 20 % de la brecha de renta per cápita con EE. UU. Las ganancias son mayores en los países más alejados de la frontera. Las prioridades que asigna a España son reducir la carga regulatoria y burocrática "including inter-regional trade barriers and regulatory heterogeneity", desajuste de cualificaciones, despido de contratos indefinidos, cuña fiscal laboral, reforma universitaria/I+D y financiación de la innovación. El marco se apoya en Duval et al., Égert (2017) y Égert y Gal (2017) — [FMI background note](https://www.imf.org/-/media/files/miscellaneous/background-notes/imf-background-note-eu-national-level-priorities-to-lift-growth-ecofin-september-2025.pdf). **[modelo]**. La cifra por país (España) está en un gráfico que no pude leer.
- **FMI, declaración final de la misión del Artículo IV 2026 (20-mar-2026)**: un paquete sobre restricciones de financiación de las empresas, cargas administrativas, umbrales por tamaño y crédito fiscal a la I+D podría elevar el crecimiento tendencial de la productividad en "about a quarter of a percentage point" al año. Crecimiento de 2,8 % en 2025, ~2,1 % en 2026 y potencial de ~1,7 % a medio plazo. El aumento de la incapacidad temporal elevó el gasto a más de 1 pp del PIB y redujo las horas trabajadas en más de un 1,5 % entre 2019 y 2024. No cuantifica justicia, unidad de mercado ni educación — [FMI, mar-2026](https://www.imf.org/en/news/articles/2026/03/20/mcs032026-spain-2026-article-iv-mission/index.md). El Directorio concluyó la consulta el 22-may-2026 — [FMI PR 26/163](https://www.imf.org/en/news/articles/2026/05/22/pr26163-spain-imf-executive-board-concludes-2026-article-iv-consultation)
- FMI Artículo IV 2025: brecha de renta per cápita con las economías de renta alta del área euro de ~29 % en 2024 (se estrechó más de 3 pp en 2022-24) (vía resumen del buscador) — [FMI CR 25/121](https://www.imf.org/en/publications/cr/issues/2025/06/05/spain-2025-article-iv-consultation-press-release-and-staff-report-567439)
- OCDE, Estudio Económico de España (nov-2025): crecimiento de 2,9 % (2025), 2,2 % (2026) y 1,8 % (2027). La migración aportó ~0,7 pp anuales al crecimiento del PIB per cápita en 2022-24, el paro del 10,5 % es el más alto entre los pares europeos y la productividad laboral y el capital por trabajador son débiles (resumen del buscador; la web de la OCDE dio 403) — [OCDE resumen ejecutivo](https://www.oecd.org/en/publications/oecd-economic-surveys-spain-2025_abc5c435-en/full-report/executive-summary_7196b5ab.html)
- Comisión Europea (QUEST): las medidas cuantificadas para España elevarían el PIB en ~1¼ % (o ~1 % en 2020 según el resumen), con efectos crecientes. Un ejercicio anterior da +1,3 % en 2020 (resúmenes del buscador; no verificado en el original) — [Varga e in 't Veld, Quarterly Report 2013](https://ideas.repec.org/a/euf/qreuro/0124-02.html); [EC QR 2016](https://www.astrid-online.it/static/upload/comm/comm-ue_2016-quarterly-report_euro-area_01_2016.pdf)

### Inferences
- La horquilla útil para España es la **within de Égert (5,2-7,7 % por DT)**. Las cifras ×2, ×3 o ×6,4 sirven para explicar por qué Bolivia no es Corea, no para prever qué gana España mejorando 0,4 puntos de WGI. Usarlas sobreestimaría la ganancia en un orden de magnitud.
- El resultado de Égert de que el PMR daña más donde el estado de derecho es débil sugiere complementariedad: las reformas regulatoria y judicial rinden más juntas, pero sus efectos no se suman linealmente.

### Gaps
- **Hall y Jones (1999)** y **Acemoglu-Johnson-Robinson (2001)**: no pude descargar los textos (el PDF de Hall-Jones devolvió HTML). Las magnitudes que se suelen citar (AJR: diferencia de ~7 veces entre Nigeria y Chile; Hall-Jones: infraestructura social → producción por trabajador) quedan **sin verificar** y no se usan.
- No obtuve la tabla de la OCDE (Estudio 2025) con el efecto en el PIB per cápita de cada reforma recomendada (403), ni la cifra española del gráfico 9 del FMI.

---

## 2. Coste de la corrupción: estimaciones sólidas frente a especulativas

### Takeaway
Las cifras globales y europeas de "coste de la corrupción" son extrapolaciones con métodos débiles. Lo más sólido es el canal inversión de Mauro (1995): 1 DT menos de corrupción equivale a +2,9 pp de PIB de inversión. Aun así es correlacional, y una réplica con instrumento fuerte no rechaza un efecto nulo. Para España, los 90.000 M€/año (~8 % del PIB, Verdes/EFA 2018) son **especulativos**. El sobrecoste por falta de competencia en contratación (CNMC) es un concepto distinto y mejor fundado a nivel micro.

### Cited Findings
- **FMI SDN/16/05 (2016), "Corruption: Costs and Mitigating Strategies"**: los sobornos anuales se estiman en **1,5-2 billones de dólares (~2 % del PIB mundial)**. Es "an extrapolation by Daniel Kaufmann based on his earlier estimate of $1.1 trillion". La corrupción encarece la inversión pública y reduce su calidad, y desincentiva la inversión privada y la IED — [FMI SDN 16/05](https://www.imf.org/external/pubs/ft/sdn/2016/sdn1605.pdf). **[extrapolación; especulativa]**
- **Mauro (QJE 1995)**: si Bangladesh mejorara la integridad y eficiencia de su burocracia hasta el nivel de Uruguay (+1 DT del índice de eficiencia burocrática), "its investment rate would rise by almost five percentage points, and its yearly GDP growth rate would rise by over half a percentage point". Con el índice de corrupción, +1 DT "is associated with an increase in the investment rate by 2.9 percent of GDP" (MCO y MC2E con el índice ELF como instrumento) — [Mauro 1995](https://eml.berkeley.edu/~saez/course131/Mauro95.pdf). Una réplica posterior "fails to reject a zero effect" con un instrumento fuerte (resumen del buscador) — [UConn WP 2006-17](https://media.economics.uconn.edu/working/2006-17.pdf). **[correlacional/IV débil]**
- **RAND Europe para el Parlamento Europeo (EPRS, 2016), "The Cost of Non-Europe in the area of Organised Crime and Corruption"**: entre **179.000 y 990.000 M€ anuales** de PIB en la UE, según el índice de corrupción usado. Incluye efectos indirectos (menor inversión) y directos (recaudación y contratación). Un mecanismo tipo MCV extendido podría reducirlo en ~70.000 M€/año. La referencia previa era la estimación de la Comisión (2014) de **120.000 M€/año** — [RAND](https://www.rand.org/news/press/2016/03/22.html); [EPRS](https://www.europarl.europa.eu/thinktank/en/document/EPRS_STU%282016%29579319). **[modelo de regresión cruzada; amplitud ×5,5 = especulativa]**
- **Verdes/EFA (dic-2018), "The costs of corruption across the EU"**: España perdería **>90.000 M€/año, casi el 8 % del PIB** (cuarto o sexto país de la UE, según el medio). Combina el IPC, ICRG y COC con datos de Eurostat, el FEM y el Banco Mundial. Según Público, duplica una estimación de 2013 de la Universidad de Las Palmas, y "algunos académicos lo cifran en un 1 % del PIB" — [Público](https://www.publico.es/economia/corrupcion-espana-pierda-90-000-millones-ano.html); [Vozpópuli](https://www.vozpopuli.com/espana/informe-corrupcion-espana-invierte-justicia-sanidad_0_1198080294.html); [Greens/EFA](https://www.greens-efa.eu/pl/article/study/the-costs-of-corruption-across-the-european-union). **[especulativa; informe de un grupo político, no oficial del PE]**
- CNMC (2017, ya en notas previas): sobrecoste de ~40.000-48.000 M€/año por falta de competencia en contratación, sin metodología publicada en la nota — [CNMC 2017](https://www.cnmc.es/2017-01-18-la-cnmc-intensifica-su-esfuerzo-en-la-persecucion-de-las-irregularidades-en-los). **[no verificable]**

### Inferences
- Clasificación de solidez: (1) **sólido** = efectos micro de la competencia en licitaciones (CNMC 2019, sección 5) y canal inversión con identificación débil (Mauro); (2) **intermedio** = Égert within (corrupción: +5,9 % de renta por DT); (3) **especulativo** = FMI 2 % global, Comisión 120.000 M€, RAND 179-990 mm€, Verdes 90.000 M€ en España, CNMC 2017 48.000 M€.
- Aplicado a España, el canal Mauro implica lo siguiente. Cerrar la mitad de la brecha de control de la corrupción con Alemania (0,52 puntos WGI) daría +1,5 pp de PIB de inversión (0,52 × 2,9). Es una equivalencia de unidades poco rigurosa, porque el índice de Mauro (Business International) no es el WGI. Solo vale como orden de magnitud.

### Gaps
- No localicé el estudio de 2013 de la Universidad de Las Palmas ni un estudio de la Fundación Hay Derecho con cifra propia del coste de la corrupción. Quedan sin verificar.
- No leí la actualización EPRS de 2023 del estudio de RAND.

---

## 3. Justicia: elasticidades (Banco de España, Comisión Europea, FMI)

### Takeaway
Hay evidencia causal, a nivel provincial español e italiano, de que una justicia civil más rápida aumenta el tamaño, el crecimiento y la entrada de empresas, el crédito y la inversión. Las magnitudes son moderadas: la convergencia de todas las provincias españolas a la mejor eleva el tamaño medio un 0,6-2,8 %. En Italia, reducir a la mitad la duración eleva el tamaño un 8-12 %. No hay una elasticidad publicada "duración judicial → PIB" para España, de modo que el paso a PIB requiere un supuesto.

### Cited Findings
- **Cuadro 1 de Mora-Sanguinetti (Papeles de Economía Española 168, 2021, Funcas)**, que resume estudios para España:
  - **García-Posada y Mora-Sanguinetti (2015a, Small Business Economics)**: la convergencia de todas las provincias a la de mejor rendimiento judicial (fase declarativa) elevaría el **tamaño medio de las empresas un 0,6-2,8 %**, su crecimiento un 1,1-2,8 % y la tasa de entrada un 8,8-9,5 %;
  - García-Posada y Mora-Sanguinetti (2015b): la entrada de emprendedores sube un 5-7 %;
  - **Mora-Sanguinetti, Martínez-Matute y García-Posada (2017)**: +1 punto en la tasa de liquidación judicial (ejecución) eleva el **crédito total/PIB un 0,32 %**;
  - **Dejuán y Mora-Sanguinetti (2021)**, con 653.289 empresas de la Central de Balances (2002-2016): −10 pp de congestión (fase declarativa) equivale a **+0,1 pp de tasa de inversión**; si Alicante (220 casos pendientes por cada 100) tuviera la eficacia de Álava (140), su inversión subiría 0,8 pp, lo mismo que +10 pp de cash flow;
  - Mora-Sanguinetti (2012): −1 punto de congestión en ejecución equivale a +0,15 pp de tasa de alquiler.

  Fuente: [Funcas PEE 168](https://www.funcas.es/wp-content/uploads/2021/05/PEE-168_5.pdf). En Funcas PEE 172 (2022): "un aumento en una unidad en la tasa de congestión judicial incita una caída de la inversión de 1 punto porcentual" — [Funcas PEE 172](https://www.funcas.es/wp-content/uploads/2022/06/PEE_172_Juan-S.-MORA-SANGUINETTI.pdf). **[causal-cuasi: variación provincial con datos de empresa]**
- García-Posada y Mora-Sanguinetti (BdE DT 1303): el efecto sobre el tamaño aparece en la fase **declarativa**, no en la ejecutiva, y por el margen intensivo (crecimiento de empresas existentes), no por entrada o salida. Usan más de 500.000 empresas — [BdE DT 1303](https://www.bde.es/wbe/en/publicaciones/analisis-economico-investigacion/documentos-trabajo/firm-size-and-judicial-efficacy-evidence-for-new-civil-procedures-spain.html); [IDEAS](https://ideas.repec.org/p/bde/wpaper/1303.html)
- **Giacomelli y Menon (2012/2017), citado en FMI WP/14/32 (Esposito, Lanau y Pompe)**: con diferencias de eficiencia entre tribunales de municipios italianos, "halving the length of civil proceedings could increase average firm size by 8–12 percent" — [FMI WP/14/32](https://www.imf.org/external/pubs/ft/wp/2014/wp1432.pdf). **[causal: diseño de tribunales vecinos]**
- **Lorenzani y Lucidi (2014), Comisión Europea, Economic Paper 530**, con datos CEPEJ de países europeos. Reducir un 10 % el *disposition time* se asocia a:
  - **+0,75-0,93 pp de tasa de entrada de empresas** (efectos fijos; con una tasa media de ~9 %, equivale a ~+10 %);
  - +2,81 pp en la estimación simultánea con instrumentos;
  - +1,05 pp de tasa de rotación (*churn*).

  Las ratios de jueces y tribunales por habitante influyen en la eficiencia — [EC EP 530](https://ec.europa.eu/economy_finance/publications/economic_paper/2014/pdf/ecp530_en.pdf); [IDEAS](https://ideas.repec.org/p/euf/ecopap/0530.html). **[panel; IV parcial]**
- Estudio italiano (citado en búsqueda): elasticidad del empleo respecto a la duración media de los juicios de entre −0,24 y −0,29 (IV). No identifiqué al autor con seguridad, así que no se usa — [IZA conf., Pezone](https://conference.iza.org/conference_files/LaborMarkets_2020/pezone_v29910.pdf) (atribución no verificada)
- Égert (OCDE): +1 DT en coste de cumplimiento de contratos equivale a +1,1 % de renta per cápita (within); +1 DT en tiempo de insolvencia, a +7,1 % (within) — [Égert, IJF](https://www.ijf.hr/files/file/konferencije/prezentacije/egert.pdf). **[correlacional]**
- Brecha de tamaño: en España el 77 % de las empresas tiene menos de 5 empleados, frente al 71 % en la UE (blog del Banco de España, vía buscador) — [BdE blog](https://www.bde.es/wbe/es/noticias-eventos/blog/series/retos-economia-espanola/el-tamano-si-importa-el-reto-del-crecimiento-de-las-empresas-espanolas.html). Un documento de 2015 de autoría no confirmada estima que acercar la distribución de tamaños a la de los grandes socios de la UE elevaría la productividad un 10-15 % — [documento 2015](https://ep00.epimg.net/descargables/2015/11/26/059d6e3aa245d4a50d465a33c0710622.pdf?rel=mas) (no verificado). CaixaBank Research: la productividad sería un 28,6 % mayor con la especialización sectorial y de tamaño de los socios — [CaixaBank Research](https://www.caixabankresearch.com/es/economia-y-mercados/actividad-y-crecimiento/especializacion-sectorial-penaliza-productividad)

### Inferences
- Para España, la ganancia del canal judicial pasa sobre todo por el **tamaño empresarial y la inversión**, y el tamaño enlaza con la brecha de productividad que documenta el BBVA (notas previas). Las elasticidades españolas (0,6-2,8 % de tamaño) son mucho menores que la italiana porque el punto de referencia (la mejor provincia española) está más cerca que "la mitad de la duración".
- Lo que importa es la fase declarativa (sentencias en primera instancia), no solo la ejecución. Esto orienta la reforma hacia medios y especialización en primera instancia civil y mercantil.

### Gaps
- No hay una elasticidad publicada productividad agregada / tamaño medio para España. El cálculo (c) usa un **supuesto** (ε = 0,05-0,20), marcado como tal.
- No obtuve el dato CEPEJ o del EU Justice Scoreboard 2026 actualizado. Se usa el de 2023 de las notas previas (444 frente a 247 días).

---

## 4. Regulación de producto (PMR) y unidad de mercado

### Takeaway
Hallazgo importante y contraintuitivo: en el **PMR de la OCDE (de jure, 2023) España puntúa 1,16, puesto 12 de 56, casi igual que Alemania (1,21) y mejor que la media (1,59)**. En carga administrativa está mejor que Alemania. En cambio, en el WGI de calidad regulatoria (percepción) es la peor de sus comparadores. La brecha de España no está en la norma estatal escrita que mide el PMR, sino en la aplicación, la fragmentación autonómica y la percepción. Por tanto, las elasticidades PMR → productividad no se pueden aplicar mecánicamente a España: su margen PMR frente a los líderes (Suecia 0,81) es de ~0,35 puntos (~0,6 DT).

### Cited Findings
- **PMR OCDE 2023, indicador global** (escala 0-6, menos es mejor; cálculo propio sobre el dataflow `OECD.ECO.GCRD, DSD_PMR@DF_PMR`, 56 países):
  - **España 1,163 (puesto 12)**; Alemania 1,208; media 1,591; DT 0,550;
  - mejores: Suecia 0,806, Lituania 0,855, Reino Unido 0,897, Irlanda 0,903, Países Bajos 0,910;
  - en 2018, España tenía 1,187 (puesto 11 de 52) y Alemania 1,432.

  Fuente: [OCDE SDMX PMR](https://sdmx.oecd.org/public/rest/data/OECD.ECO.GCRD,DSD_PMR@DF_PMR,/all?format=csvfilewithlabels)
- Subindicadores PMR 2023 de España (misma fuente):
  - **carga administrativa y regulatoria 1,19** (puesto 10 de 56; Alemania 1,87). En 2018 era 0,83 y España ocupaba el puesto 1, así que **empeoró**;
  - **barreras en servicios y sectores de red 1,44** (puesto 17; Alemania 1,13; Suecia 0,83);
  - contratación pública 0,60 (Alemania 0,54; mejoró desde 1,50 en 2018).
- WGI calidad regulatoria 2024: España 0,56 frente a Alemania 1,35 (notas previas). Contraste propio: la percepción (WGI) y la norma de jure (PMR) divergen.
- Égert y Gal (2016): la reforma típica del PMR da +0,7 % de PIB pc a 5 años, con efectos a largo plazo "considerablemente mayores" — [OECD Ecoscope](https://oecdecoscope.blog/2017/01/12/weighing-up-the-growth-dividends-from-structural-reforms/). Égert: PMR global +1 DT equivale a +10,4 % de renta pc within (vía capital y empleo) — [Égert, IJF](https://www.ijf.hr/files/file/konferencije/prezentacije/egert.pdf). **[modelo/correlacional]**
- FMI (2025): la prioridad para España es reducir la carga regulatoria "including inter-regional trade barriers and regulatory heterogeneity" — [FMI ECOFIN note](https://www.imf.org/-/media/files/miscellaneous/background-notes/imf-background-note-eu-national-level-priorities-to-lift-growth-ecofin-september-2025.pdf)

### Inferences
- Ejercicio ilustrativo. Si España cerrara la mitad de su brecha PMR con Suecia (0,18 puntos ≈ 0,33 DT) y se aplicara la elasticidad within de Égert (10,4 % por DT), la ganancia sería del **~3,4 %** del PIB pc a largo plazo. Es un techo, porque la DT del ejercicio de Égert puede no coincidir con la del PMR 2023 y la cifra solapa con (b). La conclusión principal es otra: **el PMR no captura la fragmentación entre CCAA** (mide la regulación estatal), que es el problema señalado por FMI, OCDE y Fedea. Para ese canal, la cifra disponible sigue siendo la de Fedea (1,5-2,5 % del PIB, notas previas, sin verificar).
- El empeoramiento de la carga administrativa entre 2018 y 2023 (0,83 → 1,19) y del WGI de calidad regulatoria (0,65 → 0,56 entre 2023 y 2024) apuntan en la misma dirección. Es una señal de deterioro reciente.

### Gaps
- No verifiqué si el PMR 2023 incorpora un módulo regional para España (en ediciones anteriores, la OCDE hizo PMR regionales para algunos países).
- No obtuve la elasticidad exacta por punto de PMR del paper de Égert (AER P&P 2016 / CESifo 6407; el PDF de CESifo devolvió HTML).

---

## 5. Contratación pública: peso en el PIB, competencia y contratación electrónica

### Takeaway
La contratación pública de España pesa el **10,9 % del PIB (2024, OCDE)**, por debajo de la media de la OCDE (12,7 % en 2023) y de la UE-OCDE (15,0 %). Solo el 3,2 % del PIB se publica en TED. España tiene un **33 % de licitaciones con oferta única** (UE 28 %, Alemania 20 %, umbral "verde" ≤10 %). La evidencia micro española es sólida y causal en sentido amplio: **cada licitador adicional rebaja el precio un ~2 %** y el procedimiento abierto cuesta ~10 % menos. La evidencia de contratación electrónica (ProZorro) da ahorros del 3-14 % según el método.

### Cited Findings
- **OCDE, Government at a Glance 2025** (gasto en contratación de las AA. PP., % del PIB; cálculo propio sobre el dataflow `DF_GOV_PPROC_2025`):
  - España 2024: **10,92 %** (2023: 11,42 %; 2021: 11,41 %; mínimo de 9,62 % en 2017; máximo de 13,84 % en 2009);
  - comparadores 2024: Alemania 18,58, Países Bajos 20,17, Finlandia 19,52, Francia 16,19, Suecia 17,25, Italia 11,69, Portugal 9,77, UE-OCDE 15,01; OCDE 2023: 12,71.

  Ojo: la definición de la OCDE incluye consumos intermedios, FBCF y transferencias sociales en especie a través de productores de mercado (p. ej., sanidad concertada), así que no todo es licitable — [OCDE SDMX](https://sdmx.oecd.org/public/rest/data/OECD.GOV.GIP,DSD_GOV@DF_GOV_PPROC_2025,/all?format=csvfilewithlabels); [OCDE GaaG 2025](https://www.oecd.org/en/publications/2025/06/government-at-a-glance-2025_70e14c6c/full-report/size-of-public-procurement_6979cd47). La cifra de 12,14 % que circula para España corresponde a **2007**, no a 2025.
- **Single Market Scoreboard 2024, España**: oferta única 33 % (UE 28 %); sin convocatoria 8 % (UE 6 %); tasa de publicación 3,2 % del PIB (UE 5,8 %). Alemania tiene un 20 % de oferta única. Un valor por encima del 20 % se marca en rojo y uno de hasta el 10 %, en verde — [SMS España](https://single-market-scoreboard.ec.europa.eu/index.php/countries/spain_en) (vía buscador)
- **CNMC, E/CNMC/004/18 (22-feb-2019)**, contratación estatal 2012-2016:
  - cada empresa adicional reduce el precio de adjudicación un **2 % de media** (2,1 % por lote en el informe técnico);
  - el procedimiento abierto cuesta "casi un 10 % menos" que el restringido, el negociado o el diálogo competitivo;
  - el 34 % de los contratos estatales tiene un único participante y el 65-66 % tiene 3 o menos;
  - usar el procedimiento abierto en todo habría ahorrado al menos 1.700 M€ en 2012-2016 (estimación "conservadora e ilustrativa");
  - la contratación equivale al 10-20 % del PIB, pero los datos del estudio cubren ~2 % del PIB.

  Fuente: [CNMC nota](https://www.cnmc.es/la-cnmc-publica-un-estudio-sobre-los-procedimientos-de-contratacion-publica-en-espana-373651). **[econométrico con datos de contrato; sólido para el ámbito estatal]**
- **ProZorro (Ucrania)**:
  - KSE (2022): las licitaciones dan ahorros reales superiores al 5 % y ProZorro Market más del 10 %. Por producto, entre el 1 % y más del 20 % frente a compras fuera del sistema. El ahorro "relativo" (precio esperado frente a adjudicado) ronda el 6 % en 2021-2022, y los autores advierten de que no equivale a ahorro sobre precio de mercado. Las licitaciones se asocian a precios un 5,2 % menores. El sistema cubre compras por 1,1 billones de UAH (18 % del PIB ucraniano) — [KSE policy brief](https://cep.kse.ua/article/impact-of-prozorro/impact-of-prozorro-en.pdf). **[comparación de precios por producto; semi-sólido]**
  - CGD (2019): tras ProZorro, la diferencia entre coste estimado y precio final creció **más de 3 %** y los procesos se acortaron 5-6 días, sin más licitadores en contratos grandes — [CGD](https://www.cgdev.org/sites/default/files/examining-impact-e-procurement-ukraine.pdf) (vía buscador).
  - Open Contracting Partnership: 14,1 % (mediados de 2016) → 9,6 % (mar-2017), con el método de presupuesto frente a adjudicación, que ignora modificaciones y puede manipularse — [OCP](https://open-contracting.org/?p=2774) (vía buscador).
- ChileCompra, Corea (KONEPS) y Portugal: **no verificados en esta sesión** (sin búsqueda propia dentro del presupuesto).

### Inferences
- La brecha de competencia de España es la cuota de oferta única (33 % frente al 20 % de Alemania y el ≤10 % verde) y la baja publicación (3,2 % del PIB frente al 5,8 % de la UE). La palanca más respaldada combina procedimiento abierto por defecto, menos contratos menores y fraccionamiento, y contratación electrónica con datos abiertos (OCDS).
- Los ahorros de ProZorro se miden casi siempre frente al presupuesto de licitación, que es manipulable. Para España conviene usar la elasticidad CNMC (2 % por licitador) como base y ProZorro solo como contraste.

### Gaps
- No hay una estimación desagregada de qué parte del 10,9 % del PIB es licitable (excluyendo conciertos sanitarios y farmacia). En el cálculo se usa el **supuesto** del 50 %.
- No verifiqué los ahorros de ChileCompra, KONEPS ni de la contratación electrónica obligatoria en Portugal (2009).

---

## 6. Inestabilidad política e incertidumbre: efecto sobre inversión y PIB

### Takeaway
La incertidumbre de política económica (EPU) reduce la inversión, sobre todo en maquinaria. El FMI (2025) atribuye a la EPU parte del déficit de inversión de España tras la pandemia, que es de ~15 % acumulado frente a sus fundamentales. Las magnitudes son de pocas décimas de PIB al año. No encontré una estimación oficial del coste de los presupuestos prorrogados o los gobiernos en funciones en España.

### Cited Findings
- **Baker, Bloom y Davis (QJE 2016)**: una innovación de EPU equivalente al aumento de 2005-06 a 2011-12 en EE. UU. "foreshadows declines of about 6% in gross investment, 1.1% in industrial production, and 0.35% in employment". En el panel VAR de 12 países, una innovación de 90 puntos anticipa una caída máxima de ~1 % de la producción industrial y +25 pb de paro. Los autores advierten de que "our results are not necessarily causal" — [BBD QJE 2016](https://users.ssc.wisc.edu/~mchinn/bakerbloomdavis_QJE2016.pdf). **[VAR; correlacional]**
- **FMI, SIP/2025/76 (Biljanovska, mayo-2025), "Post-Pandemic Investment in Spain"**: el déficit acumulado de FBCF frente a fundamentales es de ~15 % (2021T1-2024T4). Añadir la EPU (índice de Ghirelli, Pérez y Urtasun) tiene efecto significativo a largo plazo y reduce el déficit inexplicado en 2 pp en total y en **14 pp en maquinaria y equipo**. Recomienda "reducing policy uncertainty through clearer, more predictable tax..." — [FMI SIP/2025/76](https://www.imf.org/-/media/files/publications/selected-issues-papers/2025/english/sipea2025076.pdf). **[modelo de corrección de errores; correlacional]**
- **Gil, Pérez, Urtasun y Ghirelli (Empirical Economics 2021; BdE)**: índices de incertidumbre para España. Los indicadores financieros tienen mayor impacto en la actividad, especialmente en la inversión — [BdE DT](https://www.bde.es/wbe/es/publicaciones/analisis-economico-investigacion/documentos-trabajo/measuring-economic-and-economic-policy-uncertainty--and-their-macroeconomic-effects-case-spain.html); [BdE Boletín 2017](https://ideas.repec.org/a/bde/joures/y2017i3daan3.html)
- CaixaBank Research: con sensibilidades históricas, el repunte de incertidumbre entre 2024T3 y 2025T2 restaría **~0,4 pp** al PIB anual de España, con mayor impacto en la inversión (vía buscador) — [CaixaBank Research](https://www.caixabankresearch.com/es/economia-y-mercados/actividad-y-crecimiento/hablamos-cuando-hablamos-incertidumbre). Esa incertidumbre es sobre todo global (aranceles), no doméstica.
- Funcas (mayo-2025): la falta de nuevos presupuestos genera incertidumbre sobre los resultados fiscales — [Funcas SEFO](https://www.funcas.es/wp-content/uploads/2025/05/Lago-14-3.pdf) (vía buscador)

### Inferences
- Orden de magnitud para España: un episodio de incertidumbre doméstica intensa (bloqueo, elecciones repetidas, presupuestos prorrogados) costaría décimas de PIB en el año, concentradas en la inversión en equipo. No es un efecto de nivel permanente comparable al de la calidad institucional. Reglas fiscales y presupuestarias con prórroga automática más previsible, o presupuestos plurianuales, reducirían el componente doméstico de la EPU.

### Gaps
- No encontré estudios que estimen el efecto causal de los gobiernos en funciones (2016, 2019, 2023) o de los presupuestos prorrogados (PGE 2023 vigentes en 2026) sobre la inversión o el PIB en España. Tampoco obtuve la serie actual del EPU español (policyuncertainty.com no consultado).

---

## 7. Cálculos para España (Python, supuestos y rangos)

### Takeaway
Con el PIB de 2025 de **1.690.012 M€** (Eurostat):
- **(a)** el ahorro fiscal anual en contratación va de ~0,1 a 18,5 mil M€, con **central de ~2,8 mil M€ (0,16 % del PIB)**;
- **(b)** cerrar la mitad de la brecha de calidad regulatoria con Alemania, con la elasticidad within de Égert, da **+2,0 % (bajo) / +2,5 % (central) / +3,0 % (alto)** del PIB pc a largo plazo, unos 35-51 mil M€/año;
- **(c)** llevar la duración judicial civil de 444 a 247 días da **+0,3 % / +0,8 % / +1,9 %** del PIB, que depende de un supuesto no verificado.

Las partidas **no se pueden sumar** sin descontar solapamientos. La suma prudente es (a) + máx(b, c) = **2,1 % / 2,7 % / 4,1 %** del PIB (35 / 45 / 70 mil M€).

### Cited Findings
- PIB nominal de España: 2022 1.375.863 M€; 2023 1.496.277 M€; 2024 1.598.588 M€; **2025 1.690.012 M€** — [Eurostat nama_10_gdp](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nama_10_gdp?geo=ES&unit=CP_MEUR&na_item=B1GQ&sinceTimePeriod=2022). Para 2026 se supone +4,5 % nominal, unos 1.766 mil M€ **[supuesto]**.
- Entradas de las secciones 1-5: WGI 2024 (notas previas); Égert within; CNMC 2019; OCDE GaaG 2025; SMS 2024; Giacomelli y Menon vía FMI WP/14/32; García-Posada y Mora-Sanguinetti; CEPEJ 2023 (444 frente a 247 días).

**(a) Contratación pública (ahorro fiscal anual)**

| Escenario | Base (% PIB) | Ahorro sobre la base | % PIB | € (PIB 2025) |
|---|---|---|---|---|
| Bajo | 3,2 (publicado en TED, SMS) | la oferta única pasa de 33 % a 20 % (nivel de Alemania); esos contratos ganan 1 licitador (−2,1 %): 0,13 × 2,1 % = 0,27 % | 0,009 % | ~0,15 mil M€ |
| Central | 5,5 (50 % de la cifra OCDE, **supuesto**) | 3 % (~1,5 licitadores más según CNMC; ≈ efecto mínimo de ProZorro según CGD) | 0,16 % | **~2,8 mil M€** |
| Alto | 10,9 (toda la cifra OCDE 2024) | 10 % (diferencial abierto/no abierto de CNMC; ProZorro Market >10 % según KSE) | 1,09 % | ~18,5 mil M€ |
| Techo no creíble | CNMC 2017, "hasta 25 %" | — | ~4,6 % | ~78 mil M€ |

**(b) Mitad de la brecha WGI con Alemania (ganancia de nivel a largo plazo)**
- Brechas en DT (WGI 2024; mitad entre paréntesis): calidad regulatoria 0,79 (0,395); efectividad 0,35 (0,175); estado de derecho 0,70 (0,35); control de la corrupción 1,04 (0,52). Media de las cuatro: 0,72 (0,36).

| Escenario | Elasticidad (log renta por DT) | Solo calidad regulatoria | Media de 4 dimensiones |
|---|---|---|---|
| Bajo (la más conservadora) | 0,052 (Égert, estado de derecho, within) | +2,05 % ≈ 34,7 mil M€/año | +1,87 % ≈ 31,6 mil M€ |
| Central | 0,064 (media within de 4 indicadores institucionales) | +2,51 % ≈ 42,4 mil M€ | +2,29 % ≈ 38,6 mil M€ |
| Alto | 0,077 (Égert, efectividad del gobierno, within) | +3,04 % ≈ 51,4 mil M€ | +2,77 % ≈ 46,8 mil M€ |
| Techos transversales (no usar como previsión) | Égert between 0,447: +19,3 %; Kaufmann-Kraay-Mastruzzi (factor 2 por DT): +28,3 % | | |

**(c) Duración judicial civil de 444 a 247 días (−44 %, log −0,586)**
- Giacomelli y Menon: reducir a la mitad la duración da +8-12 % de tamaño. Elasticidad 0,111-0,163, de donde sale un **tamaño medio +6,7 % a +10,1 %**.
- **Supuesto (no verificado)**: elasticidad productividad agregada / tamaño medio ε = 0,05 / 0,10 / 0,20. Resultado: PIB **+0,33 % (5,5 mil M€) / +0,81 % (13,7 mil M€) / +1,94 % (32,7 mil M€)**.
- Contraste España-específico (García-Posada y Mora-Sanguinetti: tamaño +0,6-2,8 % si todas las provincias convergen a la mejor): PIB entre +0,03 % y +0,55 % según ε. Esto sugiere que el escenario bajo-central es el más defendible.
- Canal inversión (Dejuán y Mora-Sanguinetti): −10 pp de congestión equivale a +0,1 pp de tasa de inversión empresarial, un efecto pequeño que no se añade para no contar dos veces.

**Suma y doble contabilidad**

| Escenario | Suma ingenua a + b + c | Prudente: a + máx(b, c) |
|---|---|---|
| Bajo | 2,39 % (40,4 mil M€) | 2,06 % (34,9 mil M€) |
| Central | 3,48 % (58,8 mil M€) | **2,67 % (45,2 mil M€)** |
| Alto | 6,07 % (102,6 mil M€) | 4,13 % (69,9 mil M€) |

### Inferences
- **Riesgos de doble contabilidad**:
  1. El WGI "estado de derecho" ya incorpora la eficacia judicial, así que (b) y (c) se solapan.
  2. El WGI "control de la corrupción" y la "calidad regulatoria" incorporan contratación y competencia, así que (b) y (a) se solapan.
  3. El canal "tamaño empresarial" de (c) es el mismo que el de la brecha de productividad del BBVA y el de la fragmentación de Fedea (1,5-2,5 %), que no deben añadirse encima.
  4. (a) es un ahorro de gasto (flujo fiscal anual) y no un aumento del PIB. Si se reinvierte, su efecto en el PIB depende del multiplicador, y una parte del "sobrecoste" es renta de empresas privadas (transferencia, no pérdida de PIB).
  5. Las ganancias de (b) y (c) son de **nivel a largo plazo** (10-25 años). En el corto plazo los efectos son una fracción: Égert y Gal estiman +0,7 % a 5 años para la reforma típica del PMR.
- **Coherencia externa**: el central prudente (~2,7 % del PIB) es menor que el 5,7 % que el FMI estima para la UE por cerrar la mitad de *todas* las brechas prioritarias (incluye mercado laboral, fiscalidad y capital humano) y está en el rango de Fedea para la fragmentación. Esto sugiere que el orden de magnitud **2-4 % del PIB a largo plazo** por reformas institucionales "administrativas" es defendible. Las cifras de dos dígitos, salvo que procedan de estimaciones transversales entre países muy dispares, no lo son.
- **Recaudación**: aplicando una presión fiscal de ~41-42 % del PIB **[supuesto, no verificado en esta sesión]**, +2,7 % de PIB a largo plazo equivaldría a ~19 mil M€/año de recaudación adicional a PIB 2025, que se sumaría al ahorro de (a).

### Gaps
- Las elasticidades ε productividad/tamaño y la proporción licitable de la contratación son **supuestos** sin fuente publicada.
- El escenario "bajo" de (a) es casi nulo porque solo considera los contratos publicados en TED y la reducción de la oferta única. Ignora los contratos menores y por debajo de umbral, donde la OIReScon y la prensa señalan problemas (notas previas).
- No se modela la dinámica temporal ni la interacción PMR × estado de derecho (Égert) que podría hacer las ganancias superaditivas.
