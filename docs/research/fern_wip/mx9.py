import mx8; from mx8 import *
F.clear()
from mam import main
import itertools as it
P=[];Q=[]
HN3=HN2.replace('struct C {','template<class A> struct Id {};\nstruct C {').replace('inline void* al(u32 k)','inline void fin(u32 k) { b->set = false; b->cur = b->last + k; } inline char* al3(u32 k) { char* p; if (b->fit(k)) { L: p = b->get2(k); return p; } grow(); goto L; } inline void* al(u32 k)').replace('inline void* get(','inline char* get2(u32 n) { u32 c = cur; last = c; char* z = base; set = true; cur = c + n; z += c; return z; } inline void* get(')
CPV=['typedef vector float vf; struct M3 { vf a, b, c; };\n','typedef vector float vf; struct M2 { vf a, b; }; struct M3 { vf a; M2 p; };\n','typedef vector float vf; struct V1 { vf v; }; struct M2 { V1 a, b; }; struct M3 { V1 a; M2 p; };\n','typedef vector float vf; struct M3 { vf a, b, c; inline M3& operator=(const M3& o) { a = o.a; const vf* s = &o.b; vf* d = &b; d[0] = s[0]; d[1] = s[1]; return *this; } };\n','typedef vector float vf; struct M3 { vf m[3]; inline M3& operator=(const M3& o) { m[0] = o.m[0]; vf* d = m + 1; const vf* s = o.m + 1; d[0] = s[0]; d[1] = s[1]; return *this; } };\n']
for ne in ('void* z = c->al(16);','void* z = c->al2(16);','void* z = c->al3(16);','char* z; if (c->b->fit(16)) ; else c->grow(); z = c->b->get2(16);'):
  for vt in CPV:
   for st in ('p->t = 22; p->n = 0; p->u.s.c = 0; p->u.s.d = 48; p->u.s.e = VV; p->u.s.g = (u32)r;',):
    for cp in ('*r = *m;',):
     b='%s M3* r = (M3*)fn_00b32654(c->b, 48); %s Pk* p = (Pk*)z; %s Bf* q = c->b; q->set = false; q->cur = q->last + 16;'%(ne,cp,st)
     h=SA+HN3+vt+'extern "C" void* fn_00b32654(Bf*, u32);\n'
     P.append(h+'void f(C* c, const M3* m, u32 v) { %s }'%b.replace('VV','v')); Q.append(h+'void f(C* c, const M3* m) { %s }'%b.replace('VV','0'))
C('00b05574','P1CPK2M3j',*P); C('00b066c4','P1CPK2M3',*Q)
if __name__=='__main__': main()
