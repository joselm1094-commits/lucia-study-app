import math
C={'PP':132,'UPN-PP':2,'PSOE':117,'Vox':52,'ERC':11,'Frente Amplio':10,'EH Bildu':7,'Junts':5,'Adelante':4,'Compromís':3,'PNV':3,'BNG':2,'CCa':2}
assert sum(C.values())==350
LO=176; T35=math.ceil(350*3/5); T23=math.ceil(350*2/3); REF=math.ceil(350/10)
print('Congreso: LO',LO,'3/5',T35,'2/3',T23,'referendum 1/10',REF)
def s(*k): return sum(C[x] for x in k)
blocs={
 'PP+UPN':s('PP','UPN-PP'),
 'PP+UPN+Vox':s('PP','UPN-PP','Vox'),
 'PP+UPN+Vox+CCa':s('PP','UPN-PP','Vox','CCa'),
 'PP+UPN+Vox+Junts+PNV+CCa':s('PP','UPN-PP','Vox','Junts','PNV','CCa'),
 'PP+UPN+PSOE':s('PP','UPN-PP','PSOE'),
 'PP+UPN+PSOE+PNV+CCa':s('PP','UPN-PP','PSOE','PNV','CCa'),
 'PP+UPN+Vox+PSOE':s('PP','UPN-PP','Vox','PSOE'),
 'Izquierda+nacionalistas (sin PP/Vox/UPN)':350-s('PP','UPN-PP','Vox'),
 'PSOE+FA+Compromís':s('PSOE','Frente Amplio','Compromís'),
}
for k,v in blocs.items():
  print(f'{k:45s} {v:4d}  LO:{v>=LO}  3/5:{v>=T35} (falta {max(0,T35-v)})  2/3:{v>=T23} (falta {max(0,T23-v)})')
print('Minoria de bloqueo 3/5 (>=141):',350-T35+1,' de 2/3 (>=117):',350-T23+1)
print('PSOE solo bloquea 3/5?',C['PSOE']>=350-T35+1,' bloquea 2/3?',C['PSOE']>=350-T23+1)
print('Vox solo bloquea 2/3?',C['Vox']>=350-T23+1, ' puede forzar referendum art.167.3?',C['Vox']>=REF)
print('Izq sin PSOE (FA+Comp+ERC+Bildu+Adelante+BNG):',s('Frente Amplio','Compromís','ERC','EH Bildu','Adelante','BNG'),'>=35?')
# Senado
S=267; S35=math.ceil(S*3/5); S23=math.ceil(S*2/3); SAB=S//2+1; SREF=math.ceil(S/10)
PP_S=128+23; VOX_S=5; PSOE_izq=70+19  # 19 PSOE designados (Telemadrid); Infobae da 21 designados izq
print('\nSenado',S,'abs',SAB,'3/5',S35,'(3/5 exacto',S*3/5,')','2/3',S23,'ref 1/10',SREF)
for k,v in {'PP(+UPN)':PP_S,'PP+Vox':PP_S+VOX_S,'PP+Vox+PSOE/izq electos y design.':PP_S+VOX_S+PSOE_izq}.items():
  print(f'{k:35s} {v}  abs:{v>=SAB} 3/5:{v>=S35} (falta {max(0,S35-v)}) 2/3:{v>=S23} (falta {max(0,S23-v)})')
print('Izq+PSOE senado (70+19..21)=',70+19,'-',70+21,' >= minoria bloqueo 3/5 (',S-S35+1,')?')
