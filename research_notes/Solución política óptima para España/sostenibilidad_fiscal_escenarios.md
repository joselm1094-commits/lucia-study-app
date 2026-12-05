# Sostenibilidad fiscal de España y margen real para reformas: datos y escenarios de deuda 2026-2036 (a 5-dic-2026)

Convención: **[V]** dato leído en la fuente primaria o en la API oficial; **[P]** dato que llega por prensa o por el resumen de un buscador (no leí el documento original); **[S]** supuesto del modelo; **[C]** cálculo propio. Los informes previos ya recogen la deuda (~100 %), el déficit de 2025 (2,2-2,4 %), el ajuste de 15.000 M€ de la AIReF, el 123 % de deuda en 2050 y la defensa (2,1 % declarado frente al 3,5 %). Aquí solo se repiten cuando el modelo los necesita.

## 1. Datos de partida verificados

### Takeaway
España cerró 2025 con una deuda del **100,5 % del PIB**, un déficit del **2,4 %** y un **saldo primario ≈ 0** (los intereses, 2,4 % del PIB, explican todo el déficit). El tipo implícito (~2,5 %) sigue muy por debajo del crecimiento nominal (5,7 % en 2025; ~3,7 % a medio plazo), y eso hace bajar la ratio de deuda aunque haya déficit. Todas las instituciones prevén que la ratio baje despacio hasta 2027-2028 y que el déficit no baje del ~2,2 % a políticas constantes; la AIReF prevé que suba al 3 % en 2031.

### Cited Findings
**Cuentas 2025 (Eurostat, notificación PDE de 21-oct-2026; consultado por API) [V]**
- Déficit AAPP 2025: **−2,4 % del PIB** (−40.641 M€); 2024: −3,2 %; 2023: −3,3 % — [Eurostat gov_10dd_edpt1](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/gov_10dd_edpt1?geo=ES&unit=PC_GDP&sector=S13&na_item=B9&na_item=GD&na_item=D41PAY&sinceTimePeriod=2019)
- Deuda AAPP (PDE) fin de 2025: **100,5 % del PIB** (1.698.355 M€); 2024: 101,4 %; 2020: 119,3 % — misma fuente. Nota: la Recomendación del Consejo de julio de 2026 da 100,7 % (2025) y 101,6 % (2024), por revisiones de datos — [DOUE C/2026/3922](https://www.boe.es/doue/2026/3922/Z00001-00012.pdf)
- Intereses pagados 2025: **40.432 M€ = 2,4 % del PIB** (2,3 % en 2019, 2,1 % en 2021, 2,4 % en 2023-2025) — [Eurostat gov_10dd_edpt1](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/gov_10dd_edpt1?geo=ES&unit=MIO_EUR&sector=S13&na_item=B9&na_item=GD&na_item=D41PAY&sinceTimePeriod=2019)
- PIB nominal 2025: **1.690.012 M€** (2024: 1.598.588 M€) — [Eurostat nama_10_gdp, actualizado 2-dic-2026](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nama_10_gdp?geo=ES&unit=CP_MEUR&na_item=B1GQ&sinceTimePeriod=2019)
- [C] Saldo primario 2025 = −2,4 + 2,4 ≈ **0,0 % del PIB** (−209 M€). Crecimiento nominal 2025 = **+5,7 %**. Tipo implícito 2025 = intereses 2025 / deuda fin 2024 = 40.432/1.620.578 = **2,49 %**.
- [C] Ajuste stock-flujo (variación de la deuda menos déficit): +11.596 M€ (2022), +21.245 (2023), −5.606 (2024), +37.136 (2025). Media de ≈1 % del PIB al año: la deuda en euros sube más que el déficit (activos financieros, préstamos NGEU, colchón de tesorería). Es un factor que las proyecciones simples suelen omitir.
- Deuda AAPP en julio de 2026: 99,9 % del PIB (1.744 mm€) — [Banco de España](https://www.bde.es/wbe/es/noticias-eventos/actualidad-banco-espana/notas-banco-espana/deuda-aapp-julio26.html) (ya en el informe previo).

**Coste de la deuda**
- Coste medio de la cartera del Tesoro: **2,415 %**, con una vida media de **7,98 años** (mayo de 2026); 2,31 % al cierre de 2025; las nuevas emisiones costaron un 2,70 % de media en 2025 — [La Moncloa, nota del Tesoro 27-may-2026](https://www.lamoncloa.gob.es/serviciosdeprensa/notasprensa/economia-comercio-empresa/Paginas/2026/270526-emision-bonos-tesoro-publico.aspx) [P, vía resumen de buscador]; 2,41 % en agosto de 2026 — [El Debate](https://www.eldebate.com/economia/20260806/tesoro-vuelve-pagar-financiarse-eleva-interes-toda-deuda_447314_amp.html) [P]
- Bono a 10 años: **3,85 %** con una prima de riesgo de 58 pb (27-nov-2026) — [Merca2/Datosmacro](https://www.merca2.es/prima-de-riesgo/) [P]; superó el 4 % en septiembre de 2026 por primera vez desde 2023 — [El Español](https://www.elespanol.com/invertia/mercados/20260914/rendimiento-bono-espanol-largo-plazo-supera-primera-vez/1003744382542_0.html) [P]. **Implicación [C]:** el tipo marginal (3-4 %) supera en más de 1 punto al implícito (2,4-2,5 %), así que la carga de intereses subirá de forma mecánica conforme se refinancie la deuda (~12-14 % de la cartera al año).
- El Tesoro prevé una emisión neta de 55.000 M€ en 2026 — [Público](https://www.publico.es/economia/tesoro-preve-emitir-55-000-millones-2026-deuda-neta-2026-ano.html) [P]

**Previsiones institucionales**
| Fuente (fecha) | PIB real 2026/27/28 | Déficit 2026/27/28 | Deuda 2026/27/28 | Medio plazo |
|---|---|---|---|---|
| Comisión Europea, otoño (17-nov-2026) [P] | 2,6 / 2,1 / 1,9 | 2,6 / 2,2 / 2,2 | 99,2 / 97,9 / 97,2 | IPCA 3,9 % (2026), 3,3 % (2027) |
| CE, primavera (en la Recomendación del Consejo) [V] | 2,4 / 1,9 / – | 2,4 / 2,0 / – | 99,6 / 98,9 / – | Orientación fiscal +0,3 % expansiva (2026), −0,5 % restrictiva (2027) |
| AIReF, líneas fundamentales PGE 2027 (nov-2026) [P] | 2,6 / – / – | **2,8 / 2,6 / 2,8** | – | Déficit **3,0 % en 2031**; deuda ~**95 % en 2031** |
| Banco de España, proyecciones sept-2026 [P] | 2,6 / 2,2 / – | 2,6 / 2,2 / – | revisada a la baja (sin cifra) | Medidas aprobadas: 0,52 % del PIB en 2026 |
| FMI, WEO (DataMapper, consulta 5-dic-2026) [V] | 2,5 / 1,8 / 1,8 (1,7 en 2029-31) | 2,4 / 2,3 / 2,2 (2,1 en 2031) | 97,6 / 95,2 / 93,2 (**89,4 % en 2031**) | Saldo primario −0,2 (2026) → +0,2 (2031) |
| Gobierno, senda de estabilidad [P] | – | 2,1 (2026) / **1,8** (2027) | 99,3 (2026) | – |

Fuentes: CE otoño — [Euronews 17-nov-2026](https://es.euronews.com/2026/11/17/ue-eleva-2-coma-6-por-ciento-crecimiento-previsto-para-espana-2026-dispara-inflacion-a); CE primavera — [DOUE C/2026/3922](https://www.boe.es/doue/2026/3922/Z00001-00012.pdf); AIReF — [Artículo 14](https://www.articulo14.es/economia/la-airef-advierte-del-escaso-margen-para-invertir-en-infraestructuras-20261104.html), [Democrata](https://www.democrata.es/economia/airef-revision-alza-pib-desvios-gasto-ue/) (ambas webs dieron 403; cifras vía buscador) y [El Independiente](https://www.elindependiente.com/economia/2026/07/08/airef-tumba-optimismo-gobierno-deuda-publica-superara-10000-millones-objetivo-hacienda/); BdE — [Democrata](https://www.democrata.es/economia/el-banco-de-espana-eleva-el-pib-al-2-6-este-ano-y-al-2-2-en-2027-pero-revisa-al-alza-la-inflacion/), [Diario Estrategia](https://www.diarioestrategia.cl/texto-diario/mostrar/6047126/banco-espana-eleva-crecimiento-pib-26-ano-22-2027-pero-empeora-inflacion); FMI — [API DataMapper GGXWDG_NGDP](https://www.imf.org/external/datamapper/api/v1/GGXWDG_NGDP/ESP), [GGXCNL_NGDP](https://www.imf.org/external/datamapper/api/v1/GGXCNL_NGDP/ESP), [NGDP_RPCH](https://www.imf.org/external/datamapper/api/v1/NGDP_RPCH/ESP), [GGXONLB_G01_GDP_PT](https://www.imf.org/external/datamapper/api/v1/GGXONLB_G01_GDP_PT/ESP).
- Presidenta de la AIReF, Inés Olóndriz: "Mucho margen fiscal, a políticas constantes, no parece haber" — [Artículo 14](https://www.articulo14.es/economia/la-airef-advierte-del-escaso-margen-para-invertir-en-infraestructuras-20261104.html) [P]
- La AIReF prevé que la retirada parcial de las medidas temporales modere el crecimiento del gasto al 5,1 % en 2027 — [Vozpópuli](https://www.vozpopuli.com/economia/macroeconomia/el-gobierno-incumplira-ya-este-ano-los-compromisos-fiscales-con-bruselas-segun-la-airef.html) [P]

**Reglas fiscales de la UE (Reglamento 2024/1263)**
- Plan fiscal-estructural de medio plazo 2025-2028, aprobado por el Consejo el 21-ene-2025, con un **ajuste distribuido en 7 años**. Tasas máximas de crecimiento del gasto neto: **3,7 % (2025), 3,5 % (2026), 3,2 % (2027), 3,0 % (2028)**; acumuladas desde 2023: 9,2 / 13,0 / 16,6 / 20,1 % — [DOUE C/2026/3922, considerando 6](https://www.boe.es/doue/2026/3922/Z00001-00012.pdf) [V]
- Según la Comisión, el gasto neto creció un **4,8 % en 2025** (desviación del 0,4 % del PIB anual; 0,1 % acumulada en 2024-25) y crecerá un **5,1 % en 2026** (desviación anual del 0,6 % del PIB; acumulada del 0,7 % en 2024-26, o del **0,4 % tras descontar defensa**) — misma fuente, considerandos 15-16 [V]
- **Cláusula nacional de escape por defensa:** España la pidió el 13-abr-2026 y el Consejo la autorizó el **12-jun-2026** para **2025-2028**. Permite desviarse de la senda de gasto neto por el aumento del gasto en defensa; el Consejo pide "revisar las prioridades de gasto o aumentar los ingresos" para que un gasto en defensa más alto durante más tiempo no comprometa la sostenibilidad — [DOUE C/2026/3922, considerando 7](https://www.boe.es/doue/2026/3922/Z00001-00012.pdf) [V]. El tope general de la flexibilidad es del **1,5 % del PIB** anual sobre la base de 2021, según la comunicación de la Comisión C(2025) 2000 — [ETUC, resumen de la comunicación](https://est.etuc.org/2025/03/27/national-escape-clause-increased-defence-expenditure-within-the-stability-and-growth-pact/) [P]; Bruegel discute la base jurídica del tope — [Bruegel WP 03/2025](https://www.bruegel.org/sites/default/files/2025-04/WP%2003%202025.pdf) [P]
- Gasto en defensa según la CE (COFOG): **1,0 % del PIB en 2025 y 1,2 % en 2026**. La propia Recomendación advierte de que la definición OTAN difiere — [DOUE C/2026/3922, considerando 13 y nota 11](https://www.boe.es/doue/2026/3922/Z00001-00012.pdf) [V]. Contrasta con el 2,0-2,1 % que declara el Gobierno (informe previo).
- Recomendación específica n.º 1 (10-jul-2026): respetar las tasas máximas de gasto neto ante la desviación prevista para 2026 y "adaptar gradualmente el presupuesto para mantener un gasto en defensa estructuralmente más elevado" — misma fuente [V]
- Salvaguardas del Reglamento 2024/1263 (de memoria sobre el texto legal; **no releído en esta sesión**): con deuda >90 %, la deuda debe bajar al menos **1 pp del PIB al año de media** durante el periodo de ajuste, y el déficit estructural debe converger a un margen de resiliencia del 1,5 % — [Reglamento (UE) 2024/1263](https://eur-lex.europa.eu/eli/reg/2024/1263/oj)
- AIReF: hacen falta ~15.000 M€ de ajuste adicional en 2027-28 incluso con la cláusula de defensa (informe previo; [El Independiente 14-may-2026](https://www.elindependiente.com/economia/2026/05/14/airef-advierte-ajuste-necesario-15-000-millones-critica-falta-ambicion-gobierno/amp/)) [P]

### Inferences
- [C] La diferencia entre el FMI (89 % en 2031) y la AIReF (95 %) o la CE (97 % en 2028) se explica sobre todo por dos supuestos: el saldo primario (el FMI supone que mejora hasta +0,2 %; la AIReF, que se deteriora) y los ajustes stock-flujo (la senda de la CE implica ~1-1,8 % del PIB al año en 2026-27, cálculo propio a partir de su déficit y su deuda).
- [C] El diferencial favorable i−g (≈ 2,5 % frente a 5-6 % nominal en 2025-26) es transitorio: g baja hacia ~3,7 % y el tipo implícito sube hacia el marginal (~3,3 %).

### Gaps
- No pude abrir los PDF originales de la AIReF (airef.es dio 403/503 en esta sesión y en las anteriores), ni el de la CE de otoño, ni el de Hacienda (hacienda.gob.es falló por curl). No tengo de primera mano la deuda prevista por la AIReF para 2027-28, la cifra exacta de gasto neto computable comprometido para 2027 en la senda revisada, ni el saldo estructural.
- No hay PIB nominal oficial previsto para 2026-27 en euros en las fuentes leídas. El modelo da ~1.793 mm€ (2026) y ~1.880 mm€ (2027) [C/S].

## 2. Coste fiscal de las grandes partidas en debate

### Takeaway
Las rebajas fiscales de los programas (64.000-85.000 M€, ≈3,5-4,7 % del PIB) son, de lejos, la partida más cara: cada una supera por sí sola el déficit total actual. Defensa al 3,5 % cuesta ≈1,4 pp del PIB (~25.000 M€ de 2026; ~35.000 M€ en 2035) si se parte del 2,1 % declarado, y más si la base real es la COFOG (1,2 %). El envejecimiento añade ~0,15-0,19 pp del PIB al año en pensiones. Lo que puede aportarse por el lado de la eficiencia y el fraude se mide en décimas de PIB, no en puntos, y no hay una cifra oficial de ahorro total de las spending reviews.

### Cited Findings
**Defensa**
- Compromiso OTAN de La Haya: 3,5 % núcleo + 1,5 % en 2035; España declara un 2,1 % con exención (informes previos).
- [C] Con un PIB de ~1.793 mm€ (2026): llegar al 2,5 % = +0,4 pp ≈ **7.200 M€/año** (≈8.400 M€ en euros de 2030); al 3,5 % = +1,4 pp ≈ **25.000 M€/año** en euros de 2026 (≈35.200 M€ en 2035). Si la base fuera el 1,2 % COFOG de la CE ([DOUE C/2026/3922](https://www.boe.es/doue/2026/3922/Z00001-00012.pdf)), el salto al 3,5 % sería de 2,3 pp (≈41.000 M€ de 2026); las definiciones no son comparables, así que es un límite superior.
- La flexibilidad de la cláusula de escape solo cubre **2025-2028** (DOUE, ídem): la mayor parte de una senda hasta 2035 tendría que financiarse dentro de la regla de gasto ordinaria.

**Envejecimiento y pensiones**
- Ageing Report 2024 (ficha de España), gasto público bruto en pensiones: **13,1 % del PIB (2022) → 14,3 % (2030) → 16,2 % (2040) → 17,3 % (2050, máximo en 2051)**, +3,6 pp — [AR2024 Country Fiche Spain, Tabla 10](https://s1.elespanol.com/2024/04/22/politica/2024-ageing-report-country-fiche-Spain.pdf) [V]. [C] Equivale a +0,15 pp/año hasta 2030 y +0,19 pp/año en 2030-2040: unos **+1,5-1,7 pp entre 2026 y 2036**.
- AIReF (mayo de 2026): el gasto bruto medio en pensiones es del 14,6 % del PIB en 2022-2050; neto de los ingresos de la reforma, ~13 %, por debajo del umbral del 13,3 % de la regla de gasto de pensiones. Aun así, cumplir la regla "no garantiza la sostenibilidad". Gasto del 16,4 % del PIB y deuda del 123 % en 2050 — [Bolsamanía/Europa Press](https://www.bolsamania.com/noticias/economia/economia--airef-ratifica-el-cumplimiento-de-la-regla-de-gasto-de-pensiones-pero-dice-que-no-garantiza-la-sostenibilidad--22574898.html); [El Español](https://www.elespanol.com/invertia/economia/empleo/20260529/airef-aprueba-prevision-gasto-pensiones-gobierno-alerta-deuda-publica-subira-pib/1003744265208_0.html) [P]

**Rebajas fiscales de los programas** (todas de parte interesada; ninguna valoración independiente, véase el informe previo)
- Vox, plan propio de octubre de 2025: ≈64.000 M€ (IRPF 40.000 + IVA 14.000 + Sociedades 10.000). Hacienda: 85.000 M€ solo en IRPF. SALF: ~80.000 M€. PP: sin cuantificar — informes previos ([El Independiente](https://www.elindependiente.com/economia/2026/10/13/hacienda-cifra-en-85-000-millones-el-coste-de-la-rebaja-del-irpf-de-vox-el-61-de-toda-la-recaudacion-del-impuesto/); [DatosClaros](https://datosclaros.es/comparador-de-programas-29n/)).
- [C] En % del PIB de 2026 (~1.793 mm€): 64.000 M€ = **3,6 %**; 80.000 M€ = **4,5 %**; 85.000 M€ = **4,7 %**. Como referencia: el déficit total de 2025 fue de 40.641 M€.
- PP: el modelo usa un **1 % del PIB (~18.000-19.000 M€) solo como ilustración** [S], porque no hay cifra del partido ni de terceros.

**Antifraude y economía sumergida** (las estimaciones son antiguas y la metodología varía mucho)
- Funcas (2018) recopila una decena de estudios y sitúa la economía sumergida entre el **18,5 % y el 24,5 % del PIB**; resta en torno al 23 % de la recaudación — [Funcas](https://www.funcas.es/wp-content/uploads/Migracion/Publicaciones/PDF/2118.pdf) [P, vía buscador]
- Gestha: **24,6 % del PIB en 2012** (17,8 % en 2008) — [Gestha, nota de 2014](https://www.gestha.es/archivos/actualidad/2014/2014-01-29_NPInformeEconomiaSumergida.pdf) [P]; su presidente ha hablado después de un 20-25 % (~250.000 M€) — [idealista](https://www.idealista.com/news/node/742173) [P]
- Schneider: 24,5 % del PIB (año no precisado en el fragmento) — citado en [Funcas](https://www.funcas.es/wp-content/uploads/Migracion/Publicaciones/PDF/2118.pdf) [P]
- [Inferencia/S] Con una presión fiscal de ~37-38 % del PIB, reducir la economía sumergida 1 pp del PIB elevaría la recaudación en ~0,2-0,35 pp si se aflora con tipos efectivos menores. El supuesto del modelo, **+0,5 % del PIB (~9.000-10.000 M€) en 2030**, exige reducir la sumergida en ~1,5-2,5 pp, algo optimista pero no extremo. **No verificado**: no hay estimación oficial reciente del *tax gap* español en las fuentes leídas.

**Eficiencia del gasto (spending reviews de la AIReF)**
- El informe de seguimiento de Hacienda (2025) recoge que, según la CE, una spending review sirve para "identificar y sopesar las opciones de ahorro", pero **no publica un total de ahorro identificado** — [Hacienda/SEPG, Informe de seguimiento spending reviews 2025](https://www.sepg.pap.hacienda.gob.es/sitios/sepg/es-ES/Presupuestos/IRG/Documents/INFORME%20SPENDING%20REVIEW%202025%2031032025.pdf) [V]
- Partidas evaluadas: subvenciones (~14.300 M€ concedidos en 2017 según la BDNS); incentivos a la contratación (siete tipos, ~2.000 M€ en 2018); farmacia hospitalaria (6.613 M€ en 2018); políticas activas de empleo (6.118-6.543 M€ en 2017) — misma fuente [V]
- Recetas: una gestión más eficiente podría liberar **1.000-2.000 M€ anuales** — [Vozpópuli](https://www.vozpopuli.com/economia/industria-farmaceutica-airef-reforma-gasto-sanidad_0_1252075944.html), [eldiario.es](https://www.eldiario.es/economia/farmaceutica-medicamentos-planteados-autoridad-fiscal_1_1517965.html) [P]
- Beneficios fiscales: la AIReF evaluó 13 con un coste de ~35.000 M€ (~60 % del total) y subrayó su coste de oportunidad — [elderecho.com](https://elderecho.com/la-airef-resalta-coste-oportunidad-suponen-los-beneficios-fiscales-la-importancia-garantizar-eficacia) [P]. La cifra de 57.187 M€ de "ahorro" que circula en prensa es incoherente con esa base y no la uso.
- José Luis Escrivá (AIReF): una spending review "no es un ejercicio para ahorrar" — [Vozpópuli](https://www.vozpopuli.com/economia/subvenciones-millones-airef-gasto-publico-espana_0_1251175007.html) [P]
- La reforma de los beneficios fiscales está ligada al último pago del PRR — [DOUE C/2026/3922, considerando 17](https://www.boe.es/doue/2026/3922/Z00001-00012.pdf) [V]

### Inferences
- [C/S] Un 0,5 % del PIB (~9.000-10.000 M€) en eficiencia es un objetivo ambicioso pero coherente con los órdenes de magnitud de las revisiones (farmacia 1-2 mm€, incentivos de baja eficacia ~2 mm€, parte de los 35 mm€ de beneficios fiscales). No es una cifra de la AIReF.
- La aritmética es asimétrica: las rebajas de los programas se miden en 3,5-4,7 puntos de PIB, mientras que fraude más eficiencia, en el mejor caso, suman ~1 punto.

### Gaps
- No hay un total oficial de "ahorros identificados" por las spending reviews. No hay estimación reciente (2024-26) de economía sumergida por Funcas, Gestha o Schneider en las fuentes encontradas. No hay datos OTAN de 2026 para España ni coste de la senda de defensa elaborado por la AIReF o la CE.

## 3. Modelo de dinámica de deuda y escenarios 2026-2036

### Takeaway
A políticas constantes, la deuda baja hasta ~95 % en 2030 y vuelve a subir hasta ~98 % en 2036, con un déficit que supera el 3 % desde 2030 (en línea con la AIReF). Las rebajas fiscales grandes sin compensar llevan la deuda al **130-140 %** en 2036 con déficits del 8-10 %. Defensa al 3,5 % sin compensar la lleva al **~106 %**. Solo los escenarios con consolidación o reformas la sitúan por debajo del 90 %. La combinación realista (consolidación AIReF, defensa al 2,5 %, rebaja modesta y reformas parciales) deja la deuda en ~89 % en 2036; si se sube la defensa al 3,5 %, en ~94 %. Un choque de crecimiento de −0,5 pp pesa mucho más que uno de tipos de +100 pb.

### Cited Findings (datos de entrada; véase la sección 1)
- Base 2025: deuda 100,5 %, PIB 1.690.012 M€, tipo implícito 2,49 % (Eurostat [V]/[C]). Crecimiento real 2026-28: CE otoño [P]; 2029-31: FMI [V]. Saldo primario 2026-27 calibrado al déficit de la AIReF (2,8 % y 2,6 %) [P].

**Ecuación y supuestos [S]** (script: `/tmp/claude-0/-home-user-lucia-study-app/54b369fb-1327-5fa6-a42a-f56c36e4550e/scratchpad/scripts/deuda_espana.py`, ejecutado con `python3 -I`):
```
d_t = d_{t-1}·(1+i_t)/(1+g_t) − pb_t + sfa_t
i_t = i_{t-1} + 0,14·(3,3 % [+choque] − i_{t-1})       # repreciación gradual (vida media ~8 años)
g_t = (1 + real_t + Δpotencial_t − choque − 0,5·Δconsolidación_t)·(1 + deflactor_t) − 1
pb_t = pb_base_t + medidas_t + 0,3·(brecha acumulada de nivel de PIB por reformas/choques)
real: 2,6 / 2,1 / 1,9 / 1,7 (2029-31) / 1,6 (2032-33) / 1,5 (2034-36); deflactor 3,4 / 2,7 / 2,2 / 2,0 después
pb_base: −0,4 (2026), −0,1 (2027), luego −0,10 pp/año por envejecimiento (pensiones +0,15-0,19 pp/año AR2024, neto de MEI y otros)
sfa: +0,5 % PIB (2026-27), +0,2 % después (media histórica 2022-25 ≈ 1 %)
multiplicador de impacto 0,5; elasticidad del saldo al nivel de PIB 0,3 (gasto rígido: pensiones indexadas al IPC, salarios)
```
**Escenarios** (medidas en % del PIB, permanentes una vez alcanzadas):
1. Políticas constantes.
2. Consolidación AIReF: +0,4 pp (2027) y +0,4 pp (2028) ≈ 15.000 M€, más 0,2 pp/año en 2029-31 (ajuste a 7 años; total 1,4 pp).
3. Rebaja sin compensar en 2027-28: (a) 3,6 % = 64.000 M€ (Vox, cifra propia); (b) 1 % ≈ 18.000 M€ (PP, ilustrativo); (c) 4,7 % = 85.000 M€ (Hacienda sobre Vox). SALF (80.000 M€ ≈ 4,5 %) quedaría entre (a) y (c).
4. Defensa sin compensar: (a) del 2,1 % al 3,5 % lineal en 2027-2035 (+1,4 pp); (b) al 2,5 % en 2030 (+0,4 pp).
5. Reformas: eficiencia +0,5 pp y fraude +0,5 pp (rampa 2027-2030) y crecimiento potencial +0,4 pp (rampa 2028-2031).
6. Realista: consolidación de 0,8 pp (2027-28) + defensa al 2,5 % en 2030 (−0,4) + rebaja del 0,5 % (~9.000 M€) + eficiencia 0,3 + fraude 0,3 + potencial +0,3 pp. (6b) Igual, con defensa al 3,5 % en 2035.

**Resultados [C]** (deuda en % del PIB; déficit total en %; sensibilidades con la deuda en 2036)
| Escenario | Deuda 2027 | **Deuda 2030** | **Deuda 2036** | Déficit 2030 | Déficit 2036 | Intereses 2036 | +100 pb | −0,5 pp g | Ambos | sfa=0 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 Políticas constantes | 96,7 | **95,4** | **98,1** | 3,1 | 4,0 | 3,0 | 103,7 | 113,2 | 119,3 | 95,4 |
| 2 Consolidación AIReF | 96,5 | **92,5** | **87,2** | 1,8 | 2,3 | 2,7 | 92,5 | 102,1 | 107,9 | 84,5 |
| 3a Rebaja 64.000 M€ | 97,6 | **106,2** | **130,0** | 6,9 | 8,4 | 3,8 | 136,5 | 145,6 | 152,7 | 127,3 |
| 3b Rebaja 1 % PIB (PP ilustr.) | 96,9 | **98,4** | **107,0** | 4,1 | 5,2 | 3,2 | 112,8 | 122,2 | 128,6 | 104,3 |
| 3c Rebaja 85.000 M€ | 97,9 | **109,5** | **139,7** | 8,1 | 9,8 | 4,1 | 146,5 | 155,6 | 162,9 | 137,0 |
| 4a Defensa 3,5 % (2035) | 96,8 | **96,6** | **105,7** | 3,7 | 5,5 | 3,1 | 111,5 | 120,9 | 127,2 | 103,1 |
| 4b Defensa 2,5 % (2030) | 96,7 | **96,2** | **101,3** | 3,5 | 4,4 | 3,0 | 107,0 | 116,4 | 122,6 | 98,6 |
| 5 Paquete de reformas | 96,5 | **92,5** | **83,8** | 1,9 | 1,7 | 2,6 | 89,0 | 98,4 | 104,1 | 81,1 |
| 6 Combinación realista | 96,6 | **93,4** | **89,0** | 2,4 | 2,5 | 2,7 | 94,3 | 103,7 | 109,6 | 86,3 |
| 6b Realista + defensa 3,5 % | 96,6 | **93,9** | **93,5** | 2,6 | 3,6 | 2,8 | 98,9 | 108,2 | 114,2 | 90,8 |

Trayectoria del escenario 1 [C]: deuda 98,1 (2026) → 96,7 (2027) → 95,8 → 95,5 → 95,4 (2030) → 95,4 → 95,6 → 96,0 → 96,6 → 97,3 → 98,1 (2036). Tipo implícito de 2,60 % a 3,15 %; intereses de 2,47 % a 2,96 % del PIB; crecimiento nominal de 6,1 % a 3,5 %. PIB del modelo: 1.793 mm€ (2026), 1.880 (2027), 2.107 (2030), 2.605 (2036).

**Contraste con las instituciones [C]:** el escenario 1 da un déficit del 3,2 % y una deuda del 95,4 % en 2031, frente al 3,0 % y ~95 % de la AIReF (calibración razonable). La CE prevé 97,9 % en 2027 (el modelo da 96,7 %), porque supone mayores ajustes stock-flujo. El FMI (89,4 % en 2031) supone una mejora del saldo primario que el escenario 1 no incorpora.

**Sensibilidad a la elasticidad del saldo (FEED=0) [C]:** sin el efecto del gasto rígido, la deuda de 2036 sería de 98,1 % (escenario 1), 87,6 % (escenario 5) y 91,9 % (escenario 6). Con −0,5 pp de crecimiento, quedaría en 103,3 %, 92,5 % y 96,8 % respectivamente. Es decir, unos dos tercios de la sensibilidad al crecimiento de la tabla principal proceden de ese supuesto. Solo la productividad (+0,4 pp de potencial, sin otras medidas) deja la deuda en 94,5 % (2030) y 91,6 % (2036).

### Inferences
- [C] Lo que decide la trayectoria es el saldo primario y el crecimiento, no los tipos: +100 pb en las nuevas emisiones solo añaden ~5-6 pp de deuda en 10 años, por la vida media de ~8 años; −0,5 pp de crecimiento añaden 5 pp (sin efecto en el saldo) o hasta 15 pp (con gasto rígido).
- [C] Ninguna rebaja grande (≥3,5 % del PIB) es compatible con una deuda estable sin recortes equivalentes; la financiación que alegan los programas (auditorías, recortes de transferencias a CCAA) no está cuantificada por terceros.
- [C] Defensa al 3,5 % equivale, en efecto sobre la deuda, a una rebaja de ~1 % del PIB: +7,6 pp en 2036 frente a +8,9 pp.
- [C] Con la combinación realista se cumplen a la vez la reducción de deuda y un déficit <3 %, pero solo si llegan la consolidación de 15.000 M€ y unas reformas de ~0,6 % del PIB; añadir la defensa al 3,5 % sin financiación adicional rompe el límite del 3 % hacia 2033-36.

### Gaps
- El modelo es determinista y de una sola ecuación: no tiene reglas de reacción, efectos de segunda ronda de la inflación sobre las pensiones, riesgo de prima ni retroalimentación dinámica de las rebajas (que defienden los partidos y no tiene estimación independiente). El deflactor, el tipo marginal, el ajuste stock-flujo y las elasticidades son supuestos propios.

## 4. Espacio fiscal real (M€) para rebajas o más gasto dentro de las reglas UE

### Takeaway
**A políticas constantes, el espacio es negativo:** antes de cualquier medida nueva falta un ajuste de ~10.000-15.000 M€ para cumplir las reglas (AIReF: ~15.000 M€; el modelo: −0,5 a −0,8 % del PIB, unos 10.000-14.000 M€). Solo **después** de la consolidación de la AIReF aparece un margen de **~8.000-11.000 M€ anuales** (0,4-0,6 % del PIB) frente a las salvaguardas de deuda y déficit. Ese margen desaparece con +100 pb en los tipos y se vuelve negativo con −0,5 pp de crecimiento. Además, la regla operativa (gasto neto) obliga a compensar con otras medidas cualquier rebaja discrecional de impuestos.

### Cited Findings
- Senda de gasto neto: 3,2 % (2027) y 3,0 % (2028), frente a un crecimiento previsto del 5,1 % en 2026 — [DOUE C/2026/3922](https://www.boe.es/doue/2026/3922/Z00001-00012.pdf) [V]. La AIReF estima que el gasto crecerá un 5,1 % en 2027 — [Vozpópuli](https://www.vozpopuli.com/economia/macroeconomia/el-gobierno-incumplira-ya-este-ano-los-compromisos-fiscales-con-bruselas-segun-la-airef.html) [P]
- AIReF: hacen falta ~15.000 M€ de ajuste adicional en 2027-28 incluso con la cláusula de defensa; con políticas actuales, España incumplirá el plan pactado — informes previos y [El Independiente](https://www.elindependiente.com/economia/2026/06/25/airef-alerta-gobierno-forme-2027-tendra-aplicar-medidas-fiscales-cumplir-bruselas/amp/) [P]
- La cláusula de escape por defensa (hasta el 1,5 % del PIB, solo 2025-2028) solo vale para gasto en defensa, no para rebajas fiscales ni otros gastos — [DOUE C/2026/3922](https://www.boe.es/doue/2026/3922/Z00001-00012.pdf) [V]; [ETUC](https://est.etuc.org/2025/03/27/national-escape-clause-increased-defence-expenditure-within-the-stability-and-growth-pact/) [P]

**Cálculo del espacio [C]** (medida permanente desde 2027; PIB de 2027 del modelo = 1.880 mm€). Criterios: (a) salvaguarda de deuda, que baje ≥1 pp/año de media en 2026-2031; (b) déficit ≤3 % todos los años 2027-2036; (c) deuda de 2036 ≤ deuda de 2026.
| Base | Choque | (a) salvaguarda deuda | (b) déficit ≤3 % | (c) deuda estable |
|---|---|---|---|---|
| Políticas constantes | ninguno | −0,51 % (−10 mm€) | −0,77 % (−14 mm€) | −0,01 % (0) |
| Políticas constantes | +100 pb | −0,96 % (−18 mm€) | −1,44 % (−27 mm€) | −0,58 % (−11 mm€) |
| Políticas constantes | −0,5 pp g | −1,69 % (−32 mm€) | −2,40 % (−45 mm€) | −1,53 % (−29 mm€) |
| Tras consolidación AIReF | ninguno | **+0,41 % (+8 mm€)** | **+0,58 % (+11 mm€)** | +1,17 % (+22 mm€) |
| Tras consolidación AIReF | +100 pb | −0,04 % (−1 mm€) | −0,10 % (−2 mm€) | +0,59 % (+11 mm€) |
| Tras consolidación AIReF | −0,5 pp g | −0,77 % (−14 mm€) | −1,05 % (−20 mm€) | −0,35 % (−7 mm€) |
(Positivo = margen para bajar impuestos o gastar más; negativo = ajuste necesario.)

### Inferences
- [C] Orden de magnitud del espacio real: **cero o negativo hoy**. Tras un ajuste de ~15.000 M€, unos **8.000-11.000 M€ anuales** en el escenario central, que se esfuman con choques moderados. Es entre 6 y 10 veces menos que las rebajas de Vox/SALF y ~1/3 del coste de la defensa al 3,5 %.
- [C] Lo que es "fiscalmente posible" sin romper las reglas: o consolidación + defensa moderada (2,5 %) + rebaja pequeña (≤0,5 % del PIB) financiada con eficiencia y fraude, o rebajas mayores solo si se compensan una a una con recortes identificados. Defensa al 3,5 % requiere ~1,4 pp del PIB de financiación nueva a partir de 2029, cuando expira la cláusula.
- [C] Las reformas de productividad son la única palanca que amplía el espacio sin coste directo (+0,4 pp de potencial ≈ −6,5 pp de deuda en 2036 en el modelo), pero su efecto es lento e incierto.

### Gaps
- El espacio se mide frente a salvaguardas aproximadas, no frente a la senda exacta de gasto neto revisada ni al saldo estructural (no hay output gap en el modelo). La salvaguarda del 1 pp/año se cita de memoria del Reglamento 2024/1263, sin releer el texto en esta sesión. No hay estimación oficial (AIReF, CE) del espacio fiscal en M€, salvo los ~15.000 M€ de ajuste.
