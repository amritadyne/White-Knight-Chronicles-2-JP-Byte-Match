import os
S=os.environ['S']
from rp1 import *
s=open(S+'/u2/last_00b40030.cpp').read(); i=s.index('struct Jr : Jq'); H0=s[:i]; V=[]
for en in ('q = c.c; fn_00bcdf70(&c, r->id, q);','u32 k = c.c; q = k; fn_00bcdf70(&c, r->id, k);','int k = c.c; q = k; fn_00bcdf70(&c, r->id, (u32)k);','q = c.c; u32 k = q; u8 i = r->id; fn_00bcdf70(&c, i, k);','fn_00bcdf70(&c, r->id, q = c.c);'):
 H=H0.replace('q = c.c; fn_00bcdf70(&c, r->id, q);',en)
 for b in ('Jq* q = (Jq*)q_c; msz(); Cb* c = &q->c; q_c->r = r; q_c->n = n; fn_00bcdf90(c, 0, 0, 0); STN','Jq* q = (Jq*)q_c; msz(); q_c->r = r; q_c->n = n; fn_00bcdf90(&q->c, 0, 0, 0); STN','Jq* q = (Jq*)q_c; msz(); Cb* c = (Cb*)&q_c->c; q->r = r; q->n = n; fn_00bcdf90(c, 0, 0, 0); STN','Jq* q = (Jq*)q_c; msz(); Cb* c = (Cb*)&q_c->c; q->r = r; q->n = n; fn_00bcdf90(c, 0, 0, 0); STV'):
  for sg in ('volatile Jq* q_c, R* r, u32 n','const Jq* q_c, R* r, u32 n','void* q_v, R* r, u32 n'):
   p='u32 p = (u32)as(Q->r, Q->n, 50); fn_00bcdf90(c, p, Q->n, 0); '+en.replace('&c','CC').replace('c.c','Q->c.c').replace('q = ','Q->q = ').replace('r->id','Q->r->id').replace(', q)',', Q->q)').replace('CC','c')
   if ' q;' in p: p=p.replace('= q;','= Q->q;')
   b2=b.replace('STN','q->st(); q->en();').replace('STV',p.replace('Q','q'))
   if 'const' in sg: b2=b2.replace('q_c->r =','((Jq*)q_c)->r =').replace('q_c->n =','((Jq*)q_c)->n =')
   if 'void' in sg: b2='volatile Jq* q_c = (volatile Jq*)q_v; '+b2
   V.append(H+'void f(%s) { %s }\n// as ._Z1f%s 00b40030\n'%(sg,b2,{'v':'PV2JqP1Rj','c':'PK2JqP1Rj'}[sg[0]] if 'void' not in sg else 'PvP1Rj'))
go('00b40030',V)
