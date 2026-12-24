import mq5; from mq2 import h,ST,ST2,G,AT,SI,SI2,NN,TRAP
from mab import *
from mn1 import SC
O={k:list(v) for k,v in F.items()}; F.clear()
from mam import main
import itertools as it
best=dict(O['00b38944'])
c=[s for k,s in O['00b38944']]
i66=c[66]
P=[i66]
import re
P.append(i66.replace('ini(Lp* p, char* b, u32 n, u32 k)','ini(char* b, u32 n, Lp* p, u32 k)').replace('{ ini(p, b, n,','{ ini(b, n, p,'))
P.append(i66.replace('ini(Lp* p, char* b, u32 n, u32 k)','ini(u32 n, Lp* p, char* b, u32 k)').replace('{ ini(p, b, n,','{ ini(n, p, b,'))
P.append(i66.replace('static inline void ini(Lp* p, char* b, u32 n, u32 k) {','struct Lq : Lp { void ini(char* b, u32 n, u32 k) { Lp* p = this;').replace('mi(&p->m); }\nvoid f(Lp* p,','mi(&p->m); } };\nvoid f(Lp* p,').replace('{ ini(p, b, n,','{ ((Lq*)p)->ini(b, n,'))
P.append(i66.replace('u32 sz, u32 n) {','u32 sz, u32 n) { u32 z = n;').replace('ini(p, b, n,','ini(p, b, z,'))
P.append(i66.replace('u32 sz, u32 n) {','u32 sz, u32 n) { Lp* z = p;').replace('ini(p, b, n,','ini(z, b, n,'))
P.append(i66.replace('u32 sz, u32 n) {','u32 sz, u32 n) { u32 k = sz / n;').replace('ini(p, b, n, sz / n)','ini(p, b, n, k)'))
C('00b38944','P2LpPcjj',*P)
FI='extern "C" int fn_0105b1c8(void*); extern "C" int fn_0105af48(void*);\n'
D0={'m':'static inline void fm(Mx* m) { if (m->b) { fn_0105b1c8(m); m->b = false; } }\n','s':'static inline void fs(Sem* s) { if (s->b) { sc3(s->h, 91); s->b = false; } }\n','c':'static inline void fc(Cv* c) { if (c->b) { fn_0105af48(c->c); c->b = false; } }\n'}
DD=FI+''.join(D0.values())
Q3='struct Q { int a, b, c, d; Mx m; Mx m2; Cv c1; int cnt; };\n'
VZ=['','volatile ']
def var(t):
  yield t
  yield t.replace('if (m->b) {','if (!m->b) return; {').replace('if (s->b) {','if (!s->b) return; {').replace('if (c->b) {','if (!c->b) return; {')
  yield t.replace('Mx* m) {','Mx* m) { bool* q = &m->b;').replace('m->b = false','*q = false')
C('00b38640','P1Q',*[h+v+Q3+'void f(Q* q) { %s }'%b for v in var(DD) for b in ('fc(&q->c1); fm(&q->m2); fm(&q->m);','Mx* a = &q->m; Mx* b = &q->m2; fc(&q->c1); fm(b); fm(a);')]+[h.replace('struct Mx {','struct Mx { void fi() { if (b) { fn_0105b1c8(this); b = false; } }').replace('struct Cv {','struct Cv { void fi() { if (b) { fn_0105af48(c); b = false; } }').replace('typedef unsigned long long u64;',FI+'typedef unsigned long long u64;',1)+Q3+'void f(Q* q) { q->c1.fi(); q->m2.fi(); q->m.fi(); }',h.replace('struct Mx {','struct Mx { ~Mx() { if (b) { fn_0105b1c8(this); b = false; } }').replace('struct Cv {','struct Cv { ~Cv() { if (b) { fn_0105af48(c); b = false; } }').replace('typedef unsigned long long u64;',FI+'typedef unsigned long long u64;',1)+Q3+'void f(Q* q) { q->~Q(); }'])
hd=h.replace('struct Mx {','struct Mx { ~Mx() { if (b) { fn_0105b1c8(this); b = false; } } void fi() { if (b) { fn_0105b1c8(this); b = false; } }').replace('struct Sem {','struct Sem { ~Sem() { if (b) { sc3(h, 91); b = false; } } void fi() { if (b) { sc3(h, 91); b = false; } }').replace('typedef unsigned long long u64;',FI+'typedef unsigned long long u64;',1)
P=[];R=[]
for a in ('v = 0; c = 0;','c = 0; v = 0;'):
 P+=[hd.replace('struct Lp {','struct Lp { ~Lp() { %s }'%a)+'void f(Lp* p) { p->~Lp(); }',hd.replace('struct Lp {','struct Lp { ~Lp() { fi(); } void fi() { %s s.fi(); m.fi(); }'%a)+'void f(Lp* p) { p->fi(); }',hd.replace('struct Lp {','struct Lp { void fi() { s.fi(); m.fi(); %s }'%a)+'void f(Lp* p) { p->fi(); }',hd.replace('struct Lp {','struct Lp { void fi() { %s Sem& a = s; Mx& b = m; a.fi(); b.fi(); }'%a)+'void f(Lp* p) { p->fi(); }']
for a in it.permutations(('p = 0;','i = 0;','n = 0;')):
 a=' '.join(a)
 R+=[hd.replace('struct Sp {','struct Sp { void fi() { %s m.fi(); s.fi(); }'%a)+'void f(Sp* p) { p->fi(); }',hd.replace('struct Sp {','struct Sp { void fi() { m.fi(); s.fi(); %s }'%a)+'void f(Sp* p) { p->fi(); }',hd.replace('struct Sp {','struct Sp { void fi() { %s Mx& a = m; Sem& b = s; a.fi(); b.fi(); }'%a)+'void f(Sp* p) { p->fi(); }']
C('00b386f0','P2Lp',*P); C('00b38774','P2Sp',*R)
if __name__=='__main__': main()
