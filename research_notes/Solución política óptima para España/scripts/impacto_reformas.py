"""Cálculos de impacto económico de reformas institucionales para España.
Todas las cifras de entrada están citadas en las notas (impacto_economico_reformas.md).
Ejecutar con: python3 -I impacto_reformas.py
"""
import math

# ---------------- Datos base ----------------
PIB_2025 = 1_690_012e6       # € corrientes, Eurostat nama_10_gdp (B1GQ, CP_MEUR), 2025
PIB_2024 = 1_598_588e6
CREC_NOMINAL_2026 = 0.045    # SUPUESTO (no verificado): ~2,1-2,2 % real + ~2,3 % deflactor
PIB_2026 = PIB_2025 * (1 + CREC_NOMINAL_2026)

def eur(x):  # miles de millones
    return f"{x/1e9:,.1f} mil M€".replace(",", "X").replace(".", ",").replace("X", ".")
def pct(x, d=2):
    return f"{x*100:.{d}f} %".replace(".", ",")

print("NOTA: (a) es ahorro fiscal anual (gasto), (b) y (c) son ganancias de nivel de PIB a largo plazo.")
print("PIB 2025 (Eurostat):", eur(PIB_2025), "| PIB 2026 supuesto:", eur(PIB_2026))
print()

# ---------------- (a) Contratación pública ----------------
print("=== (a) Ahorro anual por menor sobrecoste en contratación pública ===")
PROC_OCDE = 0.1092    # % PIB 2024, OCDE Government at a Glance 2025 (incluye transferencias sociales en especie)
PUB_TED   = 0.032     # % PIB publicado en TED (Single Market Scoreboard 2024)
SB_ES, SB_DE, SB_VERDE = 0.33, 0.20, 0.10   # cuota de oferta única: ES, DE, umbral "verde"
REBAJA_LICITADOR = 0.021   # CNMC 2019: -2,1 % por licitador adicional (lote)
AHORRO_ABIERTO = 0.10      # CNMC 2019: ~10 % menos en procedimiento abierto vs otros
escenarios_a = {
    # nombre: (base %PIB, ahorro medio sobre la base, descripción)
    "bajo":    (PUB_TED, (SB_ES - SB_DE) * REBAJA_LICITADOR,
                "Base = contratos publicados en TED (3,2 % PIB); la oferta única baja de 33 % a 20 % (Alemania) y esos contratos ganan 1 licitador (-2,1 %)."),
    "central": (PROC_OCDE * 0.5, 0.03,
                "Base = 50 % de la contratación OCDE (supuesto: parte licitable); ahorro medio 3 % (≈1,5 licitadores más, CNMC; extremo bajo de ProZorro/CGD +3 %)."),
    "alto":    (PROC_OCDE, AHORRO_ABIERTO,
                "Base = toda la contratación OCDE (10,9 % PIB); ahorro 10 % (diferencial abierto/no abierto CNMC; ProZorro Market >10 %, KSE)."),
}
res_a = {}
for k, (base, ahorro, desc) in escenarios_a.items():
    g = base * ahorro
    res_a[k] = g
    print(f"{k:8s}: base {pct(base,1)} PIB × ahorro {pct(ahorro,2)} = {pct(g,3)} PIB = {eur(g*PIB_2025)} (2025) / {eur(g*PIB_2026)} (2026)")
    print("          ", desc)
print("Techo no creíble (CNMC 2017, sobrecoste 'hasta 25 %' ≈ 4,6 % PIB):", eur(0.046*PIB_2025))
print()

# ---------------- (b) Mitad de la brecha WGI con Alemania ----------------
print("=== (b) Ganancia a largo plazo por cerrar la mitad de la brecha WGI con Alemania ===")
wgi = {  # WGI 2024, estimate (unidades ≈ 1 desviación típica entre países)
    "Calidad regulatoria":   (0.56, 1.35),
    "Efectividad gobierno":  (1.16, 1.51),
    "Estado de derecho":     (0.91, 1.61),
    "Control corrupción":    (0.72, 1.76),
}
medio_gap = {k: (de - es) / 2 for k, (es, de) in wgi.items()}
for k, v in medio_gap.items():
    print(f"  {k:22s}: brecha {2*v:.2f} DT -> mitad {v:.3f} DT")
mg_rq = medio_gap["Calidad regulatoria"]
mg_avg = sum(medio_gap.values()) / 4
print(f"  Mitad de brecha media 4 dimensiones: {mg_avg:.3f} DT")
# Elasticidades (efecto en log PIB pc por 1 DT); Égert (OCDE): 'within' (conservador) y 'between'
EL_BAJA = 0.052      # Égert, estado de derecho, within: +5,2 % renta pc por 1 DT (la más conservadora)
EL_CENTRAL = (0.077 + 0.052 + 0.066 + 0.059) / 4   # media within de 4 indicadores institucionales
EL_ALTA = 0.077      # Égert, efectividad del gobierno, within (la mayor within)
EL_TECHO = 0.447     # Égert, estado de derecho, between (transversal): solo techo ilustrativo
EL_KK = math.log(2.0)   # Kaufmann-Kraay-Mastruzzi: factor 2-3 por 1 DT -> extremo inferior ln 2
res_b = {}
for nombre, el in [("bajo", EL_BAJA), ("central", EL_CENTRAL), ("alto", EL_ALTA)]:
    for etiqueta, mg in [("solo calidad regulatoria", mg_rq), ("media 4 dimensiones", mg_avg)]:
        g = math.exp(el * mg) - 1 if el > 0.2 else el * mg
        res_b[(nombre, etiqueta)] = g
        print(f"  {nombre:8s} (elast. {el:.3f}/DT), {etiqueta:25s}: +{pct(g)} PIB pc LP = {eur(g*PIB_2025)} /año a PIB 2025")
g_techo = math.exp(EL_TECHO * mg_rq) - 1
print(f"  Techo transversal Égert 'between' (0,447/DT) sobre calidad regulatoria: +{pct(g_techo)} -> NO usar como previsión")
g_kk = math.exp(EL_KK * mg_avg) - 1
print(f"  Ilustrativo KKM (factor 2 por DT, transversal IV): +{pct(g_kk)} -> NO usar como previsión")
print()

# ---------------- (c) Duración judicial civil hacia la mediana UE ----------------
print("=== (c) Reducir la duración judicial civil (1.ª instancia) hacia la mediana UE ===")
D_ES, D_UE = 444, 247     # días, CEPEJ 2023 (ficha España)
dlog = math.log(D_UE / D_ES)
print(f"  Duración {D_ES} -> {D_UE} días: cambio {pct(D_UE/D_ES-1,1)} (log {dlog:.3f})")
# Giacomelli y Menon (vía FMI WP/14/32): reducir a la mitad la duración -> tamaño medio empresa +8-12 %
el_size = [math.log(1.08)/math.log(2), math.log(1.12)/math.log(2)]
size_gain = [math.exp(-dlog * e) - 1 for e in el_size]
print(f"  Elasticidad tamaño/duración: {el_size[0]:.3f}-{el_size[1]:.3f} -> tamaño medio +{pct(size_gain[0],1)} a +{pct(size_gain[1],1)}")
# SUPUESTO EXPLÍCITO (no verificado): elasticidad productividad agregada / tamaño medio empresarial
eps = {"bajo": 0.05, "central": 0.10, "alto": 0.20}
res_c = {}
for k, e in eps.items():
    sg = {"bajo": size_gain[0], "central": sum(size_gain)/2, "alto": size_gain[1]}[k]
    g = (1 + sg) ** e - 1
    res_c[k] = g
    print(f"  {k:8s}: ε={e:.2f}, tamaño +{pct(sg,1)} -> PIB +{pct(g)} = {eur(g*PIB_2025)}/año")
# Contraste España-específico: García-Posada y Mora-Sanguinetti (convergencia provincial a la mejor): tamaño +0,6-2,8 %
for e in (0.05, 0.10, 0.20):
    lo, hi = (1.006**e - 1), (1.028**e - 1)
    print(f"  Contraste GP-MS (tamaño +0,6/2,8 %), ε={e:.2f}: PIB +{pct(lo,3)} a +{pct(hi,3)}")
# Canal inversión, Dejuán y Mora-Sanguinetti: -10 pp congestión -> +0,1 pp tasa de inversión empresarial
print("  Canal inversión (Dejuán y Mora-Sanguinetti 2021): -10 pp congestión -> +0,1 pp tasa inversión (efecto pequeño)")
print()

# ---------------- Suma con advertencia ----------------
print("=== Suma ingenua (NO sumar sin descontar solapamientos) ===")
for k in ("bajo", "central", "alto"):
    b = res_b[(k, "solo calidad regulatoria")]
    tot = res_a[k] + b + res_c[k]
    print(f"  {k:8s}: a {pct(res_a[k],2)} + b {pct(b,2)} + c {pct(res_c[k],2)} = {pct(tot,2)} PIB ({eur(tot*PIB_2025)})")
print("  El 'estado de derecho' del WGI ya recoge eficacia judicial (c) y 'control de la corrupción' recoge (a).")
print("  Regla prudente: tomar el máximo de (b) y (c) más (a), o descontar 30-50 % de la suma.")
for k in ("bajo", "central", "alto"):
    b = res_b[(k, "solo calidad regulatoria")]
    prud = res_a[k] + max(b, res_c[k])
    print(f"  {k:8s} prudente: {pct(prud,2)} PIB ({eur(prud*PIB_2025)})")
