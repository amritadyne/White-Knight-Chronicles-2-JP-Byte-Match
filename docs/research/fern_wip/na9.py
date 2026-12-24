import sys
import na8; from na8 import *
import itertools as it
F.clear()
from mam import main
P=[];Q=[]
al='void* r = 0; u32 e = pos + k; if (cap > e) { r = (void*)(base + pos); pos = e; } return r;'
als=['u32 p = pos; if (cap <= p + k) return 0; pos = p + k; return (void*)(base + p);',al]
G='static inline void g(Qq* o, Nn* n) { n->a16(); while (n->more(0)) { if (n->kind() == 5) { const char* s = n->a56(); R3 r; fn_00b5c894(o, n, &r); BD } } n->next(); }\nvoid f(Qq* o, Nn* n) { o->n16 = 0; o->a24 = (Tt*)o->al(0); g(o, n); if (o->n16 == 0) o->a24 = 0; }'
bds=[]
for pre in ('void* p = r.p; void* q = r.q;','void* q = r.q; void* p = r.p;','R3 w = r;',''):
 pp,qq=('w.p','w.q') if 'R3' in pre else ('p','q') if pre else ('r.p','r.q')
 for o in it.permutations(('t->a = fn_00b63da8(s);','t->b = %s;'%pp,'t->c = %s;'%qq)):
  for z in ('o->n16++;',):
    bds.append('%s Tt* t = (Tt*)o->al(12); %s %s'%(pre,' '.join(o),z))
bds+=['Tt* t = (Tt*)o->al(12); u32 h = fn_00b63da8(s); t->a = h; t->b = r.p; t->c = r.q; o->n16++;','const R3& w = r; Tt* t = new (o->al(12)) Tt; t->a = fn_00b63da8(s); t->b = w.p; t->c = w.q; o->n16++;','o->add(s, r.p, r.q); o->n16++;','o->add(s, r.p, r.q); ','o->add(s, r); o->n16++;']
CL2=CL.replace('extern "C" { void fn_00b5c894','inline void* operator new(__SIZE_TYPE__, void* p) { return p; }\nextern "C" { void fn_00b5c894').replace(' inline void* al(u32 k) {',' inline void add(const char* s, void* p, void* q); inline void add(const char* s, const R3& r); inline void* al(u32 k) {')
ad='inline void Qq::add(const char* s, void* p, void* q) { Tt* t = (Tt*)al(12); t->a = fn_00b63da8(s); %s }\ninline void Qq::add(const char* s, const R3& r) { Tt* t = (Tt*)al(12); t->a = fn_00b63da8(s); t->b = r.p; t->c = r.q; }\n'
for al in als:
 for bd in bds:
  for a2 in ('t->b = p; t->c = q;','t->c = q; t->b = p;'):
    if 'add' not in bd and a2[3]=='c': continue
    if bd.endswith('; ') : a3=a2+' n16++;'
    else: a3=a2
    s=SA+XX+CL2%('u32 base; u32 cap, pos;',al)+ad%a3+G.replace('BD',bd); P.append(s); Q.append(s.replace('o->n16','o->n20').replace(' n16++',' n20++').replace('o->a24','o->a28').replace('== 5','== 6'))
C('00b5eb54','P2QqP2Nn',*P); C('00b5ed70','P2QqP2Nn',*Q)
if __name__=='__main__': main()
