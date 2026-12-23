from dt116 import *
import sys
GD={'g':'Guard<Lock> g(&t->l);','r':'struct GR { Lock& l; GR(Lock& k) : l(k) { l.lock(); } ~GR() { l.unlock(); } } g(t->l);','t':'struct GR { T* l; GR(T* k) : l(k) { l->l.lock(); } ~GR() { l->l.unlock(); } } g(t);'}
if __name__=='__main__':
   a='00bdb614'; it=[]
   for ni,n in enumerate((('',' throw()'),)):
     for xi,x in enumerate(AL):
      for ot in ('u32','void*'):
       for bi,b in enumerate(('o[i] = (OT)((u32)t->al(n) & ~15);','u32 v = (u32)t->al(n); v &= ~15; o[i] = (OT)v;')):
        it.append((f'{ni}{xi}{ot}{bi}',LL(*n)+HP.replace('@',x)+'extern "C" void X(T* t, OT* o, int c, u32 n) { Guard<Lock> g(&t->l); for (int i = 0; i < c; i++) { '.replace('X','fn_'+a).replace('OT',ot)+b.replace('OT',ot)+' } }\n'+A%(a,a)))
   r=sweep(a,it,4); show(a,r[0][2],34)
   a='00bdbf5c'; it=[]
   for ni,n in enumerate((('',''),('',' throw()'))):
    for gn,g in GD.items():
     for xi,x in enumerate(AL):
      for bi,b in enumerate(('extern "C" void* X(T* t, u32 n) { @ return (void*)((u32)t->al(n) & ~15); }\n','extern "C" u32 X(T* t, u32 n) { @ u32 r = (u32)t->al(n); r &= ~15; return r; }\n','extern "C" void* X(T* t, u32 n) { @ void* r = (void*)t->al(n); return (void*)((u32)r & ~15); }\n')):
       it.append((f'{ni}{gn}{xi}{bi}',LL(*n)+HP.replace('@',x)+b.replace('X','fn_'+a).replace('@',g)+A%(a,a)))
   r=sweep(a,it,4); show(a,r[0][2],34)
   a='00bdbd38'; it=[]
   for ni,n in enumerate((('',''),('',' throw()'))):
    for gn,g in GD.items():
     for xi,x in enumerate(FR):
      for bi,b in enumerate(('for (int i = 0; i < c; i++) if (o[i]) t->fr(o[i]);','for (int i = 0; i < c; i++, o++) if (*o) t->fr(*o);','for (int i = 0; i < c; i++) { char* p = *o++; if (p) t->fr(p); }','for (int i = 0; i < c; i++) { char* p = o[i]; if (!p) continue; t->fr(p); }')):
       it.append((f'{ni}{gn}{xi}{bi}',LL(*n)+HP.replace('@',x)+'extern "C" void X(T* t, char** o, int c) { '.replace('X','fn_'+a)+g+b+' }\n'+A%(a,a)))
   r=sweep(a,it,4); show(a,r[0][2],34)
