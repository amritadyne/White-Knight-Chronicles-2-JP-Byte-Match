import ms3; from ms3 import *
F.clear()
from mam import main
IN='static inline void st(int* t, int i, int v) { t[i] = v; }\nstatic inline void sz(int* t, int i, int v) { int* z = t + i; z += 20; *z = v; }\nstatic inline int ix(u32 r) { return (int)(r & 0xffff) >> 2; }\n'
Z=['int* z1 = (int*)t + (int)(h[0] + 128); z1 += 20; *z1 = 1; int* z2 = (int*)t + (int)(h[0] + 144); z2 += 20; *z2 = 0;','sz((int*)t, h[0] + 128, 1); sz((int*)t, h[0] + 144, 0);','int i1 = h[0] * 4 + 512; ((Z*)((char*)t + i1))->f = 1; int i2 = h[0] * 4 + 576; ((Z*)((char*)t + i2))->f = 0;','t->a[(h[0] * 4 + 512) >> 2] = 1; t->a[(h[0] * 4 + 576) >> 2] = 0;','t->a[(h[0] * 4 + 512) / 4] = 1; t->a[(h[0] * 4 + 576) / 4] = 0;','t->a[(u32)(h[0] * 4 + 512) / 4] = 1; t->a[(u32)(h[0] * 4 + 576) / 4] = 0;','((Q4*)t)->a[(h[0] + 128)].v = 1; ((Q4*)t)->a[(h[0] + 144)].v = 0;','((R4*)((int*)t + h[0]))->a[128] = 1; ((R4*)((int*)t + h[0]))->a[144] = 0;','{ int* e = t->a; e[(int)h[0] + 128] = 1; } { int* e = t->a; e[(int)h[0] + 144] = 0; }','st(t->a, h[0] + 128, 1); st(t->a, h[0] + 144, 0);','st(&t->a[128], h[0], 1); st(&t->a[144], h[0], 0);']
V1=['((s & 255) << 8) | (((h[1] << 4) & 0xff0) | h[2])']
BO=['struct Pr { u32 a, b; }; struct Z { char x[80]; int f; }; struct Q4 { char x[80]; struct V { int v; } a[256]; }; struct R4 { char x[80]; int a[256]; };\n'+IN+TT+'void f(T* t, Cb* c, u8* h, u32 s, u32 o) { %s %s %s }'%(z,r%(a,b),w) for z in Z for w in WR[:3] for a in V1 for b in V2 for r in OR]
C('00b40f7c','P1TP2CbPhjj',*BO)
if __name__=='__main__': main()
