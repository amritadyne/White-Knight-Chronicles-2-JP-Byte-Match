from dt75 import *
L='#include "wkc2_lock.h"\n'
from dt96 import TL
if __name__=='__main__':
  flags(HK)
  a='00cab518'; r=sweep(a,[('0',L+'struct T : HkLock { u32 w; };\nextern "C" u32 fn_00cab518(T* t) { t->lock(); return t->w; }\n'+A%(a,a))],1)
  a='00cba1e8'; it=[]
  for ty in ('int','u32','u64'):
   for h in ('s16 n; u16 k;','u16 n; u16 k;','s16 n; s16 k;'):
    for bi,b in enumerate(('ID r->k = (r->k << 1) | 1; r->n++; if (r->a == -15) r->a = id;','ID r->n++; r->k = (r->k << 1) | 1; if (r->a == -15) r->a = id;','ID r->k <<= 1; r->k |= 1; r->n++; if (r->a == -15) r->a = id;','ID r->n++; r->k <<= 1; r->k |= 1; if (r->a == -15) r->a = id;')):
     it.append((ty+h+str(bi),L+'struct R { int a; '+h+' };\nextern HkLock* G;\nextern "C" void fn_'+a+'(R* r) { if (r->a == -47) return; HkLock* l = G; l->lock(); '+b.replace('ID',f'{ty} id = ({ty})fn_00cb70b0();')+' l->unlock(); }\n'+A%(a,a)))
  r=sweep(a,it,3); show(a,r[0][2],40)
  a='00cba620'; it=[]
  for b in ('int f = 1; if (r->a != -47) { HkLock* l = G; l->lock(); f = (int)fn_00cb70b0() == r->a; l->unlock(); } return f;','int f = 1; if (r->a != -47) { HkLock* l = G; l->lock(); int id = (int)fn_00cb70b0(); f = r->a == id; l->unlock(); } return f;','int f = 1; if (r->a != -47) { HkLock* l = G; l->lock(); u32 id = (u32)fn_00cb70b0(); f = (u32)r->a == id; l->unlock(); } return f;','int f = 1; if (r->a != -47) { HkLock* l = G; l->lock(); f = 0; if (r->a == (int)fn_00cb70b0()) f = 1; l->unlock(); } return f;'):
    it.append((b[60:110],L+'struct R { int a; s16 n; u16 k; };\nextern HkLock* G;\nextern "C" int fn_'+a+'(R* r) { '+b+' }\n'+A%(a,a)))
  r=sweep(a,it,3); show(a,r[0][2],40)
  a='00c924ac'; it=[]
  X=['if (V != K) { P; n = 1; V = K; } else n++;','if (V == K) { n++; return; } P; n = 1; V = K;','if (V == K) n++; else { P; n = 1; V = K; }']
  P=['l.lock()','HkLock* p = &l; u64 id = fn_00cb70b0(); p->enter(id)','HkLock& p = l; p.lock()','((LockBase*)&l)->enter(fn_00cb70b0())','lk(&l)','((HkLock*)((char*)this + 24))->lock()']
  for i,x in enumerate(X):
   for j,p in enumerate(P):
    for k,(st,call) in enumerate((('','G->in();'),('static ','O::in(G);'),('S','G->in();'))):
     xx=x.replace('P;',p+';').replace('K','0x23DF4554').replace('V','tls_00c924ac_0')
     if k==1: xx=xx.replace('n ','o->n ').replace('n++','o->n++').replace('l.lock','o->l.lock').replace('&l','&o->l').replace('= l;','= o->l;').replace('this','o')
     O='struct O { int z[2]; int mode; int n; int y[2]; HkLock l; '+('static ' if k==1 else '')+'void in('+('O* o' if k==1 else '')+') { '+xx+' } };\nextern O* G;\n'
     if k==2: O=O.replace('int mode; int n; int y[2];','int mode; int n; int y[2];').replace('int z[2];','virtual ~O(); int z;')
     it.append((f'{i}{j}{k}',L+TL+'static inline void lk(HkLock* l) { l->lock(); }\n'+O+'extern "C" void fn_00c924ac() { '+call+' }\n'+A%(a,a)))
  r=sweep(a,it,5); show(a,r[0][2],40)
