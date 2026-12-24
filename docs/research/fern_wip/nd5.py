import sys,os,itertools
import nb7; from nb7 import *
F.clear()
from mam import main
SC='static inline u32 cp3(u32 a, u32 b) { register u64 n __asm__("11") = 102; register u64 x __asm__("3") = a; register u64 y __asm__("4") = b; __asm__ volatile("sc" : "+r"(x), "+r"(n), "+r"(y) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "cr0", "cr1", "cr5", "cr6", "cr7", "ctr", "xer", "memory"); return x; }\nstatic inline u32 cw(u32 a, u64 b) { register u64 n __asm__("11") = 107; register u64 x __asm__("3") = a; register u64 y __asm__("4") = b; __asm__ volatile("sc" : "+r"(x), "+r"(n), "+r"(y) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "cr0", "cr1", "cr5", "cr6", "cr7", "ctr", "xer", "memory"); return x; }\nstatic inline u32 mu(u32 a) { register u64 n __asm__("11") = 104; register u64 x __asm__("3") = a; __asm__ volatile("sc" : "+r"(x), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "cr0", "cr1", "cr5", "cr6", "cr7", "ctr", "xer", "memory"); return x; }\nstatic inline u32 us(u32 a) { register u64 n __asm__("11") = 141; register u64 x __asm__("3") = a; __asm__ volatile("sc" : "+r"(x), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "cr0", "cr1", "cr5", "cr6", "cr7", "ctr", "xer", "memory"); return x; }\n'
P=[]
for gt in ('inline u64 get() { cp3(mx, 0); u64 r = n16; mu(mx); return r; }','inline s64 get() { cp3(mx, 0); s64 r = n16; mu(mx); return r; }'):
 for wt in ('inline void wait() { cp3(mx, 0); cw(cv, 0); mu(mx); }',):
  for b in ('u64 a = g.get(); if (g.n16b - g.m24 < 0) return;',):
   G='struct Gg { u32 z0; u32 cv, mx, z1; s64 n16; s64 m24; bool b32; char z2[2216-33]; s64 n2216; %s %s };\nGg g __asm__("lbl_01551208");\n'%(gt,wt)
   for c in ('u64 a = g.get(); if ((u64)(a - g.n2216) < (u64)g.m24) return; if (g.b32) { while (a == g.get()) g.wait(); } else { do { g.wait(); us(30); a = g.get(); } while ((u64)(a - g.n2216) >= (u64)g.m24); }','u64 a = g.get(); if ((u64)(a - g.n2216) >= (u64)g.m24) { if (g.b32) { while (a == g.get()) g.wait(); } else { do { g.wait(); us(30); } while ((u64)(g.get() - g.n2216) >= (u64)g.m24); } }','u64 a = g.get(); u64 d = a - g.n2216; if (d < (u64)g.m24) return; if (g.b32) { while (g.get() == a) g.wait(); } else { while (d >= (u64)g.m24) { g.wait(); us(30); d = g.get() - g.n2216; } }','u64 a = g.get(); if (g.b32) { if ((u64)(a - g.n2216) >= (u64)g.m24) while (a == g.get()) g.wait(); } else { while ((u64)(g.get() - g.n2216) >= (u64)g.m24) { g.wait(); us(30); } }'):
    P.append(SA+SC+G+'void f() { %s }'%c)
C('00b7a270','v',*dict.fromkeys(P))
if __name__=='__main__': main()
