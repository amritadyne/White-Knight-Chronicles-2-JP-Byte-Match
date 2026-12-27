import os
S=os.environ['S']
from rp1 import *
s=open(S+'/u2/last_00b40030.cpp').read(); i=s.index('void f('); H=s[:i]; V=[]
rest='u32 p = (u32)as(Q->r, Q->n, 50); fn_00bcdf90(c, p, Q->n, 0); LAST'
import itertools
for last in ('u32 k = Q->c.c; Q->q = k; fn_00bcdf70(c, Q->r->id, k);','int k = Q->c.c; Q->q = k; fn_00bcdf70(c, Q->r->id, (u32)k);','Q->q = Q->c.c; fn_00bcdf70(c, Q->r->id, Q->q);'):
 R=rest.replace('LAST',last)
 for A in ('volatile Jq*','void*','const Jq*','u32'):
  for body in ('A t = (A)q; msz(); Cb* c = &((Jq*)t)->c; q->r = r; q->n = n; fn_00bcdf90(c, 0, 0, 0); '+R.replace('Q','q'),
               'msz(); A t = (A)q; Cb* c = &((Jq*)t)->c; q->r = r; q->n = n; fn_00bcdf90(c, 0, 0, 0); '+R.replace('Q','q'),
               'A t = (A)q; msz(); q->r = r; q->n = n; Cb* c = &((Jq*)t)->c; fn_00bcdf90(c, 0, 0, 0); '+R.replace('Q','q')):
   b=body.replace('A ',A+' ').replace('(A)','('+A+')')
   V.append(H+'void f(Jq* q, R* r, u32 n) { %s }\n// as ._Z1fP2JqP1Rj 00b40030\n'%b)
   V.append(H+'struct Jx : Jq { void in(R* r, u32 n) { Jq* q = this; %s } };\nvoid f(Jx* q, R* r, u32 n) { q->in(r, n); }\n// as ._Z1fP2JxP1Rj 00b40030\n'%b)
   V.append(H+'struct Jx : Jq { void in(R* r, u32 n) volatile { Jq* q = (Jq*)this; %s } };\nvoid f(Jx* q, R* r, u32 n) { q->in(r, n); }\n// as ._Z1fP2JxP1Rj 00b40030\n'%b)
   V.append(H+'void f(volatile Jq* q_c, R* r, u32 n) { Jq* q = (Jq*)q_c; %s }\n// as ._Z1fPV2JqP1Rj 00b40030\n'%b)
go('00b40030',V)
