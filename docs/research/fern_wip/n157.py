import os,sys,itertools; sys.path.insert(0,os.environ['S'])
from kp import *
a='00fce338'; J=[]
H='#include "wkc2.h"\nstruct hkBool { char m_bool; hkBool(bool b) : m_bool(b) {} operator bool() const { return m_bool != 0; } };\nextern "C" { u32 fn_00fcdc58(void*, const void*); hkBool fn_00fcd73c(void*, u32); void* fn_00fcd690(void*, u32, void*); void fn_00fce0c8(void*, const void*); }\n'
for b in ('IT i = fn_00fcdc58(t, k); if (fn_00fcd73c(t, i)) return fn_00fcd690(t, i, d); fn_00fce0c8(t, k); return d;','IT i = fn_00fcdc58(t, k); if (fn_00fcd73c(t, i)) d = fn_00fcd690(t, i, d); else fn_00fce0c8(t, k); return d;','IT i = fn_00fcdc58(t, k); void* r = d; if (fn_00fcd73c(t, i)) { r = fn_00fcd690(t, i, d); } else { fn_00fce0c8(t, k); } return r;','IT i = fn_00fcdc58(t, k); if (!fn_00fcd73c(t, i)) { fn_00fce0c8(t, k); return d; } return fn_00fcd690(t, i, d);'):
 for it in ('u32','void*'):
  for q in ('d','(void*)(u32)d'):
   J.append(((H+'void* f_X(void* t, const void* k, void* d) { %s }\n'%b.replace('t, i, d','t, i, '+q)).replace('X',a).replace('IT i =',it+' i =').replace('u32 fn_00fcdc58',it+' fn_00fcdc58').replace('(void*, u32','(void*, '+it),(b,it,q)))
sy='_Z10f_%sPvPKvS_'%a; R=run(a,sy,J,HF); keep(a,sy,'hk3',R,J)
