import sys,random; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n381; from n381 import *
random.seed(int(sys.argv[1])); x='_00bb41b4'; wb=open(S+'/w27.cpp').read()
L1=['igf = &gf;','ipf = &pf;','ign = &gn;','ipn = &pn;','igc = &gc;','ipc = &pc;']; L2=['*ipf = a;','*ipn = a;','*ipc = b;']; L3=['*igf = a;','*ign = b;','*igc = c;']
A='cl = w == 1; wr = false; Sb_X<E>::init();'.replace('_X',x); B='fi = f; st = sti; cvt = 0;'
for q in (' '.join(L1),' '.join(L2),' '.join(L3),A,B): assert q in wb,q
J=[]
def sh(l,p):
  l=l[:]
  if random.random()<p: 
    for _ in range(random.choice((1,1,2,3))): i,j=random.sample(range(len(l)),2); l.insert(j,l.pop(i))
  return ' '.join(l)
for n in range(170):
  t=wb; k=[]
  for l,p in ((L1,.6),(L2,.35),(L3,.35),(A.split(' Sb')[0].replace('; ',';|').split('|')+['Sb'+A.split(' Sb')[1]],.4),(B.replace('; ',';|').split('|'),.4)):
    o=' '.join(l); w=sh(l,p); t=t.replace(o,w); k.append(w if w!=o else '')
  if random.random()<.3: t=t.replace('setp(0, 0); setg(0, 0, 0); }','setg(0, 0, 0); setp(0, 0); }'); k.append('PG')
  c='Sb_X() : loc('.replace('_X',x); assert c in t
  J.append((t,tuple(k)))
R1=run('00bb46bc','_ZN10W_00bb41b4C2Ev',J,['-O2']); print([(q[0],J[q[2]][1]) for q in R1][:8])
R2={q[2]:q[0] for q in run('00bb4bc4','_Z41__static_initialization_and_destruction_0ii',J,['-O2'])}
print([(q[0],R2[q[2]],J[q[2]][1]) for q in R1 if R2[q[2]]<=2][:8])
