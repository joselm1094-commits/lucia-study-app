import sys; sys.path.insert(0, "/tmp/claude-0/-home-user-lucia-study-app/54b369fb-1327-5fa6-a42a-f56c36e4550e/scratchpad/scripts")
import deuda_espana as m
m.FEED = 0.0
for k in ["1 Politicas constantes", "5 Reformas (efic. 0,5 + fraude 0,5 + prod. +0,4)", "6 Combinacion realista"]:
    kw = m.S[k]
    print(k, "FEED=0: 2036", round(m.pick(m.run(**kw),2036)['d'],1), " -0,5g:", round(m.pick(m.run(**kw, growth_shock=0.5),2036)['d'],1))
m.FEED = 0.3
# productividad sola
r = m.run(dgrowth=m.ramp(2028,2031,0.4)); print("solo productividad +0,4: 2030", round(m.pick(r,2030)['d'],1), "2036", round(m.pick(r,2036)['d'],1))
# defensa 3,5 coste en M EUR 2035
g = {r['y']: r['gdp'] for r in m.run()}
print("Coste anual defensa 3,5% (1,4 pp) en 2035:", round(1.4*g[2035]/100/1000,1), "mm; 2,5% (0,4pp) en 2030:", round(0.4*g[2030]/100/1000,1), "mm")
print("PIB 2026/2027 modelo:", round(g[2026]/1000), round(g[2027]/1000))
print("1% PIB 2027 =", round(g[2027]/100/1000,1), "mm; 64.000 M =", round(64000/g[2027]*100,2), "% PIB 2027; 85.000 =", round(85000/g[2027]*100,2), "; 80.000 =", round(80000/g[2027]*100,2))
