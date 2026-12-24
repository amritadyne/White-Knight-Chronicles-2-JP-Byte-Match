import sys,os,itertools,subprocess
import nd6; from nd6 import *
F.clear()
from mam import main
P=[]
for ty in ('s64','u64'):
 G='struct Gg { u32 z0; u32 cv, mx, z1; %s n16; u64 m24; bool b32; char z2[2216-33]; %s n2216; inline %s get() { sc2(mx, 0, 102); %s r = n16; sc1(mx, 104); return r; } inline void wait() { sc2(mx, 0, 102); sc2(cv, 0, 107); sc1(mx, 104); } };\nGg g __asm__("lbl_01551208");\n'%(ty,ty,ty,ty)
 for c in ('T a = g.get(); if ((u64)(a - g.n2216) >= g.m24) { if (g.b32) { T b; while (a == (b = g.get())) g.wait(); a = b; } } else { do { g.wait(); sc1(30, 141); a = g.get(); } while ((u64)(a - g.n2216) < g.m24); } g.n2216 = a;',
 'T a = g.get(); if ((u64)(a - g.n2216) < g.m24) { do { g.wait(); sc1(30, 141); a = g.get(); } while ((u64)(a - g.n2216) < g.m24); } else if (g.b32) { T b; while (a == (b = g.get())) g.wait(); a = b; } g.n2216 = a;',
 'T a = g.get(); T b = a; if ((u64)(a - g.n2216) < g.m24) { do { g.wait(); sc1(30, 141); b = g.get(); } while ((u64)(b - g.n2216) < g.m24); } else if (g.b32) { while (a == (b = g.get())) g.wait(); } g.n2216 = b;',
 'T a = g.get(); T b = a; if ((u64)(a - g.n2216) < g.m24) { while ((u64)(b - g.n2216) < g.m24) { g.wait(); sc1(30, 141); b = g.get(); } } else if (g.b32) { while (a == b) { b = g.get(); if (a != b) break; g.wait(); } } g.n2216 = b;',
 'T a = g.get(); T b = a; if ((u64)(a - g.n2216) < g.m24) { while ((u64)(b - g.n2216) < g.m24) { g.wait(); sc1(30, 141); b = g.get(); } } else if (g.b32) { b = g.get(); while (a == b) { g.wait(); b = g.get(); } } g.n2216 = b;',
 'T a = g.get(); if ((u64)(a - g.n2216) < g.m24) { T b; do { g.wait(); sc1(30, 141); b = g.get(); } while ((u64)(b - g.n2216) < g.m24); g.n2216 = b; return; } if (g.b32) { T b; while (a == (b = g.get())) g.wait(); g.n2216 = b; return; } g.n2216 = a;'):
  P.append(SA+SC+G+'void f() { %s }'%c.replace('T ',ty+' '))
C('00b7a270','v',*dict.fromkeys(P))
if __name__=='__main__': main()
