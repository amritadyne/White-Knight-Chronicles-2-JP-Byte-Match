import sys,os
import nb3; from nb3 import *
F.clear()
from mam import main
Z3='struct Rb { virtual void v0(); inline ~Rb() {} }; struct Rd : Rb { u32 z[%d]; Rd(void* const&) __asm__("fn_00ae4b2c"); virtual void v0(); inline ~Rd() {} };\nstruct T; extern "C" { void* fn_00bcdf30(u32, u32); static __attribute__((noinline)) bool fn_00b604a0(T* t, Rd* d) { __asm__("" : : "r"(t), "r"(d)); stub_any(); bool r; __asm__("" : "=r"(r)); return r; } }\n'
import itertools as it
P=[]
for n in (34,33,32):
 for o in it.permutations(('a4 = p;','ok = true;','a8 = x;')):
  P.append(SA+Z3%n+'struct T { %s T(void* p, u32 x); };\nT::T(void* p, u32 x) : %s { %svoid* q = p; Rd d(q); if (fn_00b604a0(this, &d)) { %s } else ok = false; }'%(fl,ini2,b2,' '.join(o)))
K('00b60660','T','Pvj',*P); K('00b607b4','T','Pvj',*P)
P=[]
TB='static inline u64 tb() { u64 t; do { __asm__ volatile("mftb %0" : "=r"(t)); } while (t == 0); return t; }\n'
TB2='static inline u64 tb() { u64 t; __asm__ volatile("1: mftb %0; cmpwi 7,%0,0; beq- 7,1b" : "=r"(t) : : "cr7"); return t; }\n'
GG='struct En { u32 z[4]; void* p; u32 y; };\nstruct Gt { char z0[672]; int i; int z676; En e[64]; char z1[%d]; u32 lk[8]; u64 t0; bool on; };\nextern "C" { int fn_0105af08(void*, u64); int fn_0105af28(void*); int fn_00bcc1d0(const char*, ...); void* fn_00c61740(void*, const char*); void* fn_00c6b7a8(void*); void* fn_00c6d290(void*, int); }\nextern char co[] __asm__("lbl_01552ac0"); Gt g __asm__("lbl_G");\n'%(2240-680-64*24)
for tb in (TB,TB2):
 for ix in ('g.e[g.i].p = x; u64 t = tb(); g.i = (g.i + 1) % 64;','u64 t; g.e[g.i].p = x; t = tb(); g.i = (g.i + 1) % 64;'):
  for d in ('u64 d = t - g.t0; if (g.on) fn_00bcc1d0("A", t, d, x);','if (g.on) fn_00bcc1d0("A", t, t - g.t0, x);'):
   for w in ('int r = fn_0105af08(g.lk, 0); if (r != 0) { fn_00c6b7a8(fn_00c6d290(fn_00c61740(co, "B"), r)); return; } %s if (fn_0105af28(g.lk) != 0) fn_00c6b7a8(fn_00c61740(co, "C"));','int r = fn_0105af08(g.lk, 0); if (r == 0) { %s if (fn_0105af28(g.lk) != 0) fn_00c6b7a8(fn_00c61740(co, "C")); } else fn_00c6b7a8(fn_00c6d290(fn_00c61740(co, "B"), r));'):
    P.append(SA+GG+tb+'void f(void* x) { %s }'%(w%(ix+' '+d)))
C('00b7eec4','Pv',*P)
if __name__=='__main__': main()
