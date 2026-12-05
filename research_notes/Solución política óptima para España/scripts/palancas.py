# Calculos de coste/beneficio de palancas para España (dic-2026)
PIB25 = 1_690_012  # M EUR, INE CNA 18-sep-2026
g_nom = 0.04       # supuesto crecimiento nominal anual
def pib(y): return PIB25*(1+g_nom)**(y-2025)
print(f"PIB 2025 {PIB25:,.0f} M; PIB 2030 (4% nominal) {pib(2030):,.0f} M; 2035 {pib(2035):,.0f} M")

print("\n== I+D ==")
for base in (1.49, 1.50):
    for obj in (2.2, 2.24, 3.0):
        gap=(obj-base)/100
        print(f"base {base}% -> {obj}%: +{gap*PIB25:,.0f} M/año a PIB2025; en 2030 +{gap*pib(2030):,.0f} M")
# reparto publico: escenarios 33%, 50%, 100% del gap financiado por AAPP
for obj in (2.2,3.0):
    gap=(obj-1.49)/100*PIB25
    print(f"  {obj}%: coste público si AAPP financia 33/50/100%: "+", ".join(f"{s*gap:,.0f}" for s in (0.33,0.5,1.0)))
# trayectoria lineal 2026-2030 a 2,2%: gasto adicional acumulado
acc=sum(((1.49+(2.2-1.49)*(y-2025)/5)-1.49)/100*pib(y) for y in range(2026,2031))
print(f"  Acumulado adicional 2026-2030 rampa lineal a 2,2%: {acc:,.0f} M")
acc3=sum(((1.49+(3.0-1.49)*(y-2025)/10)-1.49)/100*pib(y) for y in range(2026,2036))
print(f"  Acumulado adicional 2026-2035 rampa lineal a 3,0%: {acc3:,.0f} M")
# beneficio Zagamé (UE): 3% -> +795.000 M PIB anual 2025 sobre PIB UE ~ 12,3 bn 2010 (supuesto) => ~6,5% PIB
print(f"  Zagamé 2010 escalado: 795/12300 = {795/12300*100:.1f}% PIB UE (escala ilustrativa)")

print("\n== Defensa ==")
base_lo, base_hi = 2.0, 2.1
for obj in (2.5, 3.0, 3.5, 5.0):
    lo=(obj-base_hi)/100*PIB25; hi=(obj-base_lo)/100*PIB25
    print(f"{obj}%: +{lo:,.0f} a +{hi:,.0f} M/año (PIB2025); en 2035: +{(obj-base_hi)/100*pib(2035):,.0f} a +{(obj-base_lo)/100*pib(2035):,.0f} M")
mults={"Oxford Econ 0,6":0.6,"Oxford 0,8":0.8,"BCE 0,93":0.93,"FMI WEO ~1":1.0,"FMI WP UE 1,3 impacto":1.3,"FMI WP UE 1,9 a 2-3 años":1.9}
for obj in (2.5,3.5):
    d=(obj-2.0)/100*PIB25
    print(f"  Efecto PIB de pasar a {obj}% (Δ={d:,.0f} M):")
    for k,m in mults.items():
        print(f"    {k}: {d*m:,.0f} M = {d*m/PIB25*100:.2f}% PIB")
# importaciones: FMI WP ~ multiplicador 3 baja importación vs 1 alta
d=(2.5-2.0)/100*PIB25
print(f"  2,5%: baja intensidad importadora (m≈3): {d*3/PIB25*100:.1f}% PIB; alta (m≈1): {d/PIB25*100:.1f}% PIB")

print("\n== Interconexiones ==")
# Golfo de Bizkaia: 2.800 -> 5.000 MW
add=5.0-2.8
for cost in (2800, 3000, 3500):  # M EUR total (no verificado, rango)
    print(f"Bizkaia coste {cost} M / +{add:.1f} GW = {cost/add:,.0f} M/GW")
cap_gen=(125,135)  # GW instalados (supuesto, no verificado)
for C in cap_gen:
    need=0.15*C
    for actual in (2.8,5.0+0.0):
        for cpg in (1000,1360,1800):
            pass
    print(f"Cap gen {C} GW: 15% = {0.15*C:.1f} GW; con ~3 GW Francia faltan ~{0.15*C-3:.1f} GW; tras Bizkaia (5 GW) faltan {0.15*C-5:.1f} GW")
for C in cap_gen:
    gap=0.15*C-5
    print(f"  coste de cubrir {gap:.1f} GW a 1.000/1.360/1.800 M/GW: "+", ".join(f"{gap*c:,.0f}" for c in (1000,1360,1800))+" M")
# renta de congestión / valor de arbitraje Bizkaia
for spread in (10,20,24):
    for util in (0.5,0.7):
        v=add*1000*8760*util*spread/1e6
        print(f"  arbitraje +2,2 GW, spread {spread} €/MWh, uso {util:.0%}: {v:,.0f} M/año")

print("\n== Español ==")
print(f"16% del PIB (estudio 2017) aplicado a PIB2025: {0.16*PIB25:,.0f} M (extrapolación, supuesto de cuota constante)")

print("\n== Paquete combinado (coste anual a PIB 2025) ==")
id_pub = 0.5*(2.2-1.49)/100*PIB25
def_ = (2.5-2.0)/100*PIB25
inter = 22000/10  # 22.000 M repartidos 10 años, en buena parte tarifa/BEI/CEF (no presupuesto)
tot=id_pub+def_+inter
print(f"I+D pública a 2,2% (50%): {id_pub:,.0f}; defensa 2,5%: {def_:,.0f}; interconexión/año: {inter:,.0f}; total {tot:,.0f} M = {tot/PIB25*100:.2f}% PIB")
tot2=(3.0-1.49)/100*PIB25*0.5+(3.5-2.0)/100*PIB25+inter
print(f"Escenario ambicioso (I+D 3% con 50% público, defensa 3,5%): {tot2:,.0f} M = {tot2/PIB25*100:.2f}% PIB")
# comparar con pensiones +3,4% PIB 2050 (AIReF), déficit 2,4-2,6%
print(f"Pensiones +3,4% PIB (AIReF a 2050) a PIB2025 = {0.034*PIB25:,.0f} M")
# Coste de intereses de financiar con deuda: 1% PIB/año durante 10 años al 3,0-3,5%
for r in (0.03,0.035):
    debt=0.01*10
    print(f"  financiar 1% PIB/año 10 años con deuda: +10 pp deuda; intereses ~{debt*r*100:.2f}% PIB/año a r={r}")
