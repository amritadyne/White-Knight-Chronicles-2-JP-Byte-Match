from rd8 import *
def var(A,s):
    out=[]
    k=s.index('extern Gv g_01550c80_;')+len('extern Gv g_01550c80_;'); e=s.rindex('// as'); hd,b,tl=s[:k],s[k:e],s[e:]
    b0=b.index('{')
    out.append(hd+b[:b0+1]+' Gv* g = &g_01550c80_;'+b[b0+1:].replace('g_01550c80_.','g->')+tl)
    out.append(hd+b[:b0+1]+' Gv& g = g_01550c80_;'+b[b0+1:].replace('g_01550c80_.','g.')+tl)
    out.append(hd.replace('extern Gv g_01550c80_;','extern char g_01550c80_[];')+b.replace('g_01550c80_.','((Gv*)g_01550c80_)->')+tl)
    out.append(hd.replace('extern Gv g_01550c80_;','static Gv g_01550c80_;')+b+tl)
    out.append(hd.replace('extern Gv g_01550c80_;','Gv g_01550c80_;')+b+tl)
    out.append(hd+'\nstatic inline void* gq() { return &g_01550c80_.q; }\nstatic inline Gv* gg() { return &g_01550c80_; }'+b.replace('&g_01550c80_.q','gq()').replace('g_01550c80_.','gg()->')+tl)
    return out
A='00b3b30c'; s=open(S+'/keep/qz_%s.cpp'%A).read(); V=[]
for x in ('us(100);',):
  for lp in ('for (u64 i = 0; i < 100; i++) {','for (long i = 0; i < 100; i++) {','for (long i = 0; i != 100; i++) {'):
    V+=var(A,s.replace('for (u64 i = 0; i < 100; i++) {',lp))
g3(A,V); r,D=bat.score(A,V,fl=['-O3']); print(r)
A='00b3bea0'; s=open(S+'/keep/qz_%s.cpp'%A).read(); V=[]
for lp in ('for (int i = 0; i < 100; i++) {','for (int i = 0; i <= 99; i++) {'):
    V+=var(A,s.replace('for (int i = 0; i < 100; i++) {',lp))
g3(A,V); r,D=bat.score(A,V,fl=['-O3']); print(r)
