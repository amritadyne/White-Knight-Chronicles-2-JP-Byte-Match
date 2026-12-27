from nb import *
import itertools
exec(re.search(r"(?m)^Z=.*\ndef z.*",open(S+'/n1.py').read())[0])
E=[]
for o in [(0,4,1,2,3),(3,2,1,4,0),(0,1,2,3,4),(4,3,2,1,0)]:
  b=z(5,o)[0][1]
  for lv in ['virtual ~%s() {}','virtual ~%s();','']:
    for n in range(1,4):
      s='';p='B0$'
      for i in range(n): nm='X%d$'%i; s+='struct %s : %s { %s() {} %s };\n'%(nm,p,nm,lv%nm if lv else ''); p=nm
      E.append([(Z,s+b.replace(': B0$',': '+p))])
  for f in range(1,5):
    k=b.replace('Cv$() { ','Cv$() { ')
    E.append([(Z,'struct C0$ : B0$ { int '+', '.join('g%d'%i for i in range(f))+'; C0$() : '+', '.join('g%d(0)'%i for i in range(f))+' {} virtual ~C0$() {} };\nstruct Cv$ : C0$ { int '+', '.join('g%d'%i for i in range(f,5))+'; Cv$(); virtual ~Cv$(); };\nCv$::Cv$() { '+' '.join('g%d = 0;'%i for i in o if i>=f)+' }')])
N('00b23cfc','00b23bcc',E,show=1500)
