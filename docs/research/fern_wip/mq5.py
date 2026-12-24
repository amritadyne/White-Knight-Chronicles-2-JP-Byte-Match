import mq4; from mq2 import h,ST,ST2,G,AT,SI,SI2,NN,TRAP
from mab import *
O={k:list(v) for k,v in F.items()}; F.clear()
from mam import main
import itertools as it
F['00b3d670']=[(k,s.replace('m->b = 0; m->a = 0;','m->a = 0; m->b = 0;')) for k,s in O['00b3d670']]
F['00b38a58']=[(k,s.replace('i < k;','i < q->z;')) for k,s in O['00b38a58']]
P=[]
h2=h.replace('N* hd; Sem','N* hd; void pp(void* b) { N* q = (N*)b; q->nx = hd; hd = q; } Sem')
LP=['for (u32 i = 0; i < p->c; i++) { N* q = (N*)b; q->nx = p->hd; p->hd = q; b += n; }','for (u32 i = 0; i < p->c; i++, b += n) { ((N*)b)->nx = p->hd; p->hd = (N*)b; }','for (u32 i = 0; i < p->c; i++) { p->pp(b); b += n; }','for (u32 i = 0; i < p->c; i++) { N* q = (N*)b; q->nx = p->hd; p->hd = q; b += p->v; }','for (u32 i = 0; i < p->c; i++) { p->pp(b); b = b + p->v; }']
for l in LP:
 for hd in (('p->v = n;','p->hd = 0;','p->c = k;'),('p->v = n;','p->c = k;','p->hd = 0;')):
  for ks in ('k','p->c'):
   for w in ('static inline void lo(Lp* p, char* b, u32 n) { L }\nstatic inline void ini(Lp* p, char* b, u32 n, u32 k) { H lo(p, b, n); si(&p->s, KK); mi(&p->m); }','static inline void lo(Lp* p, char* b, u32 n) { L }\nstatic inline void ini(Lp* p, char* b, u32 n, u32 k) { H lo(p, b, p->v); si(&p->s, KK); mi(&p->m); }','static inline void ini(Lp* p, char* b, u32 n, u32 k) { H { L } si(&p->s, KK); mi(&p->m); }'):
    for call in ('ini(p, b, n, sz / n);','ini(p, b, n, sz);'):
     x=w.replace('p->c = k','p->c = k / n') if ' sz);' in call else w
     if ' sz);' in call and ks=='k': continue
     H_=' '.join(hd); H_=H_.replace('p->c = k','p->c = k / n') if ' sz);' in call else H_
     P.append(h2+AT+SI2+x.replace('L }',l+' }').replace('{ H','{ '+H_).replace('KK',ks)+'\nvoid f(Lp* p, char* b, u32 sz, u32 n) { %s }'%call)
C('00b38944','P2LpPcjj',*P)
if __name__=='__main__': main()
