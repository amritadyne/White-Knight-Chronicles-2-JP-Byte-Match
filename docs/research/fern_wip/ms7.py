import ms3; from ms3 import *
F.clear()
from mam import main
M='static inline u32 m(u32 v, u32 s) { return (v & 255) << s; }\n'
CB='struct Cb { int x[2]; u32* p; };\n'
BO=[]
for ts in ('struct __attribute__((aligned(128))) T { char x[80]; int a[256]; };\n','struct T { char x[80]; int a[256]; } __attribute__((aligned(128)));\n'):
  for a in ('m(s, 8) | (m(h[1], 4) | h[2])','m(s, 8) | m(h[1], 4) | h[2]','m(s, 8) | (m(h[1], 4) | m(h[2], 0))'):
   for b in V2:
    for r in OR+['u32 k = h[0]; u32 v1 = %s; u32 v2 = %s; u32 r1 = (k * 4 + 5952) | 0x40000; u32 r2 = (k * 4 + 5760) | 0x40000;','u32 k = h[0]; u32 v1 = %s; u32 r1 = (k * 4 + 5952) | 0x40000; u32 v2 = %s; u32 r2 = (k * 4 + 5760) | 0x40000;']:
     for w in WR[:3]: BO.append('struct Pr { u32 a, b; };\n'+M+CB+ts+'void f(T* t, Cb* c, u8* h, u32 s, u32 o) { t->a[h[0] + 128] = 1; t->a[h[0] + 144] = 0; %s %s }'%(r%(a,b),w))
C('00b40f7c','P1TP2CbPhjj',*BO)
if __name__=='__main__': main()
