from pos import *
V=[];N=[]
G='(mstate)(int)m == mparams.gm'; i=base.index('static void *sys_alloc('); h,q=base[:i],base[i:]
SG='static void *sys_alloc(mstate m, size_t nb) {'; assert SG in q
HD=[(SG,'as is'),('static void *sys_alloc(mspace msp, size_t nb) { mstate m = (mstate)msp;','msp'),('static void *sys_alloc(void *msp, size_t nb) { mstate const m = (mstate)msp;','const'),('static int same(mstate m) { return m == mparams.gm; }\nstatic void *sys_alloc(mstate m, size_t nb) {','same'),('static int same(size_t m) { return m == (size_t)mparams.gm; }\nstatic void *sys_alloc(mstate m, size_t nb) {','sameu'),('static int same(void *m) { return m == mparams.gm; }\nstatic void *sys_alloc(mstate m, size_t nb) {','samev')]
for s,n in HD:
  for g in (G,'m == mparams.gm','(mstate)(int)mparams.gm == m'):
    if n.startswith('same'): g={'same':'same(m)','sameu':'same((size_t)m)','samev':'same(m)'}[n]
    V.append(h+q.replace(SG,s).replace(G,g)); N.append((n,g))
R=ev(V)
for i,p,s,b in R: print(s,p,b,N[i])
