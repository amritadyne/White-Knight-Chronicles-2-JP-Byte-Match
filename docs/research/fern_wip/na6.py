import sys
import na4; from na4 import *
F.clear()
from mam import main
EQ='eq(&v->p[i]->k, k)'
P=[]
for nt in ('u32','int'):
 for it_ in ('u32','int'):
  for r1 in ('u32','int','bool'):
   for r2 in ('u32',):
    for lp in ('for (IT i = 0; i < v->n; i++) if (EQ) return i; return -1;','IT i; for (i = 0; i < v->n; i++) if (EQ) goto e; i = -1; e: return i;','IT i; for (i = 0; i < v->n; i++) if (EQ) return i; i = -1; return i;','IT i; for (i = 0; i < v->n; i++) { if (EQ) break; } if (i == v->n) i = -1; return i;','IT i = 0; while (i < v->n) { if (EQ) return i; ++i; } return -1;','IT r = -1; for (IT i = 0; i < v->n; i++) if (EQ) { r = i; break; } return r;'):
     lp=lp.replace('EQ',EQ).replace('IT',it_)
     h=hd.replace('u32 n; N** p;',nt+' n; N** p;')
     if r1=='bool': P.append(h+'u32 f(O* o, const Ky* k) { V* v = &o->v; %s }'%lp)
     else: P.append(h+'static inline %s fnd(V* v, const Ky* k) { %s }\nu32 f(O* o, const Ky* k) { return fnd(&o->v, k); }'%(r1,lp))
C('00b0af38','P1OPK2Ky',*P)
X='struct R3 { u32 a; void* p; void* q; };\nstruct Nn { virtual void v0(); virtual void v1(); virtual void v2(); virtual bool more(int); virtual void a16(); virtual void next(); virtual int kind(); virtual void v7(); virtual void v8(); virtual void v9(); virtual void* a40(); virtual void v11(); virtual void v12(); virtual void v13(); virtual void v14(); virtual void v15(); virtual void v16(); virtual void v17(); virtual void* a72(); };\n'
P=[]
for b in ('for (n->a16(); n->more(0); n->next()) { if (n->kind() == 7) { r->q = n->a40(); r->p = n->a72(); } }','n->a16(); while (n->more(0)) { if (n->kind() == 7) { r->q = n->a40(); r->p = n->a72(); } n->next(); }','for (n->a16(); n->more(0); n->next()) { if (n->kind() != 7) continue; r->q = n->a40(); r->p = n->a72(); }'):
  for i in ('r->q = 0; r->p = 0;','r->p = 0; r->q = 0;'):
    P.append(SA+X+'void f(void* t, Nn* n, R3* r) { %s %s }'%(i,b))
C('00b5c894','PvP2NnP2R3',*P)
if __name__=='__main__': main()
