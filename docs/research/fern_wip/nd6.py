import sys,os,itertools,subprocess
import nd5; from nd5 import *
F.clear()
from mam import main
SC=''.join(l+'\n' for l in open(os.environ['S']+'/hkok/00b7a5e4.cpp') if 0)
SC='''static inline int sc1(u64 a1, int k) { register u64 p1 __asm__("3") = a1; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(n) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
static inline int sc2(u64 a1, u64 a2, int k) { register u64 p1 __asm__("3") = a1; register u64 p2 __asm__("4") = a2; register u64 n __asm__("11") = k; __asm__ volatile ("sc" : "+r"(p1), "+r"(p2), "+r"(n) : : "r0", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return p1; }
'''
P=[]
for ty in ('s64','u64'):
 G='struct Gg { u32 z0; u32 cv, mx, z1; %s n16; u64 m24; bool b32; char z2[2216-33]; %s n2216; inline %s get() { sc2(mx, 0, 102); %s r = n16; sc1(mx, 104); return r; } inline void wait() { sc2(mx, 0, 102); sc2(cv, 0, 107); sc1(mx, 104); } };\nGg g __asm__("lbl_01551208");\n'%(ty,ty,ty,ty)
 for c in ('T a = g.get(); if ((u64)(a - g.n2216) < g.m24) return; T b; if (g.b32) { while ((b = g.get()) == a) g.wait(); } else { do { g.wait(); sc1(30, 141); b = g.get(); } while ((u64)(b - g.n2216) >= g.m24); } g.n2216 = b;',
 'T a = g.get(); if ((u64)(a - g.n2216) >= g.m24) { T b; if (g.b32) { b = g.get(); while (a == b) { g.wait(); b = g.get(); } } else { do { g.wait(); sc1(30, 141); b = g.get(); } while ((u64)(b - g.n2216) >= g.m24); } g.n2216 = b; }',
 'T a = g.get(); if ((u64)(a - g.n2216) >= g.m24) { T b; if (g.b32) { while (a == (b = g.get())) g.wait(); } else { do { g.wait(); sc1(30, 141); b = g.get(); } while ((u64)(b - g.n2216) >= g.m24); } g.n2216 = b; }',
 'T a = g.get(); if ((u64)(a - g.n2216) < g.m24) return; if (g.b32) { T b; while (a == (b = g.get())) g.wait(); g.n2216 = b; } else { T b; do { g.wait(); sc1(30, 141); b = g.get(); } while ((u64)(b - g.n2216) >= g.m24); g.n2216 = b; }',
 'T a = g.get(); u64 d = a - g.n2216; if (d < g.m24) return; T b = a; if (g.b32) { while (a == (b = g.get())) g.wait(); } else { while (d >= g.m24) { g.wait(); sc1(30, 141); b = g.get(); d = b - g.n2216; } } g.n2216 = b;',
 'T a = g.get(); u64 d = a - g.n2216; if (d >= g.m24) { T b; if (g.b32) { while (a == (b = g.get())) g.wait(); } else { do { g.wait(); sc1(30, 141); b = g.get(); d = b - g.n2216; } while (d >= g.m24); } g.n2216 = b; }'):
  P.append(SA+SC+G+'void f() { %s }'%c.replace('T ',ty+' '))
C('00b7a270','v',*dict.fromkeys(P))
if __name__=='__main__': main()
