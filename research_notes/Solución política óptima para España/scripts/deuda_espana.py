"""Dinamica de deuda AAPP Espana 2026-2036. Ejecutar: python3 -I deuda_espana.py
d_t = d_{t-1}(1+i_t)/(1+g_t) - pb_t + sfa_t   (todo en % PIB; i = tipo implicito, g = crecimiento nominal)
"""
YEARS = list(range(2026, 2037))
D0 = 100.5            # deuda/PIB fin 2025 (Eurostat, 21-oct-2026)
GDP25 = 1_690_012     # PIB nominal 2025, M EUR (Eurostat nama_10_gdp, 2-dic-2026)
I0 = 2.49             # tipo implicito 2025 = intereses 2025 / deuda 2024 (40.432/1.620.578)
ROLL = 0.14           # fraccion de la deuda que se refinancia/reprecia cada ano (vida media ~8 anos + nueva deuda)
MARG = 3.3            # tipo medio de nuevas emisiones (mezcla letras/bonos; 10a ~3,85 % nov-26) SUPUESTO
# Crecimiento real base: CE otono-26 (2026-28), FMI WEO (1,7 en 2029-31), luego descenso por envejecimiento
REAL = dict(zip(YEARS, [2.6, 2.1, 1.9, 1.7, 1.7, 1.7, 1.6, 1.6, 1.5, 1.5, 1.5]))
DEFL = dict(zip(YEARS, [3.4, 2.7, 2.2, 2.0, 2.0, 2.0, 2.0, 2.0, 2.0, 2.0, 2.0]))  # SUPUESTO
# Saldo primario a politicas constantes: AIReF nov-26 (deficit 2,8 % 2026; 2,6 % 2027) => pb -0,4/-0,1;
# despues deriva por envejecimiento -0,10 pp/ano (pensiones +0,15-0,19 pp/ano, Ageing Report 2024, neto de MEI)
PB_BASE = {2026: -0.4, 2027: -0.1}
for y in YEARS[2:]:
    PB_BASE[y] = PB_BASE[y - 1] - 0.10
SFA = {y: (0.5 if y <= 2027 else 0.2) for y in YEARS}  # ajuste stock-flujo (media 2022-25 ~1 % PIB) SUPUESTO
MULT = 0.5            # multiplicador fiscal de impacto (1 ano) sobre el crecimiento real
FEED = 0.3            # mejora del saldo primario por punto acumulado de PIB real extra (gasto rigido)


def ramp(start, end, total, years=YEARS):
    """medida que crece linealmente de 0 a 'total' (% PIB) entre start y end y se mantiene."""
    out = {}
    for y in years:
        if y < start:
            out[y] = 0.0
        elif y >= end:
            out[y] = total
        else:
            out[y] = total * (y - start + 1) / (end - start + 1)
    return out


def run(dpb=None, dgrowth=None, rate_shock=0.0, growth_shock=0.0, sfa=SFA, label=""):
    dpb = dpb or {y: 0.0 for y in YEARS}          # cambio discrecional del saldo primario (+ = consolidacion)
    dgrowth = dgrowth or {y: 0.0 for y in YEARS}  # pp extra de crecimiento potencial
    d, i, gdp = D0, I0, GDP25
    prev_dpb, level_gap = 0.0, 0.0
    rows = []
    for y in YEARS:
        imp = dpb[y] - prev_dpb
        prev_dpb = dpb[y]
        real = REAL[y] + dgrowth[y] - growth_shock - MULT * imp
        level_gap += dgrowth[y] - growth_shock
        g = (1 + real / 100) * (1 + DEFL[y] / 100) - 1
        i = i + ROLL * ((MARG + rate_shock) - i)
        pb = PB_BASE[y] + dpb[y] + FEED * level_gap
        interest = i / 100 * d / (1 + g)
        d = d * (1 + i / 100) / (1 + g) - pb + sfa[y]
        gdp *= 1 + g
        rows.append(dict(y=y, d=d, pb=pb, def_=interest - pb, int=interest, i=i, g=g * 100, gdp=gdp))
    return rows


S = {}
S["1 Politicas constantes"] = {}
cons = {y: 0.0 for y in YEARS}
for y in YEARS:  # AIReF: ~15.000 M EUR (0,8 % PIB) en 2027-28, + 0,2 pp/ano 2029-31 (ajuste a 7 anos)
    cons[y] = {2026: 0, 2027: 0.4, 2028: 0.8, 2029: 1.0, 2030: 1.2}.get(y, 1.4)
S["2 Consolidacion AIReF"] = dict(dpb=cons)
S["3a Rebaja fiscal 64.000 M (Vox, propia)"] = dict(dpb={y: -v for y, v in ramp(2027, 2028, 3.6).items()})
S["3b Rebaja fiscal 1 % PIB (~18.000 M, PP ilustr.)"] = dict(dpb={y: -v for y, v in ramp(2027, 2028, 1.0).items()})
S["3c Rebaja 85.000 M (Hacienda, IRPF Vox)"] = dict(dpb={y: -v for y, v in ramp(2027, 2028, 4.7).items()})
S["4a Defensa 3,5 % en 2035"] = dict(dpb={y: -v for y, v in ramp(2027, 2035, 1.4).items()})
S["4b Defensa 2,5 % en 2030"] = dict(dpb={y: -v for y, v in ramp(2027, 2030, 0.4).items()})
eff, fraud = ramp(2027, 2030, 0.5), ramp(2027, 2030, 0.5)
prod = ramp(2028, 2031, 0.4)
S["5 Reformas (efic. 0,5 + fraude 0,5 + prod. +0,4)"] = dict(dpb={y: eff[y] + fraud[y] for y in YEARS}, dgrowth=prod)
# 6 combinacion realista: consolidacion AIReF 0,8 pp (2027-28) + defensa 2,5 % en 2030 + rebaja 0,5 % PIB
#   + eficiencia 0,3 + fraude 0,3 + productividad +0,3
d6 = {y: min(cons[y], 0.8) - ramp(2027, 2030, 0.4)[y] - ramp(2027, 2028, 0.5)[y]
      + ramp(2027, 2030, 0.3)[y] * 2 for y in YEARS}
S["6 Combinacion realista"] = dict(dpb=d6, dgrowth=ramp(2028, 2031, 0.3))
d6b = {y: d6[y] - (ramp(2027, 2035, 1.4)[y] - ramp(2027, 2030, 0.4)[y]) for y in YEARS}
S["6b Realista + defensa 3,5 % en 2035"] = dict(dpb=d6b, dgrowth=ramp(2028, 2031, 0.3))


def pick(rows, y):
    return next(r for r in rows if r["y"] == y)


if __name__ == "__main__":
    print(f"{'Escenario':48s} {'d2027':>6s} {'d2030':>6s} {'d2036':>6s} {'def30':>6s} {'def36':>6s} {'int36':>6s} | {'+100pb 36':>9s} {'-0,5g 36':>8s} {'ambos 36':>8s} {'SFA0 36':>8s}")
    for k, kw in S.items():
        r = run(**kw)
        r1 = run(**kw, rate_shock=1.0)
        r2 = run(**kw, growth_shock=0.5)
        r3 = run(**kw, rate_shock=1.0, growth_shock=0.5)
        r4 = run(**kw, sfa={y: 0.0 for y in YEARS})
        print(f"{k:48s} {pick(r,2027)['d']:6.1f} {pick(r,2030)['d']:6.1f} {pick(r,2036)['d']:6.1f} "
              f"{pick(r,2030)['def_']:6.1f} {pick(r,2036)['def_']:6.1f} {pick(r,2036)['int']:6.1f} | "
              f"{pick(r1,2036)['d']:9.1f} {pick(r2,2036)['d']:8.1f} {pick(r3,2036)['d']:8.1f} {pick(r4,2036)['d']:8.1f}")
    print("\nTrayectoria escenario 1:")
    for r in run():
        print(f"{r['y']} d={r['d']:6.1f} pb={r['pb']:5.2f} int={r['int']:4.2f} def={r['def_']:4.2f} i={r['i']:4.2f} g={r['g']:4.2f} PIB={r['gdp']/1e3:7.0f} mm")
    # ESPACIO FISCAL: rebaja/gasto permanente X (% PIB, desde 2027) compatible con:
    #  (a) salvaguarda de deuda (Reg. 2024/1263): deuda >90 % baja >=1 pp/ano de media en 2027-2031 (desde 2026)
    #  (b) deficit <=3 % todos los anos 2027-2036 ; (c) deuda 2036 <= deuda 2026
    print("\nEspacio fiscal (permanente desde 2027) sobre base consolidacion AIReF y sobre politicas constantes:")
    for base_name, base in [("politicas constantes", {y: 0.0 for y in YEARS}), ("tras consolidacion AIReF", cons)]:
        for shock in [dict(), dict(rate_shock=1.0), dict(growth_shock=0.5)]:
            res = {}
            for crit in ["a", "b", "c"]:
                best = None
                for x100 in range(-300, 301):
                    x = x100 / 100
                    dp = {y: base[y] - (x if y >= 2027 else 0) for y in YEARS}
                    r = run(dpb=dp, **shock)
                    d26, d31, d36 = pick(r, 2026)["d"], pick(r, 2031)["d"], pick(r, 2036)["d"]
                    ok = {"a": (d26 - d31) / 5 >= 1.0,
                          "b": all(rr["def_"] <= 3.0 for rr in r if rr["y"] >= 2027),
                          "c": d36 <= d26}[crit]
                    if ok:
                        best = x
                res[crit] = best
            gdp27 = pick(run(), 2027)["gdp"]
            print(f"  base {base_name:25s} {str(shock):28s} " + "  ".join(
                f"{c}: {res[c]:+.2f}% PIB ({res[c]*gdp27/100/1000:+.0f} mm EUR)" if res[c] is not None else f"{c}: n/a"
                for c in "abc"))
