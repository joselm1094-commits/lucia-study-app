# Cuantificación de ahorros anticorrupción/competencia/recaudación para España (M€/año)
# Todas las cifras de entrada citadas en anticorrupcion_cuantificada.md
PIB_2025 = 1_690_012          # INE CNA rev. sept-2026, M€
# --- Contratación (OIReScon IAS 2025, datos 2024, vía Pixelware) ---
LICITADO_PBL = 113_091.4      # M€, 206.242 expedientes, sin contratos menores
NSP_PBL = 8_907.96            # negociado sin publicidad, M€ (7,88 %)
UNICO_VALOR = 20_025          # M€ adjudicado con licitador único (28,90 % del importe adjudicado, excl. NSP)
ADJ_EXCL_NSP = UNICO_VALOR / 0.2890
COMPRAS_OCDE = 0.116 * PIB_2025   # OCDE GaaG: 11,6 % PIB (2021) aplicado a PIB 2025 (supuesto)
SB_ES, SB_UE, SB_DE = 0.33, 0.28, 0.20   # Single Market Scoreboard 2024

esc = {}
# (1a) licitador único -> media UE (bajo/central) o Alemania (alto)
# fracción de contratos de licitador único que pasan a >=2 licitadores = (SB_ES - objetivo)/SB_ES
# ahorro de precio por pasar de 1 a >=2 licitadores: 2,5 % (Dinamarca, por oferta adicional),
# 9 % (Finlandia, añadir 1 licitador a subasta de oferta única), 15 % (Finlandia, 1 -> 2+)
sb = {
 'bajo':    dict(base=UNICO_VALOR, obj=SB_UE, ahorro=0.025),
 'central': dict(base=UNICO_VALOR, obj=SB_UE, ahorro=0.09),
 'alto':    dict(base=0.289*COMPRAS_OCDE, obj=SB_DE, ahorro=0.15),
}
# (1b) más competencia en contratos con >=2 licitadores (excluye 1a para no duplicar)
# media actual ~2,94 licitadores; elasticidad 2-3 % por licitador adicional, decreciente
comp = {
 'bajo':    dict(base=ADJ_EXCL_NSP-UNICO_VALOR, extra=0.25, porlic=0.02),
 'central': dict(base=ADJ_EXCL_NSP-UNICO_VALOR, extra=0.5,  porlic=0.025),
 'alto':    dict(base=ADJ_EXCL_NSP-UNICO_VALOR, extra=1.0,  porlic=0.03),
}
# (1c) pasar parte del negociado sin publicidad a procedimiento abierto (no incluido en 1a/1b: OIReScon excluye NSP)
nsp = {'bajo': (0.25, 0.05), 'central': (0.5, 0.09), 'alto': (0.75, 0.15)}

# (2) Brecha de cumplimiento IVA (Comisión Europea, VAT Gap 2025, datos 2023)
GAP_ES_EUR, GAP_ES_PCT = 7_771, 0.076
VTTL = GAP_ES_EUR / GAP_ES_PCT
iva_obj = {'bajo': 0.060, 'central': 0.041, 'alto': 0.030}  # 6 %: mitad camino; 4,1 %: nivel España 2022 (~Portugal 3,6 %); 3 %: Finlandia

# (3) Afloramiento de economía sumergida (estimaciones 15,8 %-24 % PIB)
# pp de PIB aflorados y tipo efectivo SIN IVA (el IVA ya está en (2) -> evita doble cómputo)
sum_ = {'bajo': (0.01, 0.15), 'central': (0.02, 0.20), 'alto': (0.04, 0.25)}

print(f"VTTL implícito 2023: {VTTL:,.0f} M€ | adjudicado excl. NSP implícito: {ADJ_EXCL_NSP:,.0f} M€ | compras OCDE: {COMPRAS_OCDE:,.0f} M€")
tot = {}
for k in ['bajo', 'central', 'alto']:
    s = sb[k]; a1 = s['base'] * (SB_ES - s['obj']) / SB_ES * s['ahorro']
    c = comp[k]; a2 = c['base'] * c['extra'] * c['porlic']
    f, r = nsp[k]; a3 = NSP_PBL * f * r
    a4 = VTTL * (GAP_ES_PCT - iva_obj[k])
    pp, t = sum_[k]; a5 = PIB_2025 * pp * t
    total = a1 + a2 + a3 + a4 + a5
    tot[k] = total
    print(f"\n[{k}]")
    print(f" 1a licitador único -> objetivo {s['obj']:.0%}: {a1:,.0f} M€")
    print(f" 1b +{c['extra']} licitadores x {c['porlic']:.1%}: {a2:,.0f} M€")
    print(f" 1c NSP -> abierto ({f:.0%} a {r:.0%} ahorro): {a3:,.0f} M€")
    print(f"  Subtotal contratación: {a1+a2+a3:,.0f} M€ ({(a1+a2+a3)/PIB_2025:.3%} PIB)")
    print(f" 2 brecha IVA 7,6 % -> {iva_obj[k]:.1%}: {a4:,.0f} M€")
    print(f" 3 sumergida: {pp:.0%} PIB x {t:.0%} (sin IVA): {a5:,.0f} M€")
    print(f" TOTAL: {total:,.0f} M€ ({total/PIB_2025:.2%} PIB)")
print("\nReferencias de techo: CNMC 2015 = 47.500 M€ (25 % x 18,5 % PIB, cifra de TI, no estimación propia);"
      f" PwC/Ecorys 3-4,4 % del valor sobre licitado: {0.03*LICITADO_PBL:,.0f}-{0.044*LICITADO_PBL:,.0f} M€")
