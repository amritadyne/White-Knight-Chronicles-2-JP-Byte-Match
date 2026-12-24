import sys
import na7; from na7 import *
F.clear()
from mam import main
P=[]
for rt,q,ex in (('const char*','const void*','n->a40()'),('void*','u32','(u32)n->a40()'),('int','u32','n->a40()'),('int','void*','(void*)n->a40()'),('u32','void*','(void*)n->a40()'),('float*','u32','(u32)n->a40()'),('int','bool','n->a40()')):
  for v in ('r->q = %s;','%s w = %%s; r->q = w;'%q):
   P.append(SA+X.replace('virtual void* a40','virtual %s a40'%rt).replace('void* q;',q+' q;')+'static inline void g(Nn* n, R3* r) { n->a16(); while (n->more(0)) { if (n->kind() == 7) { %s r->p = n->a72(); } } n->next(); }\nvoid f(void* t, Nn* n, R3* r) { r->q = 0; r->p = 0; g(n, r); }'%(v%ex))
C('00b5c894','PvP2NnP2R3',*P)
XX=X.replace('virtual void v14();','virtual const char* a56();')
P=[];Q=[]
CL='struct Tt { u32 a; void* b; void* c; };\nstruct Qq { u32 z[4]; u32 n16, n20; Tt* a24; Tt* a28; u32 z2[2]; %s inline void* al(u32 k) { %s } };\nextern "C" { void fn_00b5c894(Qq*, Nn*, R3*); u32 fn_00b63da8(const char*); }\n'
for fl in ('char* base; u32 cap, pos;','u32 base; u32 cap, pos;'):
 for al in ('u32 p = pos; if (cap <= p + k) return 0; pos = p + k; return (void*)(base + p);','void* r = 0; u32 e = pos + k; if (cap > e) { r = (void*)(base + pos); pos = e; } return r;','u32 p = pos; u32 e = p + k; if (cap > e) { pos = e; return (void*)(base + p); } return 0;'):
  for bd in ('Tt* t = (Tt*)o->al(12); t->a = fn_00b63da8(s); t->b = r.p; t->c = r.q; o->n16++;','void* p = r.p; void* q = r.q; Tt* t = (Tt*)o->al(12); t->a = fn_00b63da8(s); t->c = q; t->b = p; o->n16++;'):
   for g in ('static inline void g(Qq* o, Nn* n) { n->a16(); while (n->more(0)) { if (n->kind() == 5) { const char* s = n->a56(); R3 r; fn_00b5c894(o, n, &r); BD } } n->next(); }\nvoid f(Qq* o, Nn* n) { o->n16 = 0; o->a24 = (Tt*)o->al(0); g(o, n); if (o->n16 == 0) o->a24 = 0; }',):
    s=SA+XX+CL%(fl,al)+g.replace('BD',bd); P.append(s); Q.append(s.replace('o->n16','o->n20').replace('o->a24','o->a28').replace('== 5','== 6'))
C('00b5eb54','P2QqP2Nn',*P); C('00b5ed70','P2QqP2Nn',*Q)
if __name__=='__main__': main()
