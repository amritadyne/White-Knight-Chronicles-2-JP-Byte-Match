import ms3; from ms3 import *
F.clear()
from mam import main
T2='struct Cb { int x[2]; u32* p; };\nstruct T { long long l; char x[72]; int a[256]; };\nstatic inline u32 m(u32 v, u32 s) { return (v & 255) << s; }\nstatic inline void sb(T* t, int o, int v) { t->a[o] = v; }\n'
Z=['t->a[h[0] + 128] = 1; t->a[h[0] + 144] = 0;']
V1=['m(s, 8) | (m(h[1], 4) | h[2])','m(s, 8) | m(h[1], 4) | h[2]','m(s, 8) | m(h[1], 4) | m(h[2], 0)']
W2=WR[:3]+['c->p = p + 4; p[1] = v1; p[0] = r1; q[1] = v2; q[0] = r2;','W2']
BO=[]
CW='inline void w(u32 a, u32 b) { u32* q = p; %s } '
for z in Z:
 for a in V1:
  for b in V2:
   for r in OR:
    for w in WR[:3]: BO.append('struct Pr { u32 a, b; };\n'+T2+'void f(T* t, Cb* c, u8* h, u32 s, u32 o) { %s %s %s }'%(z,r%(a,b),w))
   for w in ('p = q + 2; q[1] = b; q[0] = a;','q[1] = b; q[0] = a; p = q + 2;'):
     BO.append(T2.replace('u32* p; }','u32* p; %s}'%(CW%w))+'void f(T* t, Cb* c, u8* h, u32 s, u32 o) { %s c->w((h[0] * 4 + 5952) | 0x40000, %s); c->w((h[0] * 4 + 5760) | 0x40000, %s); }'%(z,a,b))
     BO.append(T2+'struct Cl { u32* p; %s};\nvoid f(T* t, Cb* c, u8* h, u32 s, u32 o) { %s Cl l; l.p = c->p; l.w((h[0] * 4 + 5952) | 0x40000, %s); l.w((h[0] * 4 + 5760) | 0x40000, %s); c->p = l.p; }'%(CW%w,z,a,b))
C('00b40f7c','P1TP2CbPhjj',*BO)
if __name__=='__main__': main()
