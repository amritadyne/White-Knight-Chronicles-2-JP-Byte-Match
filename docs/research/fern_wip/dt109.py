from dt100 import *
from dt103 import L
if __name__=='__main__':
  flags(HK)
  a='00cb9e28'; it=[]
  LK={'n':'l->lock();','c':'l->enter(fn_00cb70b0());'}
  for e in range(3):
   for ci,c in enumerate(('switch (r->a) { case C-47: return; case C-63: case C-31: case C-15: G->lock(); r->a = m == 1 ? -31 : -63; break; default: G->lock(); break; }','switch (r->a) { case C-47: return; default: G->lock(); break; case C-63: case C-31: case C-15: G->lock(); r->a = m == 1 ? -31 : -63; break; }','if (r->a == C-47) return; switch (r->a) { case C-63: case C-31: case C-15: G->lock(); r->a = m == 1 ? -31 : -63; break; default: G->lock(); }','if (r->a == C-47) return; bool q = r->a == C-63 || r->a == C-31 || r->a == C-15; G->lock(); if (q) r->a = m == 1 ? -31 : -63;','if (r->a == C-47) return; if (r->a == C-63 || r->a == C-31 || r->a == C-15) { G->lock(); r->a = m == 1 ? -31 : -63; } else G->lock();')):
    for ex in ('','{ HkLock* l = G; l->lock(); }'):
     cc=c.replace('G->lock();',ex) if ex else c
     it.append((f'{e}{ci}{len(ex)}',hd(e,0)+'struct R { u32 a; s16 n; u16 k; };\nextern HkLock* G;\nextern "C" void fn_'+a+'(R* r, int m) { '+cc.replace('C-','(u32)-')+' r->k <<= 1; r->n++; G->unlock(); }\n'+A%(a,a)))
  r=sweep(a,it,3); show(a,r[0][2],40)
