import sys,random,itertools; sys.path.insert(0,'/tmp/claude-0/s/551377546439/scratchpad'); import n381; from n381 import *
random.seed(3); wb=open(S+'/w31w.cpp').read(); x='_00bb41b4'; J=[]
ST=['igf = &gf;','ipf = &pf;','ign = &gn;','ipn = &pn;','igc = &gc;','ipc = &pc;','*ipf = 0;','*ipn = 0;','*ipc = 0;','*igf = 0;','*ign = 0;','*igc = 0;','gf = 0;','pf = 0;','gn = 0;','pn = 0;','gc = 0;','pc = 0;']
B='setp(0, 0); setg(0, 0, 0);'; k='init(); '+B; assert k in wb
sets=[(i,) for i in range(18)]+[c for c in itertools.combinations(range(12),2)]+[tuple(sorted(random.sample(range(18),random.choice((3,4,5,6))))) for _ in range(120)]
for c in sets: J.append((wb.replace(k,'init(); '+' '.join(ST[i] for i in c)),c))
R=run('00bb46bc','_ZN10W_00bb41b4C2Ev',J,['-O2']); 
D={}
for q in R: D.setdefault(q[0],[]).append(J[q[2]][1])
for s in sorted(D)[:9]: print(s,len(D[s]),D[s][:6])
open(S+'/w33w.cpp','w').write(J[R[0][2]][0])
