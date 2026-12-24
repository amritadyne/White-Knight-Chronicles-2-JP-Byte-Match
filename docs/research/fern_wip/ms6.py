import ms3; from ms3 import *
F.clear()
from mam import main
M='static inline u32 m(u32 v, u32 s) { return (v & 255) << s; }\n'
CB='struct Cb { int x[2]; u32* p; };\n'
TS=[('struct Sb { int a[256]; inline void s(int i, int v) { a[i] = v; } };\nstruct T { char x[80]; Sb b; };\n','t->b.s(h[0] + 128, 1); t->b.s(h[0] + 144, 0);'),
('struct Bb { char x[80]; };\nstruct Sb { int a[256]; inline void s(int i, int v) { a[i] = v; } };\nstruct T : Bb, Sb { };\n','t->s(h[0] + 128, 1); t->s(h[0] + 144, 0);'),
('struct Sb { int a[256]; inline int& s(int i) { return a[i]; } };\nstruct T { char x[80]; Sb b; };\n','t->b.s(h[0] + 128) = 1; t->b.s(h[0] + 144) = 0;'),
('struct Sb { int a[256]; };\nstruct T { char x[80]; Sb b; };\n','Sb& b = t->b; b.a[h[0] + 128] = 1; b.a[h[0] + 144] = 0;'),
('struct T { int a[128]; char x[80]; int b[128]; };\n','t->a[h[0] + 148] = 1; t->a[h[0] + 164] = 0;'),
('struct Rs { int x[20]; int v; };\nstruct T { int a[1]; };\n','((Rs*)&t->a[h[0] + 128])->v = 1; ((Rs*)&t->a[h[0] + 144])->v = 0;')]
BO=[]
for ts,z in TS:
  for a in ('m(s, 8) | (m(h[1], 4) | h[2])','m(s, 8) | m(h[1], 4) | h[2]'):
   b=V2[0]
   for r in OR:
    for w in WR[:3]: BO.append('struct Pr { u32 a, b; };\n'+M+CB+ts+'void f(T* t, Cb* c, u8* h, u32 s, u32 o) { %s %s %s }'%(z,r%(a,b),w))
C('00b40f7c','P1TP2CbPhjj',*BO)
if __name__=='__main__': main()
