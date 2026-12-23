from dt75 import *
if __name__=='__main__':
  flags(HK)
  AR='#include "wkc2.h"\ntemplate <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };\n'
  for a,op in (('00f98380','<'),):
   it=[]
   for k,b in enumerate(('float m = K; for (int i = 0; i < p->n; i++) { m = m < p->d[i] ? m : p->d[i]; } return m;','float m = K; for (int i = 0; i < p->n; i++) { m = p->d[i] < m ? p->d[i] : m; } return m;','float m = K; for (int i = 0; i < p->n; i++) { if (p->d[i] < m) m = p->d[i]; } return m;','float m = K; for (int i = 0; i < p->n; i++) { m = __fsel(m - p->d[i], p->d[i], m); } return m;')):
    it.append((str(k),AR+'extern const float K;\n#define __fsel(a,b,c) __builtin_fsel(a,b,c)\nextern "C" float fn_'+a+'(Ar<float>* p) { '.replace('X','')+b+' }\n'+A%(a,a)))
   r=sweep(a,it,4); show(a,r[0][2],40)
  a='00f591a8'; it=[]
  H=AR+'struct O { int z[11]; void* w; };\nstruct E { O* o; int z[23]; };\n'
  for k,b in enumerate(('w = p; for (int i = 0; i < a.n; i++) if (a.d[i].o) a.d[i].o->w = p;','w = p; Ar<E>& r = a; for (int i = 0; i < r.n; i++) if (r[i].o) r[i].o->w = p;','w = p; int n = a.n; for (int i = 0; i < n; i++) if (a[i].o) a[i].o->w = p;','w = p; Ar<E>& r = a; int n = r.n; for (int i = 0; i < n; i++) { O* o = r[i].o; if (o) o->w = p; }')):
   it.append((str(k),H+'struct T { int z[3]; void* w; Ar<E> a; void f(void* p); };\nvoid T::f(void* p) { '+b+' }\n// as ._ZN1T1fEPv '+a+'\n'))
  r=sweep(a,it,4); show(a,r[0][2],40)
  a='00dda320'; it=[]
  for k,b in enumerate(('Ar<u32>& a = t->a; for (int i = 0; i < a.n; i++) { u32 k = a[i]; q->t[k >> 8] = (u8)k; }','for (int i = 0; i < t->a.n; i++) { u32 k = t->a[i]; q->t[k >> 8] = (u8)k; }','Ar<u32>& a = t->a; for (int i = 0; i < a.n; i++) { q->t[a[i] >> 8] = a[i] & 0xff; }')):
   it.append((str(k),AR+'struct T { int z[3]; Ar<u32> a; }; struct Q { int z[8]; u8* t; };\nextern "C" void fn_00dda320(T* t, Q* q) { '+b+' }\n'+A%(a,a)))
  r=sweep(a,it,4); show(a,r[0][2],40)
  a='00d7d720'; it=[]
  for k,b in enumerate(('for (int i = 0; i < 32; i++) { if (b & (1 << i)) p->a[i] |= b; if (a & (1 << i)) p->a[i] |= a; }',)):
   it.append((str(k),'#include "wkc2.h"\nstruct T { int z[13]; u32 a[32]; };\nextern "C" void fn_00d7d720(T* p, u32 a, u32 b) { '+b+' }\n'+A%(a,a)))
  r=sweep(a,it,4); show(a,r[0][2],40)
