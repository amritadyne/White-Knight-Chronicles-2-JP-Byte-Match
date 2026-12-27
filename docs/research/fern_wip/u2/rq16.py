import os
S=os.environ['S']
from rp1 import *
b=open(S+'/u2/last_00b40030.cpp').read(); i=b.index('struct Cb {'); H=b[:i]+'#define TR __asm__ volatile ("tw 31,1,1");\n'
V=[]
D='''struct Cb { u32 b, e, c, x; Cb() {} Cb(u32 p, u32 n) { fn_00bcdf90(this, p, n, 0); } u32 len() const { return c - b; } };
static inline u32 m0() { %s fn_00ae3564(&c, 0); return c.c - c.b; }
static inline u32 m1() { %s fn_00bcdf50(&c, 1); return c.c - c.b; }
static inline %s msz() { u32 a = m0(); u32 b = m1(); if (a != 4) TR if (b != 4) TR if (a != b) TR %s }
struct Jq { R* r; u32 n; Cb c; u32 q; Jq() {} Jq(R* a, u32 b) : r(a), n(b), c(0, 0) { st(); en(); } void st() { u32 p = (u32)as(r, n, 50); fn_00bcdf90(&c, p, n, 0); } void en() { q = c.c; fn_00bcdf70(&c, r->id, q); } };
'''
for d in ('u32 buf[32]; Cb c; fn_00bcdf90(&c, (u32)buf, 128, 0);','Cb c; u32 buf[32]; fn_00bcdf90(&c, (u32)buf, 128, 0);','u32 buf[32]; Cb c((u32)buf, 128);','u32 buf[32]; Cb c; Cb* k = &c; fn_00bcdf90(k, (u32)buf, 128, 0);'):
 for rt in (('void',''),('u32','return a;')):
  h=H+D%(d,d,rt[0],rt[1])
  V.append(h+'struct Jr : Jq { Jr(R* r, u32 n); };\n'+'void f(volatile Jq* q_c, R* r, u32 n) { Jq* q = (Jq*)q_c; msz(); q->r = r; q->n = n; fn_00bcdf90(&q->c, 0, 0, 0); q->st(); q->en(); }\n// as ._Z1fPV2JqP1Rj 00b40030\n')
  V.append(h.replace('n(b), c(0, 0) { st(); en(); }','n(b), c(0, 0) { }')+'struct K { u8 z[1]; K() { msz(); } }; struct Jr { R* r; u32 n; Cb c; u32 q; Jr(R*, u32); };\nJr::Jr(R* a, u32 b) : r((msz(), a)), n(b), c(0, 0) { ((Jq*)this)->st(); ((Jq*)this)->en(); }\n// as ._ZN2JrC1EP1Rj 00b40030\n')
  V.append(h+'void f(Jq* q, R* r, u32 n) { msz(); q->r = r; q->n = n; fn_00bcdf90(&q->c, 0, 0, 0); q->st(); q->en(); }\n// as ._Z1fP2JqP1Rj 00b40030\n')
go('00b40030',V)
