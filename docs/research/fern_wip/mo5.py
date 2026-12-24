import mo4; from mo4 import CO,M,TRAP
from mab import *
O={k:list(v) for k,v in F.items()}; F.clear()
from mam import main
fx=lambda s:s.replace('fn_01059248(int,','fn_01059248(u32,').replace('int x[2]; int q;','int x[2]; u32 q;')
F['00b2ae10']=[(k,fx(s)) for k,s in O['00b2ae10']]
F['00b2ad24']=[]
P=[]
for k,s in O['00b2ad24'][::2]:
 i=s.index('void f(T* t)')
 for b in ('if (t->wr == t->rd) { t->st = 0; return; } rel(t, t->wr); t->wr = (t->wr + 1) % t->n; t->st = 0;','if (t->wr != t->rd) { rel(t, t->wr); t->wr = (t->wr + 1) % t->n; t->st = 0; return; } t->st = 0;','if (t->wr == t->rd) { t->st = 0; } else { rel(t, t->wr); t->wr = (t->wr + 1) % t->n; t->st = 0; }','u32 w = t->wr; if (w == t->rd) { t->st = 0; return; } rel(t, w); t->wr = (t->wr + 1) % t->n; t->st = 0;'):
  P.append(fx(s[:i])+'void f(T* t) { %s }'%b)
C('00b2ad24','P1T',*P)
# aec8: pool of T
P=[]
for k,s in O['00b2ae10']:
 i=s.index('void f(T* t)'); body=s[i:]; h=fx(s[:i]).replace('int g; int st;','int g; int st; int w2[6]; u16 gen;')
 j=body[len('void f(T* t) {'):-2]
 for b in ('u32 i = h >> 16; if (i >= p->n) { %s } T* t = &p->t[i]; if (t->gen != (u16)h) { %s return; } pr(t);'%(TRAP,TRAP),'u32 i = h >> 16; if (i >= p->n) { %s } if (p->t[i].gen == (u16)h) pr(&p->t[i]); else { %s }'%(TRAP,TRAP),'pr(p->g(h));'):
  P.append(h+'static inline void pr(T* t) { %s }\nstruct P { u32 n; int y[2]; T* t; T* g(u32 h) { u32 i = h >> 16; if (i >= n) { %s } T* q = &t[i]; if (q->gen != (u16)h) { %s } return q; } };\nvoid f(P* p, u32 h) { %s }'%(j,TRAP,TRAP,b))
C('00b2aec8','P1Pj',*P)
C('00b76a1c','P1TS0_',*[CO+M%b for b in ('R* b = s->r; R* a = t->r; u32 n = b->c - b->b; if (a->e - a->b >= n) fn_00bc8580(t->p(), s->p(), n); else as();','R* b = s->r; R* a = t->r; u32 n = b->us(); if (a->sz() >= n) fn_00bc8580((void*)a->b, (void*)b->b, n); else as();','u32 n = s->us(); u32 m = t->sz(); if (m >= n) fn_00bc8580(t->p(), s->p(), n); else as();','u32 n = s->us(); if (n <= t->sz()) fn_00bc8580(t->p(), s->p(), n); else as();','if (s->us() <= t->sz()) fn_00bc8580(t->p(), s->p(), s->us()); else as();')])
F['00b76a1c']+=[(k+v,s.replace('return e - b;',e)) for k,s in F['00b76a1c'] for v,e in (('x','u32 q = b; return e - q;'),('y','return (u32)((char*)e - (char*)b);'))]
if __name__=='__main__': main()
