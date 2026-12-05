# Cuantificación del efecto esperado de medidas anticorrupción en España (a 5-dic-2026)

Nota metodológica: ~33 búsquedas/lecturas. Complementa (no repite) "Mejor modelo político para España/anticorrupcion.md" y "anticorrupcion_exitos_y_control_espana.md" (Olken, Ferraz-Finan, casos Singapur/HK/Georgia/Rumanía/Ucrania, GRECO, CE 2026, CPI 55). Las webs de hacienda.gob.es (OIReScon, nota Verifactu) devolvieron 503/conexión reiniciada: las cifras de OIReScon proceden de un resumen secundario (Pixelware) que cita el módulo exacto; deben recontrastarse. Script de cálculo: `/tmp/claude-0/-home-user-lucia-study-app/54b369fb-1327-5fa6-a42a-f56c36e4550e/scratchpad/scripts/anticorrupcion_calc.py` (ejecutado con `python3 -I`). Etiquetas: **[causal]** = diseño experimental/cuasi-experimental; **[correlacional]** = comparación entre países o antes/después sin contrafactual; **[no verificado]** = no se pudo leer la fuente primaria.

## 1. Contratación pública en España: volumen, competencia y sobrecoste

### Takeaway
España compra por valor de unos 196.000 M€/año (11,6 % del PIB, OCDE), y la parte registrada en plataformas (sin contratos menores) es de 113.091 M€ en 2024. En 2024 tuvo un 33 % de procedimientos con un único licitador, frente al 28 % del país mediano de la UE. La cifra de la CNMC ("hasta 25 %, 4,6 % del PIB, 47.500 M€") **no es una estimación propia**: es un porcentaje de Transparency International sobre casos de corrupción, aplicado mecánicamente al 18,5 % del PIB. Debe usarse como techo retórico, nunca como ahorro esperado.

### Cited Findings
- **Volumen (OCDE):** España gastó en contratación el 11,6 % del PIB en 2021, frente al 12,9 % de media de la OCDE. La media de la OCDE fue del 12,7 % en 2023. Un extracto de datos atribuye a España un 12,17 % en 2023, pero su formato es ambiguo **[no verificado]**. — [OCDE GaaG 2023, nota de España](https://oecd.org/publication/government-at-a-glance/2023/webbooks/dynamic/gov-at-a-glance-country-notes/a91a38d3/pdf/spain.pdf); [OCDE GaaG 2025](https://www.oecd.org/en/publications/2025/06/government-at-a-glance-2025_70e14c6c/full-report/size-of-public-procurement_6979cd47.html)
- **PIB 2025:** 1.690.012 M€ a precios corrientes (revisión de la CNA, 18-sep-2026). — [INE](https://www.ine.es/dyngs/Prensa/CNA2025.htm)
- **OIReScon, IAS 2025 (Módulo I, cifras de 2024):**
  - Total licitado: 206.242 expedientes por 113.091,40 M€ (presupuesto base de licitación). Abierto: 87.103 expedientes (42,23 %) y 86.537,84 M€ (76,52 %). Negociado sin publicidad: 18.645 expedientes (9,04 %) y 8.907,96 M€ (7,88 %). Abierto simplificado: 62.773 expedientes (30,44 %) y 6.644,14 M€ (5,88 %).
  - Excluido el negociado sin publicidad, el 40,69 % de las adjudicaciones tuvo un único licitador, que suponen el 28,90 % del importe (unos 20.025 M€). Por ámbito: estatal 43,99 %, autonómico 42,76 % y local 37,32 %.
  - Los contratos menores no están incluidos.
  - Fuente: resumen secundario de [Pixelware](https://pixelware.com/institutodecontratacion/claves-para-licitar/), que cita el [IAS 2025, Módulo I](https://www.hacienda.gob.es/RSC/OIReScon/informe-anual-supervision-2025/ias2025-modulo1.pdf). El original no se pudo descargar (error 503) **[pendiente de recontrastar]**.
- **Media de licitadores:** 2,94 en 2024 según Infocifras. El módulo de 2024 (datos de 2023) da una media de 3,73 en el procedimiento abierto, con mediana de 2. — [Boletín de contratación del Gobierno de Canarias, feb-2025](https://www3.gobiernodecanarias.org/aplicaciones/gestionconocimiento/_recursos/boletines/boletin-contratacion-febrero-2025/index.html) (cifra tomada del resumen de búsqueda)
- **Single Market Scoreboard 2024 (España frente a la UE):**

  | Indicador | España | UE |
  |---|---|---|
  | Licitador único | 33 % | 28 % |
  | Sin convocatoria | 8 % | 6 % |
  | Tasa de publicación en TED | 3,2 % del PIB | 5,8 % |
  | Adjudicado solo por precio | 19 % | 54 % |
  | Plazo de decisión | 110 días | 74 días |
  | Pymes adjudicatarias | 55 % | 71 % |

  La "media UE" es el país típico, de rango medio. El semáforo marca en rojo un licitador único por encima del 20 % y en verde por debajo del 10 %. Alemania tiene un 20 %. En la edición de datos 2023, la media UE aparecía como 38 %, así que las medias no son comparables entre ediciones. — [Single Market Scoreboard, España](https://single-market-scoreboard.ec.europa.eu/index.php/countries/spain_en)
- **Discrepancia entre fuentes:** OIReScon da 40,69 % de licitador único (sobre adjudicaciones registradas en plataformas españolas) y el Scoreboard da 33 % (sobre contratos publicados en TED, por encima de los umbrales UE). Son universos distintos.
- **Contratos menores (muestra):** en el área de gasto 2 de los PGE de 2024, 4.590 de 6.207 contratos (73,9 %) fueron menores, pero solo supusieron 23,27 M€ de 450,6 M€ (5,1 % del gasto). Además:
  - En 104 de 221 contratos fiscalizados (47,06 %) se usó la figura del contrato menor de forma inadecuada.
  - En 81 de 260 (31,15 %) se pidió presupuesto solo al adjudicatario.
  - Fuente: [Tribunal de Cuentas, Informe n.º 1.670, aprobado el 26-feb-2026](https://www.eldebate.com/uploads/files/2026/03/03/I1670.pdf)
- **CNMC, método de la cifra 25 % / 4,6 % del PIB:** el informe PRO/CNMC/001/15 (5-feb-2015) dice textualmente que "en ausencia de presión concurrencial se pueden originar desviaciones medias, al alza, del 25 %", lo que "podría implicar hasta un 4,6 % del PIB anual, aproximadamente 47.500 millones de euros/año". La nota 10 aclara: "Transparencia Internacional estima en este porcentaje el daño derivado de la presencia de casos de corrupción en la contratación pública". La base es un peso de la contratación del 18,5 % del PIB (el mismo informe da también 15,5 %, y la OCDE 13-20 %). — [CNMC, PRO/CNMC/001/15](https://cnmc.es/file/123729/download)
  - Comprobado en el PDF: 25 % × 18,5 % ≈ 4,6 %. Es decir, aplica a toda la contratación el sobrecoste observado en casos de corrupción.
  - Las notas previas ya recogían la variante de 2017 (40.000-48.000 M€).
- **Estimación UE alternativa (PwC/Ecorys para la OLAF, 2013):**
  - Coste directo de la corrupción del 3 % al 4,4 % del valor total de la contratación en 5 sectores de 8 Estados miembros, es decir, 1.400-2.200 M€ en 2010.
  - En los casos probados de corrupción o "grises", la pérdida fue del 18 % del presupuesto de esos proyectos (13 % atribuible a corrupción).
  - Fuentes: [Consultancy.uk](https://www.consultancy.uk/news/487/pwc-and-ecorys-a-lot-of-corruption-in-public-procurement); [folleto en francés](https://ds1.static.rtbf.be/article/pdf/brochure_fr-1381140979.pdf); [informe completo](https://dspace.library.uu.nl/bitstream/handle/1874/309580/identifying_reducing_corruption_in_public_procurement_en.pdf?sequence=1). El texto íntegro no se leyó **[parcialmente verificado]**.

### Inferences
- El 25 % de TI se refiere a contratos ya corruptos. Extrapolarlo a todo el gasto infla el resultado en un orden de magnitud. Una cota más defendible del coste de corrupción en contratación es aplicar el 3-4,4 % de PwC al licitado registrado: unos 3.400-5.000 M€/año (cálculo del script). Si se aplica al gasto total de la OCDE, sale unos 5.900-8.600 M€ **[cálculo propio]**.
- El rasgo diferencial de España no es el licitador único (+5 pp frente a la UE), sino el criterio de adjudicación (19 % frente a 54 % solo por precio) y la escasa publicación en TED (3,2 % frente a 5,8 % del PIB). Ambos amplían la discrecionalidad.

### Gaps
- No se obtuvo el volumen total anual de contratos menores en España (módulo 10 del IAS 2025 inaccesible).
- No se pudo leer el original del IAS 2025: el resumen ejecutivo devolvió error 503.
- No se encontró ninguna estimación econométrica española de la prima de precio por licitador único. Tampoco el porcentaje de prima en los papers del FMI (WP/22/94) ni del Banco Mundial sobre el método Fazekas.

## 2. Efecto de cada medida: estimación con rango y fuente, y traducción a € para España

### Takeaway
Las medidas con efecto causal mejor medido son tres: las auditorías aleatorias publicadas, la mayor competencia en licitaciones y la facturación electrónica. Las agencias anticorrupción, los registros de lobbies, la independencia fiscal y las declaraciones de patrimonio solo tienen evidencia correlacional, así que su traducción a € es ilustrativa y no se suma al total.

### Cited Findings
**(a) Contratación electrónica abierta (ProZorro y otros)**
- ProZorro (Ucrania), según la KSE (2022), comparando compras por licitación con compras no competitivas en 40 grupos de bienes:
  - Ahorro superior al 5 % en las licitaciones y superior al 10 % en el "mercado ProZorro", con un rango del 1 % al 20 % según el mercado.
  - El propio informe advierte que la eficacia en ahorro "no está confirmada".
  - **[correlacional]** — [KSE](https://kse.ua/about-the-school/news/the-prozorro-impact-what-real-savings-an-electronic-system-delivers-policy-brief/)
- CGD (Kovalchuk, Kenny y Snyder, 2019): "cierta evidencia" de más licitadores, ahorro y plazos más cortos, pero la atribución a ProZorro frente al resto de reformas de 2015 es dudosa. — [CGD](https://www.cgdev.org/publication/examining-impact-e-procurement-ukraine)
- Open Contracting Partnership: ahorro medio en torno al 9,7 % en licitaciones con más competencia. El método no tiene en cuenta las modificaciones de contrato y usa presupuestos estimados que son manipulables. — [OCP 2017](https://www.open-contracting.org/2017/04/19/learning-insights-measuring-results-ukraine/)
- KONEPS (Corea) y ChileCompra: sin búsqueda propia en esta ronda **[gap]**.

**(b) Más licitadores por concurso (elasticidad precio-licitadores)**
- Dinamarca (más de 2.000 licitaciones): el precio baja entre un 2,5 % y un 3 % por cada oferta adicional, con un efecto mucho mayor cuando hay pocas ofertas. — [KFST](https://kfst.dk/media/bmgjjy3w/the-impact-of-competition-for-public-contracts-on-public-finances.pdf)
- Finlandia (subastas de 2017-2025, working paper de 2026): pasar de un licitador a dos o más se asocia a un coste un 15 % menor, y añadir un solo licitador a una subasta de oferta única, a un 9 % menos. Sin revisión por pares. — [KKV 2026-01](https://www.kkv.fi/uploads/sites/2/2026-01-working-papers-are-we-paying-too-much-the-cost-of-low-competition-in-public-procurement.pdf)
- República Checa (790 contratos abiertos): −3,04 % por cada licitador. Eslovaquia: −2,85 %. Obras checas: −2,19 %. Iimi (2006): un aumento del 1 % en candidatos reduce el precio un 0,2 %. — [Stehlík et al.](https://www.sav.sk/journals/uploads/0514113504%2018%20Stehlik%20+%20RS.pdf)
- La mayoría de estas cifras son correlaciones dentro de un país con controles. Hay endogeneidad, porque los contratos atractivos atraen a más licitadores.
- CNMC (2019, recogido en las notas previas): haber abierto todos los procedimientos habría ahorrado al menos 1.700 M€ en 2012-2016, unos 340 M€/año.

**(c) Auditorías aleatorias y publicación**
- Avis, Ferraz y Finan (JPE 2018), con 1.949 municipios brasileños auditados entre 2006 y 2013 por sorteo **[causal]**:
  - Haber sido auditado reduce los actos de corrupción posteriores un 7,9 %, y un 12,7 % si el alcalde sufrió varias auditorías en el mismo mandato.
  - Como de media se desvía el 30 % de los fondos, eso equivale a unos 567.135 R$ (178.000 USD) por municipio y año.
  - Efecto contagio: con radio AM local, auditar a un municipio vecino reduce la corrupción un 7,5 % (10,4 % con TV local), y nada sin medios.
  - Las acciones legales suben 0,5 pp sobre una base del 3 %. El canal judicial explica cerca del 72 % de la reducción, concentrada donde hay sede judicial.
  - No hay efecto sobre la mala gestión.
  - Fuentes: [J-PAL](https://www.povertyactionlab.org/print/pdf/node/2327?lang=en); [NBER w22443](https://www.nber.org/papers/w22443)
- Olken y Ferraz-Finan (2008) ya figuran en las notas previas.

**(d) Agencia anticorrupción independiente**
- Revisión de 260 estudios: los académicos son escépticos sobre la eficacia de las agencias anticorrupción, "con la notable excepción" de unos pocos casos como Hong Kong. La evidencia más robusta corresponde a la monitorización (auditorías y administración electrónica). **[correlacional / casos]** — [Northwestern IPR WP-17-20](https://www.ipr.northwestern.edu/documents/working-papers/2017/wp-17-20.pdf)
- Meta-análisis Campbell (Mugellini et al., 2021): las intervenciones que elevan el coste esperado o la probabilidad de detección reducen la corrupción, sin sesgo de publicación fuerte. No se obtuvo un tamaño de efecto específico de las agencias **[gap]**. — [Campbell Systematic Reviews](https://doaj.org/article/1509395ea8fe4e4d88559416c01ce216)
- Hanna et al. (2011): apoyo "bastante fuerte" a la monitorización y los incentivos, al menos a corto plazo. — [EPPI/DFID](https://assets.publishing.service.gov.uk/media/57a08ab8e5274a27b2000719/Anti_corruption_2011Hanna.pdf)

**(e) Protección y recompensa del denunciante**
- False Claims Act (EE. UU.), año fiscal 2025: récord de más de 6.800 M USD en acuerdos y sentencias. Unos 5.300 M USD (~78 %) proceden de acciones qui tam (iniciadas por denunciantes), y más de 2.300 M USD de casos en los que el DOJ no intervino. Hubo 1.297 demandas qui tam, también récord. — [Morgan Lewis](https://www.morganlewis.com/pubs/2026/01/doj-announces-highest-ever-annual-false-claims-act-recoveries-over-6-8-billion-in-fiscal-year-2025); [Holland & Knight](https://www.hklaw.com/en/insights/publications/2026/01/government-contracts-enforcement-doj-publishes-fiscal-year-2025)
- Ratio recuperado por dólar gastado: no se encontró ninguna cifra primaria. El famoso "20 $ por cada 1 $" queda **[no verificado]**.
  - Fuente de abogados pro-denunciante: más de 48.220 M USD recuperados desde 1986.
  - En la CFTC: más de 3.000 M USD en sanciones frente a 330 M USD en recompensas, unos 9 $ por cada $ de recompensa (cálculo propio, no es coste total del programa).
  - Fuente: [KKC](https://kkc.com/?p=21682)
- Estudio de más de 5.000 demandas FCA: la recompensa esperada (~140.000 USD) compensa los costes del denunciante. — [Harvard Corp. Gov.](https://corpgov.law.harvard.edu/2021/06/10/cash-for-information-whistleblower-programs-effects-on-whistleblowing-and-consequences-for-whistleblowers/)

**(f) Declaraciones de patrimonio**
- Djankov, La Porta, López-de-Silanes y Shleifer (AEJ Applied, 2010), con 175 países **[correlacional]**:
  - La divulgación pública (no la interna al Parlamento) se asocia a menor corrupción, sobre todo si identifica fuentes de ingresos y conflictos de interés, y en democracias.
  - Los autores advierten de que la relación no es causal.
  - Menos de un tercio de los países publica las declaraciones.
  - Fuente: [NBER w14703](https://www.nber.org/papers/w14703.pdf)

**(g) Registro de lobbies y huella legislativa**
- La literatura hallada estudia por qué se adoptan los registros, no su efecto: los gobiernos regulan con corrupción baja o moderada y economía desarrollada (42 países, 2000-2015). No se encontró ninguna evaluación de efecto sobre la corrupción **[gap]**. — [De Francesco y Trein 2020](https://www.cogitatiopress.com/politicsandgovernance/article/view/2708)
- Estado en España del RD-ley 21/2026: ver las notas previas.

**(h) Independencia de la Fiscalía**
- Van Aaken, Feld y Voigt (Am. Law & Econ. Rev. 2010), con 78 países: la independencia **de facto** de la fiscalía reduce de forma robusta la corrupción de los cargos públicos, mientras que la independencia de iure está correlacionada negativamente con la de facto. **[correlacional, corte transversal]** — [EconPapers](https://econpapers.repec.org/RePEc:oup:amlawe:v:12:y:2010:i:1:p:204-244); [WP Marburg](https://archiv.ub.uni-marburg.de/es/2023/0188)

**(i) Aforamientos e indultos**
- No se encontró ningún estudio cuantitativo sobre su efecto en la corrupción **[gap]**.

### Inferences
**Traducción a € (ilustrativa; no se suma al total, porque se solapa con el bloque 1):**
- Auditorías tipo Avis-Ferraz-Finan:
  - Coste de corrupción en contratación según PwC: 3.400-5.000 M€.
  - Con la reducción del 7,9 %: unos 270-390 M€/año.
  - Con auditoría repetida (12,7 %): unos 430-630 M€/año.
  - Requiere sorteo real, publicación de los resultados y capacidad judicial (el 72 % del efecto pasa por el canal judicial). En España la lentitud judicial (notas previas: más de 7 años en algunos casos) podría reducirlo.
- Denunciantes: si una FCA española recuperara en proporción al PIB de EE. UU., el resultado sería de unos 400-500 M€/año **[supuesto muy incierto; no calculado formalmente]**. La transferibilidad es baja: el sistema español no tiene acción qui tam y los daños triples son específicos de EE. UU.
- Agencia anticorrupción, lobbies, patrimonio y Fiscalía: sin elasticidades causales, cualquier cifra en € sería inventada. Su valor está en complementar (c) y (e): más probabilidad de detección y de sanción, que es el mecanismo validado por Campbell y Avis et al.

### Gaps
- Tamaños de efecto específicos de las agencias anticorrupción (Campbell 2021).
- Evaluaciones de KONEPS y de ChileCompra.
- Ratio coste/recuperación oficial del FCA y del programa de la SEC.
- Cualquier evidencia causal sobre lobbies, aforamientos e indultos.

## 3. Recaudación: economía sumergida, brecha de IVA y digitalización

### Takeaway
La brecha de cumplimiento del IVA en España es moderada pero volátil: 7,6 % del IVA teórico en 2023 (7.771 M€), frente al 9,5 % de la UE, tras subir 3,5 pp en un año. Los mejores países están en el 3-3,6 % (Finlandia, Portugal). La economía sumergida se estima entre el 15,8 % y el 24 % del PIB según el método. La factura electrónica tiene efectos medidos en Italia (0,6-2.000 M€); en Portugal hay una correlación clara (−4,3 pp de brecha entre 2019 y 2023).

### Cited Findings
- **Comisión Europea, VAT Gap Report 2025 (publicado el 11-dic-2025, datos de 2023):**
  - UE: brecha de 128.000 M€, el 9,5 % del IVA teórico (VTTL).
  - España: recaudación de 93.825 M€; brecha de 7.771 M€, el 7,6 % del VTTL. Es +3,5 pp frente a 2022 (implica un 4,1 % en 2022) y frente al 7,8 % de 2019. Puesto 11.º en la UE.
  - Brecha de política "accionable" de España: 38,3 %.
  - Otros países: Austria 1,0 %, Finlandia 3,0 %, Chipre 3,3 %, Portugal 3,6 % (900 M€), Países Bajos 7,0 %, Italia 15,0 % (25.012 M€) y Rumanía 30,0 %.
  - Fuentes: [CE, VAT gap](https://taxation-customs.ec.europa.eu/taxation/vat/fight-against-vat-fraud/vat-gap_en); [ficha de España](https://data.europa.eu/doi/10.2778/6992749)
- **Discrepancias sobre la cifra de España:** la ficha del Consejo da un 7,5 %. — [Consilium ST-16801-2025](https://data.consilium.europa.eu/doc/document/ST-16801-2025-ADD-26/en/pdf). La ficha "Mind the Gap 2026" (24-nov-2026) indicaría que no se publican estimaciones de cumplimiento, sin aclarar el alcance **[no verificado]**.
- **Italia (factura electrónica B2B obligatoria desde 2019):**
  - Estudio de método trade-gap: reducción de la pérdida de 600-1.000 M€ en 2019 y del fraude transfronterizo de 2.200-2.600 M€ en 2018-2019 **[cuasi-causal]**. — [Int. Tax & Public Finance 2025](https://link.springer.com/10.1007/s10797-023-09820-x); [CESifo WP10227](https://www.cesifo.org/DocDL/cesifo1_wp10227.pdf)
  - Estimación oficial italiana: unos 2.000 M€ de mejora en el cumplimiento. — [Consilium ST-16481-2026-ADD-15](https://data.consilium.europa.eu/doc/document/ST-16481-2026-ADD-15/en/pdf)
  - La brecha italiana pasó de más del 30 % en 2013 al 15 % en 2023, con muchas medidas a la vez **[correlacional]**.
- **Portugal (e-fatura):** brecha de 900 M€ (3,6 %) en 2023, con −4,3 pp entre 2019 y 2023. El documento cita e-fatura como "motor clave", pero no aporta estimación causal. — [Consilium ST-16801-2025-ADD-22](https://data.consilium.europa.eu/doc/document/ST-16801-2025-ADD-22/en/pdf)
- **SII (España, julio de 2017):** la compensación de más de 3.500 M€ a CCAA (3.067 M€) y EELL (casi 500 M€) se debió al efecto calendario de la recaudación de 2017, no a una ganancia de cumplimiento. No se encontró una evaluación de la AEAT del efecto del SII sobre la brecha **[gap]**. — [Hacienda, 31-mar-2022](https://www.hacienda.gob.es/es-ES/Prensa/En%20Portada/2022/Paginas/20220331-FINANCIACION-AUTONOMICA-Y-LOCAL.aspx)
- **Verifactu y factura electrónica B2B:**
  - Según prensa, Verifactu se exigirá desde el 1-ene-2027 a empresas con facturación inferior a 6 M€ y desde el 1-jul-2027 a los autónomos. Una nota de Hacienda del 5-oct-2026 prevé modificar los plazos de la factura electrónica para quienes facturen menos de 8 M€.
  - No hay estimación oficial de recaudación. El coste de adaptación estimado es superior a 750 M€.
  - **[no verificado en la fuente primaria; nota de Hacienda inaccesible]**
  - Fuentes: [El Debate](https://www.eldebate.com/economia/20250622/verifactu-pone-jaque-bares-comercios-factura-750-millones-sector_309335_amp.html); [nota de Hacienda](https://www.hacienda.gob.es/sgt/gabsehacienda/nota-informativa-verifactu.pdf)
- **Economía sumergida:**
  - Estudio del CEPR de marzo de 2025, citado por Gestha: 24 % del PIB, tercer país de su muestra.
  - Informe con datos de 2022 (institución no confirmada): 15,8 %, frente al 17,7 % de la UE.
  - Recopilación de Funcas (2018): 18,5-24,5 % del PIB.
  - Fuentes: [El Debate](https://www.eldebate.com/economia/20250327/espana-lidera-economia-sumergida-junto-grecia-e-italia-duplica-tasa-austria_282579.html); [Funcas](https://www.funcas.es/descargar/213993/). Los originales de Schneider y del CEPR no se leyeron **[parcialmente verificado]**.

### Inferences
- España ya está por debajo de la media UE en brecha de IVA. Su margen frente a los mejores (3-3,6 %) es de unos 4-4,6 pp, es decir, unos 4.000-4.700 M€ a la base de 2023. Pero el salto del 4,1 % al 7,6 % en un año sugiere ruido de medición o revisión: conviene usar promedios plurianuales.
- La mayor parte de la recaudación potencial está en la economía sumergida no IVA (IRPF, cotizaciones), donde la evidencia causal de las herramientas digitales es más débil.

### Gaps
- No se encontró una estimación causal del SII o de Verifactu en España.
- Faltan las tesis sobre e-fatura con resultados numéricos.
- No se consultó la brecha de IVA de 2024 (informe 2026 aún no publicado o no localizado).
- No se leyó la cifra original de Schneider para España.

## 4. Cálculo en Python: ahorro en M€/año (bajo / central / alto)

### Takeaway
Ahorro/recaudación anual estimada: unos 4.600 M€ (0,27 % del PIB) en el escenario bajo, 11.600 M€ (0,69 %) en el central y 27.400 M€ (1,62 %) en el alto. La contratación aporta solo 430-5.800 M€. El grueso viene del afloramiento de economía sumergida, que es también el componente más incierto. Son muy inferiores a los 47.500 M€ de la CNMC, que no es una estimación de ahorro.

### Cited Findings
Entradas citadas en las secciones 1 y 3 (OIReScon/Pixelware, Single Market Scoreboard, OCDE, INE, CE VAT Gap 2025, KFST, KKV, Funcas/CEPR). Resultado de `python3 -I .../scripts/anticorrupcion_calc.py`:

| Componente (M€/año) | Bajo | Central | Alto |
|---|---|---|---|
| 1a Licitador único 33 % → 28 % (UE; alto: 20 %, Alemania) | 76 | 273 | 3.348 |
| 1b +0,25/+0,5/+1 licitador en contratos con ≥2 ofertas (2 %/2,5 %/3 % por licitador) | 246 | 616 | 1.478 |
| 1c Negociado sin publicidad → abierto (25/50/75 % del volumen; ahorro del 5/9/15 %) | 111 | 401 | 1.002 |
| **Subtotal contratación** (gasto ahorrado) | **434** | **1.290** | **5.828** |
| 2 Brecha de IVA 7,6 % → 6,0 % / 4,1 % / 3,0 % (VTTL 2023 = 102.250 M€) | 1.636 | 3.579 | 4.704 |
| 3 Sumergida: aflorar 1/2/4 pp del PIB × tipo efectivo sin IVA del 15/20/25 % | 2.535 | 6.760 | 16.900 |
| **TOTAL** | **4.605 (0,27 % del PIB)** | **11.629 (0,69 %)** | **27.432 (1,62 %)** |

Contraste:
- CNMC 2015: 47.500 M€. Es un techo mecánico: el 25 % de TI × el 18,5 % del PIB.
- PwC/Ecorys aplicado al licitado: 3.393-4.976 M€ de coste de corrupción.

### Inferences
**Supuestos declarados:**
1. **1a:**
   - Base de 20.025 M€ adjudicados con licitador único (OIReScon); en el escenario alto, el 28,9 % del gasto total OCDE (11,6 % del PIB 2025 = 196.041 M€, que es una extrapolación de 2021).
   - Fracción convertida = (33 − objetivo)/33. Se usa el Scoreboard como métrica de la brecha y la base OIReScon como volumen.
   - Prima de precio por pasar de 1 a ≥2 licitadores: 2,5 % (Dinamarca), 9 % (Finlandia) o 15 % (Finlandia).
2. **1b:** se aplica solo a los contratos con ≥2 licitadores (69.291 − 20.025 M€), para no duplicar 1a.
3. **1c:** el negociado sin publicidad está excluido de las estadísticas de concurrencia de OIReScon, así que no se solapa con 1a ni 1b.
4. **2:** se usa la base de 2023 sin indexar. Indexar al PIB nominal de 2025 subiría la cifra en torno a un 10 % **[supuesto no verificado]**. El objetivo central (4,1 %) es el propio nivel de España en 2022 y está cerca de Portugal (3,6 %); el alto es Finlandia (3,0 %). Se descarta Austria (1,0 %) por implausible.
5. **3:**
   - Se excluye el IVA del tipo efectivo para no contar dos veces la brecha de IVA.
   - El tipo efectivo del 15-25 % es menor que la presión fiscal media (supuesto, sin cifra verificada en esta ronda), porque la actividad que aflora suele ser de bajos ingresos.
   - El escenario alto (4 pp del PIB) equivale a reducir la sumergida en una sexta parte o una cuarta parte. Es ambicioso y no tiene precedente causal documentado aquí.
6. **No sumados:**
   - Auditorías: 270-630 M€, ilustrativo y solapado con 1.
   - Denunciantes, agencia anticorrupción, lobbies, Fiscalía, aforamientos e indultos: sin elasticidad causal.
   - Costes de implantación: Verifactu, más de 750 M€ para las empresas; auditorías; personal.
7. **Naturaleza de las cifras:**
   - Contratación: ahorro de gasto, efecto en 2-5 años. IVA y sumergida: ingresos.
   - El ahorro de contratación depende de la elasticidad dentro de cada país (correlacional). La cifra de IVA, de alcanzar niveles de otros países (correlacional).
   - Solo el canal de auditorías tiene base causal sólida (Brasil e Indonesia), y su transferibilidad a España es incierta.

### Gaps
- Faltan el volumen de contratos menores y la prima de precio del licitador único estimada con datos españoles (PLACSP), así que el escenario central de contratación podría estar subestimado.
- No se encontró ninguna evaluación de efecto ex post de las reformas españolas (SII, LCSP 2017) que permita calibrar los escenarios con datos nacionales.
