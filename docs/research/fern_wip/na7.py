import sys
import na6; from na6 import *
F.clear()
from mam import main
P=[]
for w in ('n->a16(); while (n->more(0)) { B } n->next();','n->a16(); for (;;) { if (!n->more(0)) break; B } n->next();'):
 for B in ('if (n->kind() == 7) { r->q = n->a40(); r->p = n->a72(); }',):
  for i in ('r->q = 0; r->p = 0;','r->p = 0; r->q = 0;'):
   P.append(SA+X+'void f(void* t, Nn* n, R3* r) { %s %s }'%(i,w.replace('B }',B+' }')))
   P.append(SA+X+'static inline void g(Nn* n, R3* r) { %s }\nvoid f(void* t, Nn* n, R3* r) { %s g(n, r); }'%(w.replace('B }',B+' }'),i))
   P.append(SA+X.replace('struct Nn {','struct R3; struct Nn { inline void run(R3* r);').replace('struct R3 { u32','struct R3 { u32')+'inline void Nn::run(R3* r) { %s }\nvoid f(void* t, Nn* n, R3* r) { %s n->run(r); }'%(w.replace('B }',B+' }').replace('n->','this->'),i))
C('00b5c894','PvP2NnP2R3',*P)
if __name__=='__main__': main()
