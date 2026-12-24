import sys,os,itertools,subprocess
import nd7; from nd7 import *
F.clear()
from mam import main
P=[]
for ty in ('s64','u64'):
 G='struct Gg { u32 z0; u32 cv, mx, z1; %s n16; u64 m24; bool b32; char z2[2216-33]; %s n2216; inline %s get() { sc2(mx, 0, 102); %s r = n16; sc1(mx, 104); return r; } inline void wait() { sc2(mx, 0, 102); sc2(cv, 0, 107); sc1(mx, 104); } };\nGg g __asm__("lbl_01551208");\n'%(ty,ty,ty,ty)
 D='do { g.wait(); sc1(30, 141); b = g.get(); } while ((u64)(b - g.n2216) < g.m24);'
 W1='while (a == (b = g.get())) g.wait();'; W2='for (;;) { b = g.get(); if (a != b) break; g.wait(); }'
 for W in (W1,W2):
  for c in ('T a = g.get(); T b; if ((u64)(a - g.n2216) < g.m24) { %s } else { if (!g.b32) { g.n2216 = a; return; } %s } g.n2216 = b;'%(D,W),
  'T a = g.get(); T b; if ((u64)(a - g.n2216) >= g.m24) { if (!g.b32) { g.n2216 = a; return; } %s } else { %s } g.n2216 = b;'%(W,D),
  'T a = g.get(); T b; if ((u64)(a - g.n2216) >= g.m24) { if (g.b32) { %s g.n2216 = b; } else g.n2216 = a; } else { %s g.n2216 = b; }'%(W,D),
  'T a = g.get(); T b; if ((u64)(a - g.n2216) < g.m24) { %s g.n2216 = b; } else if (g.b32) { %s g.n2216 = b; } else g.n2216 = a;'%(D,W),
  'T a = g.get(); if ((u64)(a - g.n2216) < g.m24) { T b; %s g.n2216 = b; } else if (g.b32) { T b; %s g.n2216 = b; } else g.n2216 = a;'%(D,W),
  'T a = g.get(); if ((u64)(a - g.n2216) < g.m24) { g.wait(); sc1(30, 141); T b = g.get(); while ((u64)(b - g.n2216) < g.m24) { g.wait(); sc1(30, 141); b = g.get(); } g.n2216 = b; } else if (g.b32) { T b; %s g.n2216 = b; } else g.n2216 = a;'%(W)):
   P.append(SA+SC+G+'void f() { %s }'%c.replace('T ',ty+' '))
C('00b7a270','v',*dict.fromkeys(P))
P=[]
# 00b7e1f8
HNN=open(os.environ['S']+'/hkok/00b7e554.cpp').read()
import re
k=HNN.index('int f(void* c, Ob**'); pre=HNN[:k]; pre=pre[pre.rindex('nop\\n");\n')+9 if 'nop\\n' in pre else 0:]
open(os.environ['S']+'/pre7e.txt','w').write(pre)
if __name__=='__main__': main()
