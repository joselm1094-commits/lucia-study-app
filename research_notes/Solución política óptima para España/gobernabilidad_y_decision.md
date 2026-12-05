# Gobernabilidad y capacidad de decisión: España frente a otros países (a 5-12-2026)

Notas de investigación. Leí en diagonal el informe previo (`reports/Mejor modelo político para España.md`) y sus notas: viabilidad jurídica, art. 167/168, CGPJ e ILP ya están cubiertos y aquí no se repiten. Lo nuevo de estas notas es la **medición**.

Los cálculos están en `/tmp/claude-0/-home-user-lucia-study-app/54b369fb-1327-5fa6-a42a-f56c36e4550e/scratchpad/scripts/gobernabilidad.py` y `boe_count.py`, ejecutados con `python3 -I`. Los datos del BOE salen de la API de legislación consolidada (`boe.es/datosabiertos/api/legislacion-consolidada`), descargada el 5-12-2026.

Convención de marcas:
- **[NV]**: dato de conocimiento general que no he verificado con una fuente en esta sesión. Hay que comprobarlo antes de publicarlo.
- **[CALC]**: cálculo propio a partir de los datos citados.

---

## 1. España 2015-2026: formación de gobierno, elecciones, minorías, presupuestos, decretos-ley, leyes, iniciativas decaídas y mociones de censura

### Takeaway
Entre 2015 y 2026 España celebró **6 elecciones generales**. Pasó **684 días** entre la elección y la investidura (690 contando la formación abierta tras el 29N), alrededor del **17 %** del periodo. Gobernó **siempre en minoría** y tuvo el presupuesto prorrogado **5 de 12 años completos** (7 de 12 si se suman las prórrogas parciales). En la XV legislatura, por primera vez, se aprobaron **más decretos-ley (57) que leyes (33)**.

### Cited Findings
**Investiduras (fuente primaria: Congreso)**
- XI legislatura: Sánchez fracasó el 2 y el 4-3-2016 (130 y 131 síes frente a 219 noes).
- XII legislatura: Rajoy fracasó el 31-8 y el 2-9-2016 (170 frente a 180). Fue investido el **29-10-2016** por mayoría simple: 170 síes, 111 noes y 68 abstenciones.
- XIII legislatura: Sánchez fracasó el 23 y el 25-7-2019 (124 síes).
- XIV legislatura: Sánchez fue investido el **7-1-2020** por mayoría simple: 167 frente a 165, con 18 abstenciones.
- XV legislatura: Feijóo fracasó el 26-29-9-2023 (172 frente a 177/178). Sánchez fue investido el **16-11-2023** con 179 votos frente a 171.
- En total hubo 7 procesos: 4 candidaturas fallidas y 3 investiduras. — [Congreso, Sesiones de investidura](https://www.congreso.es/es/cem/sesiones-de-investidura)

**Días entre la elección y la investidura [CALC]**, con las fechas de elección [NV en cuanto a fuente, pero son de dominio público: 20-12-2015, 28-4-2019, 23-7-2023]:

| Periodo | Días |
|---|---|
| 20-12-2015 → 29-10-2016 (incluye la repetición del 26-6-2016) | **314** |
| 28-4-2019 → 7-1-2020 (incluye la repetición del 10-11-2019) | **254** |
| 23-7-2023 → 16-11-2023 | **116** |
| 29-11-2026 → (en curso a 5-12-2026) | **6** |

- Total cerrado: **684 días**; con el periodo en curso, 690. Eso es el **17,2 %** de los 4.003 días transcurridos desde el 20-12-2015. Mido hasta el voto de investidura; la toma de posesión del Gobierno llega unos días después, así que los días reales en funciones son algo más.

**Elecciones generales y calendario**
- Hubo **6 elecciones generales** (20D-2015, 26J-2016, 28A-2019, 10N-2019, 23J-2023 y 29N-2026), con un intervalo medio de unos 2,2 años [CALC]. Las fechas de 2015-2023 son [NV].
- El 29N-2026 fue convocado por el Real Decreto 806/2026, de 5 de octubre — [Euronews](https://es.euronews.com/2026/10/08/el-otro-29-n-las-leyes-y-promesas-del-gobierno-de-coalicion-que-decaen-con-la-convocatoria). Según la prensa, Sánchez disolvió tras la caída de sus decretos de vivienda en el Congreso (nota previa del repositorio, Diagnóstico 29N).
- Resultados provisionales del 29N: PP primero con 132-135 escaños, PSOE unos 116 y Vox 51-52. PP y Vox sumarían unos 183-186, por encima de los 176 de la mayoría absoluta. A 5-12-2026 **no hay investidura**. Las fuentes no coinciden en las cifras exactas — [Euronews 29-11-2026](https://es.euronews.com/2026/11/29/el-bloque-conservador-gana-las-elecciones-en-espana-y-abre-las-puertas-del-ejecutivo-a-la-); [Diari de Tarragona](https://www.diaridetarragona.com/espana/276940/pp-vox-suman-mayoria-absoluta-183-escanos-podrian-gobernar-upn.html); [Diari Més](https://www.diarimes.com/es/actualidad/261130/psoe-pierde-5-escanos-elecciones-queda-116-peor-resultado-diez-anos_245058.html).
- Las Cortes se constituirían el 23-12-2026, según un resumen de búsqueda de una nota de octubre — [Legal Today](https://www.legaltoday.com/sin-categoria/disolucion-de-las-cortes-la-agenda-anticorrupcion-decae-pero-el-reloj-europeo-sigue-corriendo-2026-10-12/) [verificar].

**Gobiernos en minoría [NV]**
- Desde 2016 todos los gobiernos han estado en minoría:
  - Rajoy II (PP, 137 escaños).
  - Sánchez I (PSOE, 84).
  - Sánchez II (PSOE-UP, 155).
  - Sánchez III (PSOE-Sumar, unos 152).
- El último gobierno con mayoría absoluta propia fue el de Rajoy en la X legislatura (2011-2015).

**Presupuestos (BOE)**
- Leyes de PGE aprobadas, según la API del BOE consultada:

| Ejercicio | Ley | Fecha |
|---|---|---|
| 2015 | Ley 36/2014 | 26-12-2014 |
| 2016 | Ley 48/2015 | 29-10-2015 |
| 2017 | Ley 3/2017 | **27-6-2017** (tarde) |
| 2018 | Ley 6/2018 | **3-7-2018** (tarde) |
| 2021 | Ley 11/2020 | 30-12-2020 |
| 2022 | Ley 22/2021 | 28-12-2021 |
| 2023 | Ley 31/2022 | 23-12-2022 |

  **No existe ley de PGE para 2019, 2020, 2024, 2025 ni 2026.** — [BOE-A-2017-7387](https://www.boe.es/buscar/act.php?id=BOE-A-2017-7387); [BOE-A-2018-9268](https://www.boe.es/buscar/act.php?id=BOE-A-2018-9268); [BOE-A-2022-22128](https://www.boe.es/buscar/act.php?id=BOE-A-2022-22128); [API BOE](https://www.boe.es/datosabiertos/api/legislacion-consolidada)
- Los PGE de 2023 siguieron prorrogados en 2026, tercer año consecutivo. El Gobierno no presentó proyecto para 2026 — [The Objective](https://theobjective.com/espana/2025-12-23/gobierno-prorroga-ano-consecutivo-presupuestos-2023/).
- Según Economist & Jurist, la XV fue la primera legislatura completa sin proyecto de PGE y sin Debate sobre el estado de la Nación — [Economist & Jurist, 31-10-2026](https://www.economistjurist.es/?p=258588).
- Cálculo para 2015-2026 [CALC]:
  - Años con prórroga todo el ejercicio: 5 de 12 = **41,7 %**.
  - Años que empezaron sin PGE nuevos, contando los parciales de 2017 y 2018: 7 de 12 = **58,3 %**.
  - Días con presupuesto prorrogado: unos **2.187 de 4.383, el 49,9 %**.

**Decretos-ley y leyes**
- Por legislatura, según Economist & Jurist (31-10-2026), que no cita su fuente primaria:

| Legislatura | Decretos-ley | Leyes |
|---|---|---|
| Aznar VI | 85 | 220 |
| Aznar VII | 42 | 192 |
| Rajoy X | 76 | 169 |
| Tramo de Sánchez en la XII | 35 | 18 |
| XIII | 5 | 0 |
| XIV | 99 | 117 |
| XV | **57** (13 derogados y 4 pendientes en la Diputación Permanente) | **33** |

  - Desde el 1-6-2018, Sánchez suma 196 decretos-ley (181 convalidados y 15 decaídos) y 168 leyes (52 orgánicas y 116 ordinarias).
  - Sánchez acumula 15 de los 18 decretos-ley derogados desde 1979.
  - La misma tabla atribuye a "Rajoy, XI legislatura" 31 decretos-ley y 21 leyes, lo que parece un error de etiqueta: la XI (2016) apenas legisló; probablemente se refiere a la XII.

  — [Economist & Jurist](https://www.economistjurist.es/?p=258588)
- **Contraste con el BOE [CALC]**. La numeración oficial de los RDL de la XV da 6-8/2023 (3), 9 en 2024, 16 en 2025 y 1-29/2026 hasta el 6-10-2026: **57**, la misma cifra que Economist & Jurist.
  - Demócrata, con un recuento del BOE, da para la XV 12 leyes orgánicas, 21 ordinarias y 2 reformas constitucionales, es decir, 33 leyes. Coincide también — [resumen de búsqueda de Demócrata](https://www.democrata.es/elecciones-generales-espana/herramientas/balance-legislatura) (la página dio 403).
  - El máximo número oficial publicado por año en la base consolidada del BOE es:

| Año | RDL | Leyes ordinarias |
|---|---|---|
| 2018 | 28 | 9 |
| 2019 | 18 | 5 |
| 2020 | 39 | 11 |
| 2021 | 32 | 22 |
| 2022 | 20 | 39 |
| 2023 | 8 | 13 |
| 2024 | 9 | 7 |
| 2025 | 16 | 10 |
| 2026 | ≥44 (hasta el 24-11) | ≥4 |

    La base consolidada no recoge todas las normas, así que estos máximos son cotas inferiores — [API BOE](https://www.boe.es/datosabiertos/api/legislacion-consolidada).
- **Hallazgo nuevo [CALC]:** tras la disolución (5/6-10-2026) se dictaron **al menos 15 RDL** (del 30/2026 al 44/2026, hasta el 24-11-2026). Los convalida la Diputación Permanente. Un ejemplo es el RDL 44/2026, de contratos de crédito al consumo — [API BOE](https://www.boe.es/datosabiertos/api/legislacion-consolidada).
- Ratio decretos-ley/leyes por legislatura [CALC]:

| Legislatura | Ratio |
|---|---|
| Aznar VI | 0,39 |
| Aznar VII | 0,22 |
| Rajoy X | 0,45 |
| Tramo de Sánchez en la XII | 1,94 |
| XIV | 0,85 |
| **XV** | **1,73** |

- Por cursos parlamentarios: 7 RDL convalidados en 2023/24 (con 5 leyes), 16 en 2024/25 (con 18 leyes) y 21 en 2025/26 — [Onda Vasca, vía resumen de búsqueda](https://www.ondavasca.com/el-curso-politico-echa-la-persiana-bajo-minimos/). Para 2025/26 cuenta unas 10 leyes.
- En 2024 se aprobaron menos leyes que en ningún otro año de la democracia — [Vozpópuli](https://www.vozpopuli.com/espana/bloqueado-y-a-golpe-de-decreto-ley-sanchez-cierra-2024-como-el-ano-con-menos-leyes-aprobadas-de-toda-la-democracia.html). Solo he visto el titular.

**Iniciativas decaídas**
- Civio contó **305** iniciativas que decaen con la disolución, según Euronews — [Euronews 8-10-2026](https://es.euronews.com/2026/10/08/el-otro-29-n-las-leyes-y-promesas-del-gobierno-de-coalicion-que-decaen-con-la-convocatoria).
- Legal Today, citando también a Civio, da **309**: 89 proyectos y 220 proposiciones de ley — [Legal Today](https://www.legaltoday.com/sin-categoria/disolucion-de-las-cortes-la-agenda-anticorrupcion-decae-pero-el-reloj-europeo-sigue-corriendo-2026-10-12/).
- No decaen las ILP ni las iniciativas autonómicas. No encontré el recuento original de Civio.

**Mociones de censura**
- Ha habido 5 desde 1978 y solo una prosperó: Sánchez, el 1-6-2018. Las fallidas son Iglesias (2017), Abascal (2020) y Tamames/Vox (2023), además de las anteriores a 2015 [NV].
- En 2026 no se presentó ninguna. El 25-6-2026 el Congreso aprobó, por 178 votos frente a 171 (PP, Vox y Junts), una moción no vinculante que pedía a Sánchez dimitir o someterse a una cuestión de confianza. El Gobierno la ignoró. Feijóo no registró la moción de censura por no tener asegurados los votos: Junts exigía negociar con Puigdemont — [Ara](https://es.ara.cat/politica/congreso-aprueba-votos-pp-junts-sanchez-someta-cuestion-confianza_1_5779793.html); [El Independiente](https://www.elindependiente.com/espana/2026/06/26/gobierno-ignora-peticion-cuestion-confianza-admite-perplejidad-junts-nunca-sabes-hacer/amp/); [Que.es](https://www.que.es/2026/06/26/cuestion-de-confianza-sanchez-congreso/).

### Inferences
- España tiene una **mayoría negativa sin mayoría positiva**. En junio de 2026 había 178 votos para censurar en lo político, pero no para investir a un alternativo, porque la moción española es constructiva (art. 113 CE). El Gobierno sobrevivió sin capacidad de aprobar presupuestos. El voto constructivo protege la estabilidad del ejecutivo, pero no su capacidad de legislar.
- El decreto-ley funciona como **válvula de escape** de la minoría parlamentaria. La ratio se dispara en los periodos más fragmentados (tramo de 2018-2019 y XV) y en crisis como la pandemia (XIV). Su coste es la derogación: 15 RDL decaídos con Sánchez.
- Que se dicten RDL en funciones tras la disolución, al menos 15 en 2026, desplaza el control a la Diputación Permanente. Es una zona gris de rendición de cuentas.

### Gaps
- No obtuve el informe original de Civio (305 frente a 309).
- No verifiqué las fechas exactas de toma de posesión ni del cese de cada gobierno en funciones. Por eso mido hasta la investidura.
- No encontré datos oficiales del Congreso con todas las leyes por legislatura. Las cifras de Economist & Jurist no citan fuente primaria, aunque cuadran con el BOE para la XV.
- Las fechas de las mociones de censura anteriores a 2026 y los escaños de cada gobierno son [NV].

---

## 2. Comparación internacional: formación, voto constructivo, minorías con acuerdos, abstención presupuestaria, primas, art. 49.3 y prórroga presupuestaria

### Takeaway
España no es la peor en duración de las formaciones: Bélgica y Países Bajos tardan más. Su rasgo distintivo es la **combinación** de formaciones largas, **repeticiones electorales** (dos en cuatro años), minorías sin acuerdo presupuestario estable y una prórroga automática que hace el bloqueo casi gratuito para el Gobierno. Los modelos que deciden mejor sin concentrar poder resuelven ese "día después" con contratos de coalición, acuerdos presupuestarios con la oposición o una abstención institucionalizada.

### Cited Findings
**Alemania**
- La formación más larga fue la de 2017-2018: **171 días**. La de 2021 duró "solo 60 días" según taz (desde la elección del 26-9-2021 hasta la toma de posesión del 8-12-2021 son unos 73 días [NV]) — [taz](https://taz.de/Regierungsbildung/!6071416/).
- En 2025 hubo acuerdo de coalición 45 días después de la elección del 23-2-2025, y Merz tomó posesión **72 días** después de la elección. Fue elegido canciller en segunda votación, algo inédito — [ZDF](https://www.zdfheute.de/politik/deutschland/kanzlerwahl-merz-scheitern-wahlgang-100.html); [Euronews DE](https://de.euronews.com/2025/04/10/der-koalitionsvertrag-steht-uberwiegend-enttauschung-von-opposition-und-verbanden).
- Total aproximado de formaciones en 2015-2026: 171 + unos 73 + 72 ≈ **316 días**, frente a 684 en España [CALC, con la parte NV señalada]. Alemania tuvo 3 elecciones federales (2017, 2021, 2025) frente a 6 en España [NV].
- La Ley Fundamental prevé el voto de censura constructivo (art. 67 GG) y la elección del canciller por mayoría relativa en la tercera fase (art. 63.4 GG) [NV: texto constitucional conocido, no descargado]. España copió el art. 67 en su art. 113, pero no la tercera fase del art. 63.4.

**Países Bajos y Bélgica**
- Países Bajos: 225 días en 2017; en 2021 se batió el récord nacional, con más de 226 días el 29-10-2021 — [Quartz](https://qz.com/1112509/the-dutch-took-a-record-long-225-days-to-form-a-government/); [Euronews](https://www.euronews.com/2021/10/29/dutch-coalition-negotiations-set-new-record). La duración final de 2021 (unos 299 días hasta el 10-1-2022) es [NV].
- Bélgica: **541 días** (13-6-2010 a 6-12-2011), récord mundial; 589 si se cuenta desde la dimisión de Leterme. En 2019-2020 fueron unos 493 días — [Wikipedia, crisis belga 2007-11](https://wikipedia.com/wiki/2007-11_Belgian_political_crisis); [Guinness](https://www.guinnessworldrecords.com/world-records/96893-longest-time-without-a-government-in-peacetime); [Yahoo/AFP](https://sg.news.yahoo.com/belgium-set-appoint-government-493-110507154.html).
- La región de Bruselas igualó los 541 días en 2025-2026 — [VRT](https://www.vrt.be/vrtnws/nl/2025/11/28/formatie-brussel-record-541-dagen/); [Belga](https://www.belganewsagency.eu/brussels-equals-government-formation-record-protest-against-continuing-deadlock).
- Diferencia clave: en Bélgica y Países Bajos un gobierno en funciones gestiona sin repetir elecciones. No hay plazo constitucional que fuerce la disolución como el art. 99.5 CE [inferencia; NV en el detalle jurídico].

**Nórdicos: minorías con acuerdos**
- Los gobiernos en minoría son más de un tercio de los gabinetes formados en Europa occidental, desde 1945, en parlamentos sin mayoría de un solo partido — [Minority government, Wikipedia](https://en.wikipedia.com/wiki/Minority_cabinet) (secundaria). La obra de referencia es [Strøm, "Minority Governments in Western Democracies", BJPolS](https://www.cambridge.org/core/journals/british-journal-of-political-science/article/minority-governments-in-western-democracies/AA4A5CC010F66A6BD53A899DA3CE4F06).
- Dinamarca tiene la mayor frecuencia de gobiernos en minoría del mundo. No se exige voto de investidura: rige el parlamentarismo negativo — [Wikipedia](https://en.wikipedia.com/wiki/Minority_cabinet); [The Local DK, 14-11-2026](https://www.thelocal.dk/20261114/inside-denmark-politicians-elsewhere-could-learn-something-from-danes-on-negotiating).
- Suecia ha estado gobernada por gabinetes en minoría más del 70 % del periodo de posguerra — [blog de Politics Oxford](https://blog.politics.ox.ac.uk/?p=18673) (es un blog, no un estudio revisado).
- Otro capítulo describe Dinamarca como modelo de "politics of compromise and minority government governance" — [MZES Mannheim](https://www.mzes.uni-mannheim.de/en/publications/details/denmark-the-politics-of-compromise-and-minority-government-governance).

**Portugal**
- El gobierno minoritario de Montenegro aprobó el **OE 2025** el 29-11-2024 con la **abstención del PS**. El PS obtuvo a cambio más subida de pensiones y aceptó la rebaja del IRC del 21 % al 20 % — [RTP](https://www.rtp.pt/noticias/economia/orcamento-do-estado-para-2025-aprovado-em-votacao-final-global-com-abstencao-do-ps_e1618224); [ECO](https://eco.sapo.pt/2024/11/29/orcamento-do-estado-para-2025-aprovado-com-a-ajuda-do-ps/).
- El **OE 2026** salió igual en noviembre de 2025, de nuevo con abstención del PS — [Renascença](https://rr.pt/noticia/politica/2025/11/27/governo-e-cds-isolados-abstencao-do-ps-viabiliza-orcamento-do-estado-na-votacao-final-global/449598/).
- El Gobierno cayó en marzo de 2025 por una moción de confianza y hubo elecciones en mayo de 2025 [NV]. La abstención presupuestaria no garantiza estabilidad general.

**Grecia: prima al ganador**
- La Ley de 2020 da 20 escaños extra al partido que supere el 25 %, uno más por cada 0,5 puntos, hasta un máximo de 50 al llegar al 40 %. Con alrededor del 38 % se obtiene mayoría absoluta (151 de 300) — [International IDEA](https://idea.int/node/150264); [Wikipedia, Elections in Greece](https://en.wikipedia.org/wiki/Elections_in_Greece).
- En mayo de 2023 se votó sin prima, porque la reforma de 2016 la había suprimido, y no hubo gobierno. En junio de 2023 se repitió ya con prima y Nueva Democracia obtuvo mayoría — [Wikipedia, junio 2023](https://en.wikipedia.org/wiki/June_2023_Greek_parliamentary_election). Es decir, la prima también costó una repetición electoral.

**Italia**
- XIX legislatura, a 13-9-2026: **141 decretos-legge** y 351 leyes, de las cuales 120 son leyes de conversión de decretos — [Camera dei deputati](https://temi.camera.it/leg19/temi/la-produzione-normativa-nella-xix-legislatura.html).
- Ratio [CALC]: 0,40 DL por ley total y 0,62 DL por ley no de conversión.
- Openpolis: desde la XIII legislatura, el 25,6 % de las leyes están ligadas a decretos — [Il Sole 24 Ore](https://en.ilsole24ore.com/art/caso-decreti-ipotecato-256percento-leggi-parlamento-una-punta-50percento-nell-attuale-legislatura-AFM0j1fB).

**Francia (art. 49.3)**
- Borne lo usó 23 veces: 11 en 2022-2023 y 12 entre septiembre y diciembre de 2023.
- Bayrou lo activó el 3-2-2025 en los presupuestos de 2025.
- Lecornu lo activó el 20 y el 23-1-2026 en la ley de finanzas de 2026.
- Desde 2008 solo puede usarse en un texto por sesión, salvo las leyes de finanzas y de la seguridad social.

  — [Vie publique](https://www.vie-publique.fr/node/19494)
- Totales históricos discrepantes: 89 a 2023 según Statista y "la 102ª vez" en octubre de 2023 según otra fuente — [Statista](https://www.statista.com/statistics/1648963/use-article-49-3-france-since-1958).

**Prórroga presupuestaria automática**
- España prorroga automáticamente los PGE del año anterior (art. 134.4 CE) [NV: texto conocido].
- Otros sistemas [NV]: Alemania tiene gestión provisional limitada (art. 111 GG); Bélgica, doceavas provisionales; Italia, *esercizio provvisorio* de hasta 4 meses (art. 81 Cost.); Estados Unidos, cierre (*shutdown*) sin ley.
- No encontré un estudio comparado que mida en Europa el efecto del "punto de reversión" presupuestario sobre la duración de los bloqueos.

**Reino Unido**
- No investigado en esta ronda. En el sistema mayoritario, el gobierno se forma en días y el presupuesto se aprueba por mayoría [NV].

### Inferences
- La duración de la formación por sí sola no predice el mal gobierno: Bélgica y Países Bajos tardan más que España, pero sus formaciones producen contratos de coalición detallados y gobiernos que suelen durar.
- El problema específico de España es triple:
  1. El art. 99.5 convierte el bloqueo en repetición electoral.
  2. La prórroga automática quita urgencia a pactar presupuestos.
  3. No hay una cultura de acuerdos de "confianza y presupuesto" con la oposición, como en los nórdicos o en Portugal.
- La prima griega desbloquea a costa de la proporcionalidad, y en la transición también necesitó una repetición.

### Gaps
- No encontré un conjunto de datos comparado (ERDDA o ParlGov) con la duración media de las formaciones por país.
- No verifiqué la duración final de 2021 en Países Bajos ni el detalle legal de las prórrogas presupuestarias en otros países.
- No obtuve datos de acuerdos presupuestarios suecos ni daneses recientes. Una búsqueda de Reuters sugiere que en Suecia un gobierno en minoría no logró aprobar presupuesto en algún momento (sin fecha).
- Reino Unido: sin datos propios.

---

## 3. Reformas propuestas en España para desbloquear y evidencia sobre sus efectos

### Takeaway
Las propuestas se agrupan en cuatro familias:
1. **Investidura** (art. 99): mayoría simple automática en segunda vuelta o investidura del más votado.
2. **Prima al ganador**, que choca con el art. 68.3 CE.
3. **Presupuestos**: disolución tras dos prórrogas (PP) o presupuestos plurianuales.
4. Plazos.

Ninguna se ha tramitado. Hay evidencia comparada de que el parlamentarismo negativo y los votos de mayoría relativa facilitan formar gobierno, pero **no** de que mejoren la capacidad de aprobar leyes y presupuestos.

### Cited Findings
- **Sánchez (investidura de 2019 y PSOE 2021):** pacto de Estado para reformar el art. 99 de modo que, en segunda votación, baste ser la lista más votada, con opciones de voto limitadas a "sí" o "abstención". En 2021 el PSOE propuso permitir varios candidatos simultáneos. Exige 3/5 de cada Cámara (210 diputados) — [OKDiario](https://okdiario.com/espana/sanchez-ofrece-reformar-articulo-99-constitucion-evitar-futuros-bloqueos-4395982); [elDiario.es](https://www.eldiario.es/politica/psoe-sistema-investidura-futuros-bloqueos_1_3582322.html); [Noticias de Navarra 2021](https://www.noticiasdenavarra.com/politica/2021/07/24/psoe-propone-reformar-constitucion-evitar-2127804.amp.html); [Moncloa.com](https://www.moncloa.com/sanchez-escanos-reforma).
- **Doctrina académica:** se ha propuesto reformar el art. 99.5 CE (Giménez Gluck, *Revista de Derecho Político*, 2017; Mateos y de Cabo, 2017) — [UNED, RDP](https://revistas.uned.es/index.php/derechopolitico/article/download/19313/16198/37788); [vLex, "El bloqueo, evitable..."](https://vlex.es/vid/bloqueo-evitable-formacion-gobierno-717174861).
- **Propuesta del PP (septiembre de 2025):** reforma de la Constitución y de la Ley General Presupuestaria para que, tras dos prórrogas consecutivas, se disuelvan las Cortes y se convoquen elecciones antes de una tercera prórroga — [Ara](https://es.ara.cat/politica/pp-llevara-pedro-sanchez-tc-no-presentar-presupuestos_1_5531897.html); [Iustel](https://www.iustel.com/diario_del_derecho/noticia.asp?ref_iustel=1271340).
  - Iustel la considera "demasiado inconcreta".
  - Génova eximió a sus barones autonómicos de aplicarla — [El Independiente](https://www.elindependiente.com/espana/2025/10/23/genova-exime-a-sus-barones-autonomicos-de-convocar-elecciones-aun-sin-dos-presupuestos/amp/).
  - Sánchez respondió que seguiría con presupuestos prorrogados sin adelantar elecciones, aunque finalmente disolvió en octubre de 2026 por otro motivo.
- **Prima al ganador y art. 68 CE:**
  - El art. 68.3 exige "criterios de representación proporcional" en cada circunscripción, y el art. 68.1 limita el Congreso a 300-400 diputados.
  - Los expertos consultados por Ara advierten que regalar escaños a la lista más votada "rompe con las exigencias del artículo 68" — [Ara](https://es.ara.cat/politica/muro-constitucional-feijoo-plus-diputados-imposible-reformar-carta-magna_1_5784156.html).
  - Un grupo de la Universidad de Granada calcula que una prima de gobernabilidad con trato equitativo exigiría unos 70 escaños más y superaría el máximo de 400 — [UGR](https://www.ugr.es/~sistemaelectoral/constitucion.htm).
  - Conclusión: requiere reforma constitucional. El art. 68 está en el Título III, así que basta el procedimiento del art. 167, no el del 168 [NV en esta sesión; ver la nota de viabilidad jurídica previa].
- **Efecto observado de la prima griega:** produjo una mayoría absoluta en junio de 2023, tras una elección fallida sin prima en mayo de 2023 — [Wikipedia](https://en.wikipedia.org/wiki/June_2023_Greek_parliamentary_election).
- **Consejos fiscales:** la AIReF ya existe. En junio de 2026 denunció el uso del Fondo de Contingencia para cubrir créditos infradotados por la prórroga, y advirtió de que la falta de proyecto y de objetivos de estabilidad limita sus informes — [El Español, 17-6-2026](https://www.elespanol.com/invertia/economia/macroeconomia/20260617/gobierno-usa-fondo-emergencias-tapar-agujeros-prorroga-presupuestaria-airef/1003744289458_0.html).
- **Modificación de los PGE prorrogados por decreto-ley:** el Gobierno modificó los PGE 2023 prorrogados mediante un decreto anticrisis en marzo de 2026 — [El Español](https://www.elespanol.com/espana/politica/20260323/sanchez-usa-decreto-anticrisis-modificar-presupuestos-prorrogados-gastar-sin-control-congreso/1003744179777_0.amp.html).

### Inferences
- **Investidura por mayoría relativa o del más votado:** habría evitado probablemente las repeticiones de 2016 y 2019, porque en ambos casos había un candidato más votado (Rajoy y Sánchez) [inferencia contrafactual]. Pero habría investido gobiernos todavía más minoritarios, sin mayoría para legislar. Desplaza el bloqueo de la investidura al presupuesto. En 2016 y en 2020, de hecho, la investidura salió por mayoría simple en la segunda votación.
- **Disolución tras dos prórrogas (PP):** introduce un coste al bloqueo presupuestario, un incentivo a pactar o a devolver la decisión al votante. Con la regla vigente, habría forzado elecciones antes de 2026, es decir, a finales de 2025 [inferencia]. Riesgos:
  - Puede multiplicar elecciones en un sistema que ya tuvo 6 en 11 años.
  - Da a la oposición un veto para provocarlas: bloquear dos presupuestos equivale a disolver.
  - Una alternativa menos drástica sería una cuestión de confianza obligatoria ligada al presupuesto [propuesta analítica, no verificada en la literatura española].
- **Presupuestos plurianuales o marcos de gasto vinculantes:** reducirían el coste de la prórroga al dejar el gasto plurianual ya aprobado. No encontré evidencia empírica específica.

### Gaps
- No encontré el texto formal de la propuesta del PP registrado en el Congreso.
- No encontré estudios empíricos que midan el efecto de las reglas de investidura (positiva frente a negativa) sobre la duración de las formaciones. Existe literatura sobre el parlamentarismo negativo (Bergman; Cheibub, Martin y Rasch) que no consulté.
- Tampoco encontré propuestas concretas españolas de presupuesto plurianual ni de plazos de investidura más cortos.

---

## 4. Costes de la inestabilidad: AIReF, Banco de España, Funcas, academia y EPU

### Takeaway
El coste fiscal **directo** de la prórroga parece pequeño. Funcas habla de "freno menor al gasto" con la recaudación ajustando el déficit. Los costes reales son de **calidad y control**: modificaciones opacas, uso del Fondo de Contingencia, decretos-ley y menor capacidad de reforma. Hay evidencia del Banco de España de que la incertidumbre de política económica reduce la inversión empresarial. **No encontré ninguna cifra oficial que cuantifique en euros el coste total de la prórroga o de los gobiernos en funciones.**

### Cited Findings
- **Funcas:** la prórroga habría sido un freno menor a la expansión del gasto, y la recaudación estaría permitiendo ajustar el déficit. Las perspectivas para los PGE 2026 "tampoco son favorables" — [Funcas](https://www.funcas.es/descargar/227230/).
- **AIReF (junio de 2026):** uso del Fondo de Contingencia para gastos previsibles por la prórroga; elevado número de modificaciones que complica la trazabilidad; previsión de déficit de 2026 del 2,8 % del PIB — [El Español](https://www.elespanol.com/invertia/economia/macroeconomia/20260617/gobierno-usa-fondo-emergencias-tapar-agujeros-prorroga-presupuestaria-airef/1003744289458_0.html).
- **Banco de España, Informe Anual 2025 (18-6-2026):** critica la falta de una estrategia fiscal detallada a medio plazo. Advierte de riesgos en la confianza, la ejecución de fondos europeos y los nuevos planes de inversión — [El Independiente](https://www.elindependiente.com/economia/2026/06/19/banco-espana-critica-sanchez-siga-explicar-pagara-nuevo-gasto-publico-impuestos-deuda/amp/); [Congreso DAEP, nota del primer semestre de 2026](https://www.congreso.es/docu/docum/NewsletterDAEP1semestre2026_amp.pdf). No vi el pasaje original.
- **Evidencia académica sobre EPU:**
  - Dejuán y Ghirelli (BdE, DT 1848; *SERIEs* 2021): la incertidumbre de política económica reduce la inversión empresarial en España (1998-2014), sobre todo en empresas vulnerables — [UPF repositori](https://repositori.upf.edu/items/0bdd28b3-eef2-4813-8827-87ad480d4e34/full); [BdE](https://www.bde.es/wbe/en/publicaciones/analisis-economico-investigacion/documentos-trabajo/policy-uncertainty-and-investment-spain.html).
  - Ghirelli, Pérez y Urtasun (*Economics Letters*, 2019): nuevo índice EPU para España; los shocks de incertidumbre reducen significativamente el PIB y el consumo — [BdE](https://www.bde.es/wbe/en/publicaciones/analisis-economico-investigacion/documentos-trabajo/new-economic-policy-uncertainty-index-for-spain.html).
  - Castaño, Farinós e Ibáñez (2024): siete elecciones generales en 2002-2019; la incertidumbre política no se resuelve tras las elecciones — [Springer](https://link.springer.com/10.1007/s10058-024-00353-1).
- **Índice EPU de España (FRED, Baker-Bloom-Davis):** 221,6 en enero de 2026 y 173,4 en febrero de 2026 — [FRED SPEPUINDXM](https://fred.stlouisfed.org/series/SPEPUINDXM). No obtuve la serie completa.
- **2016:** S&P Global señaló que el PIB no mostró un daño evidente por la falta de gobierno, aunque las encuestas PMI recogían retrasos de clientes e inversión más cauta — [S&P Global](https://www.spglobal.com/marketintelligence/en/mi/research-analysis/04052016-Economics-New-election-called-amid-signs-of-political-uncertainty-affecting-the-Spanish-economy.html).
- **Coste directo de repetir elecciones:**
  - Presupuesto de Interior para el 10N de 2019: 138,96 M€; coste total estimado de unos 170,4 M€ con subvenciones — [Maldita](https://maldita.es/maldita-te-explica/cuanto-van-a-costar-las-nuevas-elecciones-como-seran-y-cuanto-han-costado-los-cinco-meses-sin-gobierno/).
  - El 29N-2026 superaría los 270 M€ — [Euronews, 8-10-2026](https://es.euronews.com/2026/10/08/elecciones-espana-presupuesto-superara-270-millones) (solo vi el titular).
  - Unos 140 M€ equivalen al 0,04 % del presupuesto — [Xataka](https://www.xataka.com/magnet/como-caras-elecciones-poco-sus-140-millones-solo-suponen-0-04-presupuesto).

### Inferences
- El coste visible (elecciones, déficit) es modesto. El coste relevante es de oportunidad: reformas no hechas, como las 305-309 iniciativas decaídas, inversión pospuesta por la incertidumbre y menor control parlamentario del gasto, ejercido vía decreto y modificaciones. El contrafactual no está cuantificado.
- La paradoja es que la prórroga funciona como "estabilizador automático" del déficit: congela el gasto nominal. Eso reduce el coste fiscal aparente y, a la vez, el incentivo a pactar.

### Gaps
- No hay cifra de AIReF, Banco de España ni Funcas del coste en PIB de los presupuestos prorrogados o de los gobiernos en funciones.
- No obtuve la serie EPU de 2015-2026 para comparar los picos de 2016, 2019 y 2023 con los de otros países.
- No encontré un estudio que aísle el efecto de las formaciones largas sobre la inversión en España.

---

## 5. Indicadores comparados de capacidad de gobierno (SGI, WGI, V-Dem, OCDE)

### Takeaway
España está en la **mitad alta** de los indicadores de capacidad: puesto 11 en "Governing with Foresight" del SGI 2024 y unos 75-76 sobre 100 en eficacia gubernamental del WGI. Sale peor en rendición de cuentas (puesto 17 en SGI) y en construcción de consensos (14). La debilidad no es tanto administrativa como de **consenso político**.

### Cited Findings
- **Bertelsmann SGI 2024, España:**

| Pilar | Puesto | Categorías |
|---|---|---|
| Governing with Foresight | **#11** | Coordinación #12; Consensus-Building #14; Sensemaking #11 |
| Democratic Government | #17 | Rendición de cuentas vertical #16, diagonal #20, horizontal #17 |
| Sustainable Policymaking | #7 | |

  - La página no da el tamaño de la muestra; el SGI suele cubrir los países de la OCDE y la UE [NV].
  - Sobre coordinación, el informe dice que la inexperiencia con coaliciones causó problemas de coordinación en 2022-2023 y que la fragmentación ha obstaculizado los nombramientos judiciales.

  — [SGI 2024 Spain](https://sgi-network.org/2024/Spain); [informe PDF](https://sgi-network.org/docs/2024/country/SGI2024_Spain.pdf)
- **SGI 2016:** España era 12ª en "executive capacity" — [SGI 2016](https://sgi-network.org/2016/Spain) (vía resumen de búsqueda).
- **WGI, Government Effectiveness (Banco Mundial):** 76,2 sobre 100 en 2024 según un agregador; 75,5 en 2025, puesto 34 de 205 — [Banco Mundial, GOV_WGI_GE_SC](https://data.worldbank.org/indicator/GOV_WGI_GE_SC?locations=ES); [geofactbook](https://geofactbook.com/countries/spain/government-effectiveness-index) (agregador; verificar en el Banco Mundial).
- **OCDE, Government at a Glance 2025:** existe ficha de país — [OCDE](https://www.oecd.org/en/publications/government-at-a-glance-2025-country-notes_da3361e1-en/spain_57f4ebd0-en.html). No extraje cifras.
- **V-Dem:** no consultado.

### Inferences
- Los indicadores de capacidad administrativa (WGI, coordinación del SGI) no captan bien el bloqueo legislativo y presupuestario. La caída de España es más visible en "consensus-building" y en rendición de cuentas que en eficacia.

### Gaps
- Faltan los puestos de Alemania, Países Bajos, Dinamarca y Portugal en el SGI 2024, el percentil WGI exacto del Banco Mundial (descarga de govindicators.org) y los datos de V-Dem y de la OCDE. No los extraje por el límite de búsquedas.

---

## 6. Rapidez frente a control: Lijphart, Fukuyama y Tsebelis

### Takeaway
La literatura sugiere que no hay que elegir entre decidir rápido y dispersar poder si el sistema **reduce los jugadores con veto en la fase de decisión, pero mantiene el control ex post**: investidura fácil o parlamentarismo negativo, voto constructivo, acuerdos de coalición o presupuestarios explícitos, consejos fiscales y tribunales independientes, y transparencia. Lo que España combina hoy es lo contrario: una investidura difícil, un ejecutivo blindado una vez investido y control parlamentario débil sobre el decreto y la prórroga.

### Cited Findings
Referencias bibliográficas canónicas. No descargué los textos; las ideas son de conocimiento académico estándar [NV en citas literales]:
- **Lijphart, *Patterns of Democracy* (1999; 2.ª ed. 2012):** las democracias de consenso (proporcionales, multipartidistas, de coalición) obtienen resultados macroeconómicos similares a las mayoritarias y mejores en representación y bienestar ("kinder, gentler") — [Yale University Press](https://yalebooks.yale.edu/book/9780300172027/patterns-of-democracy/).
- **Tsebelis, *Veto Players* (2002):** cuantos más jugadores con veto y más distancia ideológica entre ellos, mayor estabilidad de las políticas y menor capacidad de cambiarlas. Prevé además más protagonismo del ejecutivo y de los jueces y burocracias — [Princeton University Press](https://press.princeton.edu/books/paperback/9780691099897/veto-players).
- **Fukuyama, *Political Order and Political Decay* (2014):** "vetocracy" en EE. UU. por la acumulación de vetos; defiende sistemas parlamentarios con gobierno capaz y frenos sobre todo ex post (ley y rendición de cuentas) — [FSG/Macmillan](https://us.macmillan.com/books/9780374535629/politicalorderandpoliticaldecay).
- **Strøm (1984/1990):** los gobiernos en minoría son racionales y pueden ser eficaces cuando la oposición influye desde comisiones fuertes — [BJPolS](https://www.cambridge.org/core/journals/british-journal-of-political-science/article/minority-governments-in-western-democracies/AA4A5CC010F66A6BD53A899DA3CE4F06).
- **SGI 2024:** "consensus-building", donde España es 14ª, es la categoría que distingue a los nórdicos y a Alemania en capacidad de gobierno — [SGI](https://www.sgi-network.org/2024/Spain/Consensus-Building) (página de la categoría; los puestos de otros países no se verificaron).

### Inferences
- **Aplicación a España, con datos de las secciones 1-5:**
  1. El número de jugadores con veto **partidistas** ha crecido. Los socios de investidura en la XV incluían a 7-8 partidos [NV]. El Gobierno respondió con el decreto-ley (ratio de 1,73) y con la prórroga presupuestaria, que según Tsebelis es la vía del ejecutivo cuando el legislativo se bloquea.
  2. Eso concentra poder sin decisiones más duraderas: 15 RDL derogados y 305-309 iniciativas decaídas.
- **Combinación más prometedora según la evidencia reunida:**
  - (a) Investidura de mayoría relativa o negativa, para cortar las repeticiones.
  - (b) Mantener el voto constructivo del art. 113.
  - (c) Un incentivo a pactar presupuestos: plurianualidad, un punto de reversión menos cómodo para el ejecutivo o una cuestión de confianza ligada al presupuesto.
  - (d) Límites y control reforzado del decreto-ley, sobre todo en funciones.
  - (e) Más peso de la AIReF y de la transparencia en las modificaciones presupuestarias.

  Todo es [inferencia]. No hay estudio que evalúe este paquete en España.
- **Lo que la evidencia desaconseja para no sacrificar control:** primas grandes de mayoría (la griega llega a 50 de 300 escaños), porque convierten un 38 % de votos en mayoría absoluta.

### Gaps
- No encontré estudios empíricos que comparen directamente la "productividad legislativa" de las democracias de consenso frente a las mayoritarias con datos posteriores a 2015.
- No consulté la literatura sobre parlamentarismo negativo (Bergman; Cheibub, Martin y Rasch, 2015) ni sobre los acuerdos de coalición (Müller y Strøm). Serían las referencias para sustentar la recomendación (a).
