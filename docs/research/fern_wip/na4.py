import sys
import na3; from na3 import *
b8=[s for l,s in F['00b0af38'] if str(l).strip()=='8'][0]
b8=b8.split('\n// as')[0].split('nop\\n");\n')[-1].replace('#include "wkc2.h"\n','')
i=b8.index('static inline int fnd'); hd=b8[:i]
F.clear()
from mam import main
P=[]
for nt in ('u32','int'):
 for it_ in ('u32','int'):
  for r1 in ('u32','int'):
   for r2 in ('u32','int','bool'):
    for lp in ('N** p = v->p; for (IT i = 0; i < v->n; i++, p++) if (eq(&(*p)->k, k)) return i; return -1;','N** p = v->p; IT i; for (i = 0; i < v->n; i++, p++) if (eq(&(*p)->k, k)) goto e; i = -1; e: return i;','IT i = 0; for (N** p = v->p; i < v->n; ++i, ++p) if (eq(&(*p)->k, k)) return i; return -1;','for (IT i = 0; i < v->n; i++) if (eq(&v->p[i]->k, k)) return i; return -1;'):
     if r2=='bool': 
       o='u32 f(O* o, const Ky* k) { u32 r = fnd(&o->v, k); return r; }'
     else: o='%s f(O* o, const Ky* k) { return fnd(&o->v, k); }'%r2
     P.append(hd.replace('u32 n; N** p;',nt+' n; N** p;')+'static inline %s fnd(V* v, const Ky* k) { %s }\n%s'%(r1,lp.replace('IT',it_),o))
C('00b0af38','P1OPK2Ky',*P)
if __name__=='__main__': main()
