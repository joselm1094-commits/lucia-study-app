from datetime import date as D
hoy=D(2026,12,5)
# 1) Formación de gobierno: elección -> investidura (fuente: Congreso, sesiones de investidura)
form=[("XI/XII (20D-2015 + repetición 26J-2016)",D(2015,12,20),D(2016,10,29)),
      ("XIII/XIV (28A-2019 + repetición 10N-2019)",D(2019,4,28),D(2020,1,7)),
      ("XV (23J-2023)",D(2023,7,23),D(2023,11,16)),
      ("XVI (29N-2026, en curso a 5-12-2026)",D(2026,11,29),hoy)]
tot=0
for n,a,b in form:
    d=(b-a).days; tot+=d; print(f"{n}: {d} días")
per=(hoy-D(2015,12,20)).days
print("Total elección->investidura 2015-2026:",tot,"días;",f"{tot/per*100:.1f}% de los {per} días desde 20-12-2015")
print("Sin el periodo en curso:",tot-(hoy-D(2026,11,29)).days)
# 2) Presupuestos: años 2015-2026 sin PGE aprobada al iniciar el ejercicio (BOE)
pge={2015:D(2014,12,26),2016:D(2015,10,29),2017:D(2017,6,27),2018:D(2018,7,3),2019:None,2020:None,
     2021:D(2020,12,30),2022:D(2021,12,28),2023:D(2022,12,23),2024:None,2025:None,2026:None}
full=[y for y,f in pge.items() if f is None]
part=[y for y,f in pge.items() if f and f.year==y]
print("Años con prórroga todo el año:",full,f"{len(full)}/12 = {len(full)/12*100:.1f}%")
print("Años con prórroga parcial:",part,"; total años que empezaron sin PGE:",len(full)+len(part),f"= {(len(full)+len(part))/12*100:.1f}%")
dias=0
for y,f in pge.items():
    ini=D(y,1,1); fin=D(y,12,31)
    if f is None: dias+=(fin-ini).days+1
    elif f.year==y: dias+=(f-ini).days  # hasta la fecha de la ley (aprox.; entra en vigor al día siguiente de su publicación)
print("Días con presupuesto prorrogado 2015-2026 (aprox.):",dias,f"= {dias/((D(2026,12,31)-D(2015,1,1)).days+1)*100:.1f}%")
# 3) Ratio decretos-ley / leyes por legislatura (Economist & Jurist 31-10-2026; XV también calculado con BOE)
leg={"VI Aznar (1996-2000)":(85,220),"VII Aznar (2000-04)":(42,192),"X Rajoy (2011-15)":(76,169),
     "XII tramo Sánchez (2018-19)":(35,18),"XIV (2019-23)":(99,117),"XV (2023-26) E&J":(57,33),
     "XV (2023-26) BOE ley ord.+org. (cota inferior 28)":(57,28),"XV Demócrata 21+12":(57,33)}
for k,(r,l) in leg.items(): print(f"{k}: {r}/{l} = {r/l:.2f}")
# RDL XV con numeración BOE: 6-8/2023 (3), 9 en 2024, 16 en 2025, 1-29/2026 hasta 6-10-2026
print("RDL XV según numeración BOE:",3+9+16+29, "; RDL tras disolución (30-44/2026, hasta 24-11):",44-29)
# Italia XIX (Camera 13-9-2026): 141 DL; 351 leyes (120 conversión)
print("Italia XIX: DL/leyes totales",round(141/351,2),"; DL/leyes no de conversión",round(141/228,2))
# Elecciones generales 2015-2026
es=6; print("Elecciones generales España 2015-2026:",es,"en",round(per/365.25,1),"años -> 1 cada",round(per/365.25/ (es-1),2),"años (intervalo medio entre elecciones)")
