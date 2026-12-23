from dt75 import *
L='#include "wkc2_lock.h"\n'
if __name__=='__main__':
  a='00bdbba8'
  sweep(a,[('g',L+'struct V { virtual void z0(); virtual void z1(); virtual void z2(); virtual void z3(); virtual void* f(int, void*); char q[2588]; Lock l; };\nextern "C" void* fn_00bdbba8(V* s, int a, void* b) { Guard<Lock> g(&s->l); return s->f(a, b); }\n'+A%(a,a))],2)
  a='00cab518'
  r=sweep(a,[('g',L+'struct T : HkLock { int w; };\nextern "C" int fn_00cab518(T* t) { t->lock(); return t->w; }\n'+A%(a,a)),('m',L+'struct T { HkLock l; int w; };\nextern "C" int fn_00cab518(T* t) { t->l.lock(); return t->w; }\n'+A%(a,a))],2); show(a,r[0][2],40)
  for a in ('00cb9d00','00cba4f8'):
   it=[]
   for b in ('--r->n; r->k >>= 1; if (r->n == 0) r->a = -15;','r->k >>= 1; if (--r->n == 0) r->a = -15;','r->n--; r->k = r->k >> 1; if (r->n == 0) r->a = -15;'):
    for w in ('G->lock(); @ G->unlock();','HkLock* l = G; l->lock(); @ l->unlock();'):
     it.append((b+w,L+'struct R { int a; s16 n; u16 k; };\nextern HkLock* G;\nextern "C" void fn_'+a+'(R* r) { if (r->a != -47) { '+w.replace('@',b)+' } }\n'+A%(a,a)))
   r=sweep(a,it,2); show(a,r[0][2],40)
  a='00c924ac'; it=[]
  for w in ('if (tls_00bdd1b0_0.f_4 != 0x23DF4554) { o->l.lock(); o->n = 1; tls_00bdd1b0_0.f_4 = 0x23DF4554; } else o->n++;','if (tls_00bdd1b0_0.f_4 == 0x23DF4554) o->n++; else { o->l.lock(); o->n = 1; tls_00bdd1b0_0.f_4 = 0x23DF4554; }','if (tls_00bdd1b0_0.f_4 != 0x23DF4554) { o->l.lock(); tls_00bdd1b0_0.f_4 = 0x23DF4554; o->n = 1; } else ++o->n;'):
   it.append((w[30:50],L+'struct tlsr { void* f_0; int f_4; };\nextern __thread tlsr tls_00bdd1b0_0;\nstruct O { int z[3]; int n; int y[2]; HkLock l; };\nextern O* G;\nextern "C" void fn_00c924ac() { O* o = G; '+w+' }\n'+A%(a,a)))
   it.append((w[30:50]+'G',L+'struct tlsr { void* f_0; int f_4; };\nextern __thread tlsr tls_00bdd1b0_0;\nstruct O { int z[3]; int n; int y[2]; HkLock l; };\nextern O* G;\nextern "C" void fn_00c924ac() { '+w.replace('o->','G->')+' }\n'+A%(a,a)))
  r=sweep(a,it,2); show(a,r[0][2],40)
