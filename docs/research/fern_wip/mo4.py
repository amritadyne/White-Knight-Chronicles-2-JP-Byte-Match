import mo3; from mo3 import CO,AS
from mo2 import RG2
from mab import *
O={k:list(v) for k,v in F.items()}; F.clear()
from mam import main
import re
F['00b25fc0']=[(k,s.replace('u8 b; int x[4];','u32 b; int x[4];').replace('*(u8*)','*(u32*)')) for k,s in O['00b25fc0']]
C('00b25fc0','P1Tjh',*['struct I { u32 n; u32 off; }; struct E { u32 b; int x[4]; };\nstruct Rl { u32 h; int o; }; extern "C" u32 fn_00b2efcc(Rl*);\nstruct T { int x[2]; Rl r; };\nvoid f(T* t, u32 i, u8 v) { Rl* r = &t->r; %s }'%b for b in ('u32 p = fn_00b2efcc(r); I* q = (I*)(p + r->o); if (i < q->n) ((E*)(p + q->off))[i].b = v;','u32 p = fn_00b2efcc(r); I* q = (I*)(p + r->o); if (q->n > i) { E* e = (E*)(p + q->off); e[i].b = v; }')])
strs=re.findall(r'"(?:[^"\\]|\\.)*"',AS)
def chain(l):
 e='co'
 for x in l: e='fn_00c61740(%s, %s)'%(e,x)
 return e
i=strs.index('"Line [ "')
CH='fn_00c61740(fn_00c6d290(%s, 29), %s); for (;;) { }'%(chain(strs[:i+1]),strs[i+1])
M='extern "C" int fn_00bc8580(void*, void*, u32); extern "C" void* fn_00c6d290(void*, int);\nstruct R { u32 b, e, c; u32 sz() { return e - b; } u32 us() { return c - b; } }; struct T { int x[5]; R* r; u32 sz() { return r->sz(); } u32 us() { return r->us(); } void* p() { return (void*)r->b; } };\nstatic inline void as() { %s }\nvoid f(T* t, T* s) { %%s }'%CH
C('00b76a1c','P1TS0_',*[CO+M%b for b in ('if (t->sz() >= s->us()) fn_00bc8580(t->p(), s->p(), s->us()); else as();','if (!(t->sz() >= s->us())) as(); fn_00bc8580(t->p(), s->p(), s->us());','u32 n = s->us(); if (t->sz() >= n) fn_00bc8580(t->p(), s->p(), n); else as();','(t->sz() >= s->us()) ? (void)0 : as(); fn_00bc8580(t->p(), s->p(), s->us());')])
RT='extern "C" int fn_01059248(int, u16*, int);\nstruct Sl { u8 b; int c; }; struct T { int x[2]; int q; int y[3]; u32 n; int z[145]; Sl s[16]; u32 rd, wr; int e, g; int st; };\n'
RL='static inline void rel(T* t, u32 i) { CHK Sl* s = &t->s[i]; u16 m = 1 << i; if (s->b) { if (fn_01059248(t->q, &m, 1)) { %s } s->b = 0; } }\n'%TRAP
for chk in ():
 pass
P=[];Q=[]
for c in ('if (i >= t->n) { %s }'%TRAP,'if (t->n <= i) { %s }'%TRAP):
 for s_ in ('Sl* s = &t->s[i]; u16 m = 1 << i; if (s->b) { if (fn_01059248(t->q, &m, 1) != 0) { TT } s->b = 0; }','u32 v = 1 << i; if (t->s[i].b) { u16 m = v; if (fn_01059248(t->q, &m, 1) != 0) { TT } t->s[i].b = 0; }','Sl& s = t->s[i]; if (s.b) { u16 m = 1 << i; if (fn_01059248(t->q, &m, 1) != 0) { TT } s.b = false; }'):
  h=RT+'static inline void rel(T* t, u32 i) { %s %s }\n'%(c,s_.replace('TT',TRAP))
  P+=[h+'void f(T* t) { %s }'%b for b in ('u32 i = t->rd == 0 ? t->n - 1 : t->rd - 1; rel(t, i);','u32 i; if (t->rd == 0) i = t->n - 1; else i = t->rd - 1; rel(t, i);','u32 i = (t->rd ? t->rd : t->n) - 1; rel(t, i);')]
  Q+=[h+'void f(T* t) { %s }'%b for b in ('if (t->wr != t->rd) { rel(t, t->wr); t->wr = (t->wr + 1) % t->n; } t->st = 0;','u32 w = t->wr; if (w != t->rd) { rel(t, w); t->wr = (t->wr + 1) % t->n; } t->st = 0;')]
C('00b2ae10','P1T',*P); C('00b2ad24','P1T',*Q)
if __name__=='__main__': main()
