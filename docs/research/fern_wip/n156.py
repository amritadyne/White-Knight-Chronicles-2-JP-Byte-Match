import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00fce338'; J=[]
H='#include "wkc2.h"\nstruct hkBool { char m_bool; hkBool(bool b) : m_bool(b) {} operator bool() const { return m_bool != 0; } };\nextern "C" { u32 fn_00fcdc58(void*, const void*); hkBool fn_00fcd73c(void*, u32); void* fn_00fcd690(void*, u32, void*); void fn_00fce0c8(void*, const void*, void*); }\n'
for b in ('u32 i = fn_00fcdc58(t, k); if (fn_00fcd73c(t, i)) return fn_00fcd690(t, i, d); fn_00fce0c8(t, k, d); return d;','u32 i = fn_00fcdc58(t, k); hkBool r = fn_00fcd73c(t, i); if (r.m_bool) return fn_00fcd690(t, i, d); fn_00fce0c8(t, k, d); return d;','u32 i = fn_00fcdc58(t, k); if (!fn_00fcd73c(t, i)) { fn_00fce0c8(t, k, d); return d; } return fn_00fcd690(t, i, d);','u32 i = fn_00fcdc58(t, k); if (fn_00fcd73c(t, i)) { d = fn_00fcd690(t, i, d); } else fn_00fce0c8(t, k, d); return d;'):
 for it in ('u32','void*'):
  J.append(((H+'void* f_X(void* t, const void* k, void* d) { %s }\n'%b).replace('X',a).replace('u32 i =',it+' i =').replace('u32 fn_00fcdc58',it+' fn_00fcdc58').replace('(void*, u32','(void*, '+it),(b,it)))
sy='_Z10f_%sPvPKvS_'%a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
a='00fe1d00'; J=[]
H='#include "wkc2.h"\nstruct Sh { u32 z[4]; u8 y; u8 m_17; }; struct E { Sh** m_0; int m_4; u32 z[17]; char zz[4]; }; struct Ea { u32 z[14]; Sh** d; int n; int c; u32 y[3]; }; struct T { u8 a, b; u8 m_2; u8 c; u32 z[6]; Ea* m_28; int m_32; };\n'
for b in ('for (int i = 0; i < t->m_32; i++) { Ea& e = t->m_28[i]; for (int j = 0; j < e.n; j++) { if (e.d[j]->m_17) { t->m_2 = 2; return; } } } t->m_2 = 1;','int r = 1; for (int i = 0; i < t->m_32; i++) { const Ea& e = t->m_28[i]; for (int j = 0; j < e.n; j++) { if (e.d[j]->m_17) { r = 2; t->m_2 = r; return; } } } t->m_2 = r;','int n = t->m_32; for (int i = 0; i < n; i++) { Ea* e = &t->m_28[i]; int m = e->n; for (int j = 0; j < m; j++) { if (e->d[j]->m_17 != 0) { t->m_2 = 2; return; } } } t->m_2 = 1;','for (int i = 0; i < t->m_32; i++) { Ea& e = t->m_28[i]; for (int j = 0; j < e.n; j++) { Sh* s = e.d[j]; if (s->m_17) { t->m_2 = 2; return; } } } t->m_2 = 1;'):
  for ps in ('Sh**','Shp*'):
    J.append(((H+'void f_X(T* t) { %s }\n'%b).replace('X',a),(b,ps)))
sy='_Z10f_%sP1T'%a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
