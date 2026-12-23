from dt75 import *
import dt74
C2=[f'c.a[{i}] = 0;' for i in range(10)]
if __name__=='__main__':
  for ty in ('int','void*'):
    c=climb('00126cb0',lambda s:dt74.mk('m',ty,0,s),C2+[f'v272 = ({ty})g1;',f'v276 = ({ty})g2;','c.a10 = 1;'],20)
    if c==0: break
  show('00126cb0','build/try/sw/00126cb0_best.cpp',40)
  a='00568c14'; it=[]
  H='struct D { char q[24]; void* v; char z[127664]; void* w; };\n'
  I1='static inline u32 fnd(D* d, X* x) { return stub_0055eb2c(d->w, (u16)fn_00559934(x)); }\nstatic inline void put(D* d, u32 q, X* x) { stub_00563354(q, d->v, (u16)fn_00559934(x)); }\n'
  I2='static inline u32 fnd(void* w, X* x) { return stub_0055eb2c(w, (u16)fn_00559934(x)); }\nstatic inline void put(u32 q, void* v, X* x) { stub_00563354(q, v, (u16)fn_00559934(x)); }\n'
  I3='static inline u16 id(X* x) { return fn_00559934(x); }\n'
  for i,(I,h) in enumerate(((I1,'u32 q = fnd(d, &x); if (q) put(d, q, &x);'),(I2,'u32 q = fnd(d->w, &x); if (q) put(q, d->v, &x);'),(I3,'u32 q = stub_0055eb2c(d->w, id(&x)); if (q) stub_00563354(q, d->v, id(&x));'),(I3,'if (u32 q = stub_0055eb2c(d->w, id(&x))) stub_00563354(q, d->v, id(&x));'),(I3,'X* y = &x; u32 q = stub_0055eb2c(d->w, id(y)); if (q) stub_00563354(q, d->v, id(y));'),(I3,'void* w = d->w; u32 q = stub_0055eb2c(w, id(&x)); if (!q) continue; w = d->v; stub_00563354(q, w, id(&x));'))):
   for f in ('if (!fn_0055b318(&x)) continue; @','if (fn_0055b318(&x)) { @ }'):
    for ob in ('void*','X*'):
      it.append((f'{i}{f[:20]}{ob}',R+X+B3+lx('void','005609a8','void*, void*')+lx('int','005648c8','void*, u32*')+lx('u32','0055eb2c','void*, int')+lx('void','00563354','u32, void*, int')+lx('u8','00560e48','void*, X*, u32')+f'extern "C" int fn_00559934({ob});\n'+H+I+'extern "C" void fn_00568c14(D* d) { stub_005609a8(d->w, d->v); u32 a[42]; int n = stub_005648c8(d, a); for (int i = 0; i != n; i++) { X x; stub_00560e48(d, &x, a[i]); '+f.replace('@',h)+' } }\n'+A%(a,a)))
  r=sweep(a,it,4)
