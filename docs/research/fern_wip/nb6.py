import sys,os
import nb5; from nb5 import *
F.clear()
from mam import main
GG='struct En { u64 t, d; void* p; };\nstruct Rg { int i; En e[64]; inline void put(void* x, u64 t, u64 d) { En* q = e + i; q->p = x; q->d = d; q->t = t; i = (i + 1) %% 64; } };\nstruct Gt { char z0[672]; Rg r; char z1[%d]; u32 lk[8]; u64 t0; bool on; ME };\nextern "C" { int fn_0105af08(void*, u64); int fn_0105af28(void*); int fn_00bcc1d0(const char*, ...); void* fn_00c61740(void*, const char*); void* fn_00c6b7a8(void*); void* fn_00c6d290(void*, int); }\nextern char co[] __asm__("lbl_01552ac0"); Gt g __asm__("lbl_G");\n'%(2240-680-64*24)
P=[]
import re as _r
for ix in ('En* e = r.e + r.i; e->p = x; u64 t = tb(); u64 d = t - t0; e->d = d; e->t = t; t0 = t; r.i = (r.i + 1) % 64;','En* e = &r.e[r.i]; e->p = x; u64 t = tb(); u64 d = t - t0; e->d = d; e->t = t; t0 = t; r.i = (r.i + 1) % 64;','En& e = r.e[r.i]; e.p = x; e.t = tb(); e.d = e.t - t0; t0 = e.t; u64 t = e.t; u64 d = e.d; r.i = (r.i + 1) % 64;','En* es = r.e; En* e = es + r.i; e->p = x; u64 t = tb(); u64 d = t - t0; r.i = (r.i + 1) % 64; e->d = d; e->t = t; t0 = t;','En* e = r.e + r.i; e->p = x; u64 t = tb(); u64 d = t - t0; r.i = (r.i + 1) % 64; e->d = d; e->t = t; t0 = t;'):
 for w in ('int q = fn_0105af08(lk, 0); if (q != 0) { fn_00c6b7a8(fn_00c6d290(fn_00c61740(co, "B"), q)); return; } %s if (fn_0105af28(lk) != 0) fn_00c6b7a8(fn_00c61740(co, "C"));','int q = fn_0105af08(lk, 0); if (q == 0) { %s if (fn_0105af28(lk) != 0) fn_00c6b7a8(fn_00c61740(co, "C")); } else fn_00c6b7a8(fn_00c6d290(fn_00c61740(co, "B"), q));'):
  for me in (0,1,2):
   bd=w%(ix+' if (on) fn_00bcc1d0("flip %llu, %lld, %d\\n", t, d, x);')
   if me==0: s=SA+GG.replace('ME','inline void fl(void* x);')+TB+'inline void Gt::fl(void* x) { %s }\nvoid f(void* x) { g.fl(x); }'%bd
   if me==1: s=SA+GG.replace('ME','inline void fl(u32 x);')+TB+'inline void Gt::fl(u32 x) { %s }\nvoid f(u32 x) { g.fl(x); }'%bd.replace('e->p = x','e->p = (void*)x').replace('e.p = x','e.p = (void*)x')
   if me==2: s=SA+GG.replace('ME','inline void fl(u32 x);')+TB+'inline void Gt::fl(u32 x) { %s }\nvoid f(void* x) { g.fl((u32)x); }'%bd.replace('e->p = x','e->p = (void*)x').replace('e.p = x','e.p = (void*)x')
   s=s.replace("co, \"B\"","co, \"[mx] (error) sys_lwmutex_lock() failed in mutex_lock(), ret val = \"").replace("co, \"C\"","co, \"[mx] (error) sys_lwmutex_unlock() failed in mutex_unlock()\"")
   P.append(s)
import mab
C('00b7eec4','Pv',*[p for p in P if 'void f(void* x)' in p])
if __name__=='__main__': main()
