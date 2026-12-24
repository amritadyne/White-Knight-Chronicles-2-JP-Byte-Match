import mq3; from mq2 import h,ST,ST2,G,AT,SI,SI2,NN,TRAP
from mab import *
O={k:list(v) for k,v in F.items()}; F.clear()
from mam import main
import itertools as it
P=[]
for z in ('m->b = 0; m->a = 0;',):
 for ty in ('int x8; int x12;','int x8; void* x12;','u32 x8; int x12;','int x8; float x12;','int x8; char* x12;'):
  for e in it.permutations(('t->b1 = true;','m->c = t->x8++;','t->cur = m;','t->x12 = 0;')):
   P.append(h+ST+'struct Q { int x; }; struct T { bool b0, b1; M* cur; %s int x[6]; Sp sp; Q q; };\nvoid f(T* t) { %s M* m = (M*)t->sp.get(); %s fn_00b3970c(&t->q, m, 112); %s }'%(ty,'if (t->b1 || t->cur) { %s }'%TRAP,z,' '.join(e)))
C('00b3d670','P1T',*P)
P=[]
LP=['for (u32 i = 0; i < k; i++) { N* q = (N*)b; q->nx = p->hd; p->hd = q; b += n; }','for (u32 i = 0; i < k; i++, b += n) { ((N*)b)->nx = p->hd; p->hd = (N*)b; }','for (u32 i = 0; i < k; i++) { N* q = (N*)b; b += n; q->nx = p->hd; p->hd = q; }','for (u32 i = 0; i < k; i++) { p->pp(b); b += n; }','u32 st = n; for (u32 i = 0; i < k; i++) { N* q = (N*)b; q->nx = p->hd; p->hd = q; b += st; }']
h2=h.replace('N* hd; Sem','N* hd; void pp(void* b) { N* q = (N*)b; q->nx = hd; hd = q; } Sem')
for l in LP:
 for hd in it.permutations(('p->v = n;','p->hd = 0;','p->c = k;')):
  for w in ('static inline void lo(Lp* p, char* b, u32 n, u32 k) { L }\nstatic inline void ini(Lp* p, char* b, u32 n, u32 k) { H lo(p, b, n, k); si(&p->s, k); mi(&p->m); }','static inline void lo(Lp* p, char* b, u32 k, u32 n) { L }\nstatic inline void ini(Lp* p, char* b, u32 n, u32 k) { H lo(p, b, k, p->v); si(&p->s, k); mi(&p->m); }','static inline void ini(Lp* p, char* b, u32 n, u32 k) { H { L } si(&p->s, k); mi(&p->m); }'):
   P.append(h2+AT+SI2+w.replace('L }',l+' }').replace('{ H','{ '+' '.join(hd))+'\nvoid f(Lp* p, char* b, u32 sz, u32 n) { ini(p, b, n, sz / n); }')
C('00b38944','P2LpPcjj',*P)
CI='struct CA { char n[8]; };\nstatic inline void ci(Cv* c, Mx* m) { CA a; a.n[0] = 0; fn_0105b1e8(c->c, m, &a); c->b = true; }\n'
P=[]
NN2=NN.replace('void* p; };','void* p; int pad; };')
for l in ('for (u32 i = 0; i < k; i++) { b->nx = q->fr; q->fr = b; b++; }','for (u32 i = 0; i < k; i++) { b[i].nx = q->fr; q->fr = &b[i]; }','N2* n = b; for (u32 i = 0; i < k; i++) { n->nx = q->fr; q->fr = n; n++; }'):
 for o in it.permutations(('q->z = k;','q->fr = 0;','q->cnt = 0;','q->hd = 0;','q->tl = 0;')):
  if o.index('q->z = k;')>1: continue
  P.append(h+AT+SI2+CI+NN2+'struct Q { N2* hd; N2* tl; N2* fr; int z; Mx m; Mx m2; Cv c; int cnt; };\nvoid f(Q* q, N2* b, u32 s) { mi(&q->m); mi(&q->m2); ci(&q->c, &q->m2); u32 k = s / sizeof(N2); %s %s }'%(' '.join(o),l))
C('00b38a58','P1QP2N2j',*P)
if __name__=='__main__': main()
