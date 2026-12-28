import sys,random; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n381; from n381 import *
random.seed(int(sys.argv[1])); x='_00bafa54'; wb=open(S+'/w24c.cpp').read()
L1=['igf = &gf;','ipf = &pf;','ign = &gn;','ipn = &pn;','igc = &gc;','ipc = &pc;']; L2=['*ipf = a;','*ipn = a;','*ipc = b;']; L3=['*igf = a;','*ign = b;','*igc = c;']
Q0=wb[wb.index('cl = w == 1'):wb.index('if (f != 0)')].strip(); A='cl = w == 1; wr = false;'; B='fi = f; st = sti; cvt = 0;'
PF2='sa = &f->a; sb = &f->b;'; assert PF2 in wb
J=[]
def sh(l,p):
  l=l[:]
  if random.random()<p: 
    for _ in range(random.choice((1,1,2,3))): i,j=random.sample(range(len(l)),2); l.insert(j,l.pop(i))
  return ' '.join(l)
for n in range(150):
  t=wb; k=[]
  for l,p in ((L1,.6),(L2,.35),(L3,.35),(['cl = w == 1;','wr = false;'],.3),(['sa = &f->a;','sb = &f->b;'],.3),(B.replace('; ',';|').split('|'),.4)):
    o=' '.join(l); w=sh(l,p); t=t.replace(o,w); k.append(w if w!=o else '')
  if random.random()<.3: t=t.replace('setp(0, 0); setg(0, 0, 0); }','setg(0, 0, 0); setp(0, 0); }'); k.append('PG')
  c='Sb_X() : loc('.replace('_X',x); assert c in t
  J.append((t,tuple(k)))
R1=run('00baf4d4','_ZN10W_00bafa54C2Ev',J,['-O2']); print([(q[0],J[q[2]][1]) for q in R1][:8])
R2={q[2]:q[0] for q in run('00baffd4','_Z41__static_initialization_and_destruction_0ii',J,['-O2'])}
print([(q[0],R2[q[2]],J[q[2]][1]) for q in R1 if R2[q[2]]<=2][:8])
