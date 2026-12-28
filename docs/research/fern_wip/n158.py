import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00fce338'; J=[]
H='#include "wkc2.h"\nstruct hkBool { char m_bool; hkBool(bool b) : m_bool(b) {} operator bool() const { return m_bool != 0; } };\nextern "C" { u32 fn_00fcdc58(void*, const void*); hkBool fn_00fcd73c(void*, u32); DT fn_00fcd690(void*, u32, DT); void fn_00fce0c8(void*, const void*, DT); }\n'
for b in ('u32 i = fn_00fcdc58(t, k); if (fn_00fcd73c(t, i)) return fn_00fcd690(t, i, d); fn_00fce0c8(t, k, d); return d;','u32 i = fn_00fcdc58(t, k); if (fn_00fcd73c(t, i)) d = fn_00fcd690(t, i, d); else fn_00fce0c8(t, k, d); return d;','u32 i = fn_00fcdc58(t, k); DT r = d; if (fn_00fcd73c(t, i)) r = fn_00fcd690(t, i, d); else fn_00fce0c8(t, k, d); return r;','u32 i = fn_00fcdc58(t, k); DT r; if (fn_00fcd73c(t, i)) { r = fn_00fcd690(t, i, d); } else { fn_00fce0c8(t, k, d); r = d; } return r;','u32 i = fn_00fcdc58(t, k); if (fn_00fcd73c(t, i)) { DT o = fn_00fcd690(t, i, d); return o; } fn_00fce0c8(t, k, d); return d;'):
 for w in (0,1,2,3):
  for dt in ('void*','u32','u64','int'):
   h=H
   if w==0: g='extern "C" DT f_X(void* t, const void* k, DT d) { %s }\n'%b
   if w==1: g='static inline DT in(void* t, const void* k, DT d) { %s }\nextern "C" DT f_X(void* t, const void* k, DT d) { return in(t, k, d); }\n'%b
   if w==2: g='static inline DT in(void* t, const void* k, DT d) { %s }\nextern "C" void* f_X(void* t, const void* k, void* d) { return (void*)in(t, k, (DT)d); }\n'%b
   if w==3: g='static inline DT in(void* t, const void* k, DT d) { %s }\nextern "C" u32 f_X(void* t, const void* k, u32 d) { return (u32)in(t, k, (DT)d); }\n'%b
   J.append(((h+g).replace('DT',dt).replace('X',a),(b,w,dt)))
sy='f_'+a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
