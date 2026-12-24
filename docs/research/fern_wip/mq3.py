import mq2; from mq2 import h,ST,ST2,G,AT,SI,SI2,NN,TRAP
from mab import *
O={k:list(v) for k,v in F.items()}; F.clear()
from mam import main
import itertools as it
P=[]
I='n->v = v; n->nx = 0; n->p = p;'
for k,s in O['00b3970c']:
 for o in it.permutations(('n->v = v;','n->nx = 0;','n->p = p;')):
  P.append(s.replace(I,' '.join(o)))
C('00b3970c','P1QPvi',*P[36:])
P=[]
for z in ('m->b = 0; m->a = 0;','m->a = 0; m->b = 0;'):
 for e in it.permutations(('t->b1 = true;','m->c = t->x8;','t->cur = m;','t->x12 = 0;')):
  P.append(h+ST+'struct Q { int x; }; struct T { bool b0, b1; M* cur; int x8, x12; int x[6]; Sp sp; Q q; };\nvoid f(T* t) { %s M* m = (M*)t->sp.get(); %s fn_00b3970c(&t->q, m, 112); %s t->x8++; }'%('if (t->b1 || t->cur) { %s }'%TRAP,z,' '.join(e)))
C('00b3d670','P1T',*P)
P=[]
for l in ('for (u32 i = 0; i < k; i++) { N* q = (N*)b; q->nx = p->hd; p->hd = q; b += n; }','for (u32 i = 0; i < k; i++, b += n) { ((N*)b)->nx = p->hd; p->hd = (N*)b; }','for (u32 i = 0; i < p->c; i++) { N* q = (N*)b; q->nx = p->hd; p->hd = q; b += n; }'):
 for hd in ('p->v = n; p->c = k; p->hd = 0;','p->hd = 0; p->v = n; p->c = k;','p->v = n; p->hd = 0; p->c = k;'):
  for ks in ('k','p->c'):
   for call in ('ini(p, b, n, sz / n);','u32 k = sz / n; ini(p, b, n, k);'):
    P.append(h+AT+SI2+'static inline void ini(Lp* p, char* b, u32 n, u32 k) { %s %s si(&p->s, %s); mi(&p->m); }\nvoid f(Lp* p, char* b, u32 sz, u32 n) { %s }'%(hd,l,ks,call))
C('00b38944','P2LpPcjj',*P)
P=[]
for fl in ('for (u32 i = 0; i < n; i++) { b[i] = v; v += st; }','for (u32 i = 0; i < n; i++) { *b++ = v; v += st; }','for (; n; n--) { *b++ = v; v += st; }','while (n--) { *b++ = v; v += st; }'):
 for s in ('p->p = b; p->i = 0; p->n = n;','p->n = n; p->i = 0; p->p = b;'):
  for w in ('fill(b, v, st, n);','fill(p->p, v, st, n);','fill(b, v, st, p->n);'):
   for cm in ('mi(&p->m); si(&p->s, n); %s %s','ini(p, b, n); %s'):
    P.append(h+AT+SI2+'static inline void fill(u32* b, u32 v, u32 st, u32 n) { %s }\nstatic inline void ini(Sp* p, u32* b, u32 n) { mi(&p->m); si(&p->s, n); %s }\nvoid f(Sp* p, u32* b, u32 v, u32 st, u32 n) { %s }'%(fl,s,cm%((s,w) if cm[0]=='m' else w)))
C('00b38800','P2SpPjjjj',*P)
if __name__=='__main__': main()
