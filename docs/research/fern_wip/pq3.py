import pq2,pq1,pm6
from pq2 import *
Hx=pm6.Hx[pm6.Hx.index('typedef'):]
pq1.B=pq1.B.replace('static inline void push(',Hx+'static inline bool q7(Op* o, VP* p, Op* n) { return cas((volatile u32*)p, (u32)o, (u32)n); }\nstatic inline Op* q8(Op* o, VP* p, Op* n) { return (Op*)casi((volatile u32*)p, (u32)o, (u32)n); }\nstatic inline void push(',1)
c0={k:v[0] for k,v in o1.items()}; c0.update(R=o1['R'][2],E=o1['E'][3],F=o1['F'][2])
L=[]
for pre,p in (('VP* p = &t->hd; ','p'),('','&t->hd'),('VP& p = t->hd; ','&p')):
  for l in ('lp(%s)'%p,'(Op*)ld((volatile u32*)%s)'%p):
    for c in ('!q3(%s, X, o)','q1(%s, X, o) != X','q2(%s, X, o) != X','X != q2(%s, X, o)','X != q1(%s, X, o)','q5(%s, X, o) != X','q6(%s, X, o) != X','!(q6(%s, X, o) == X)','!q7(X, %s, o)','q8(X, %s, o) != X'):
      c=c%p
      L+=[pre+'Op* x; do { x = %s; o->nx = x; } while (unlikely(%s));'%(l,c.replace('X','x')),
          pre+'do { o->nx = %s; } while (unlikely(%s));'%(l,c.replace('X','o->nx')),
          pre+'for (;;) { Op* x = %s; o->nx = x; if (likely(!(%s))) break; }'%(l,c.replace('X','x')),
          pre+'Op* x; do { x = o->nx = %s; } while (unlikely(%s));'%(l,c.replace('X','x'))]
F.clear(); add(a,[g2(dict(c0,P=x)) for x in L]); run(800)
