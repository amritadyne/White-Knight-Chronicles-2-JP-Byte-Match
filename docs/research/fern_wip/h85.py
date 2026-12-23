from h69 import *
W='#include "wkc2.h"\n'; E='extern "C" {\n'
T={}
for ck,(cs,ci) in {'d':('struct Col { float r, g, b, a; inline void div(float f) { r /= f; g /= f; b /= f; a /= f; } };','c.r = fn_0003fa18(v++); c.g = fn_0003fa18(v++); c.b = fn_0003fa18(v++); c.a = fn_0003fa18(v++);'),
  'a':('struct Col { float f[4]; inline void div(float x) { for (int i = 0; i < 4; i++) f[i] /= x; } };','c.f[0] = fn_0003fa18(v++); c.f[1] = fn_0003fa18(v++); c.f[2] = fn_0003fa18(v++); c.f[3] = fn_0003fa18(v++);'),
  'v':('struct Col { float r, g, b, a; inline void div(float f) { r /= f; g /= f; b /= f; a /= f; } } __attribute__((aligned(16)));','c.r = fn_0003fa18(v++); c.g = fn_0003fa18(v++); c.b = fn_0003fa18(v++); c.a = fn_0003fa18(v++);')}.items():
 for i,g in enumerate(['int n = fn_0003f9e4(v);','int n = fn_0003f9e4(v++);']):
  for j,d in enumerate(['A* a = stub_004e113c(); B* b = stub_004e11c4();']):
   for k,dv in enumerate(['c.div(255.0f);','X']):
    if dv=='X':
      ns=['c.r','c.g','c.b','c.a'] if ck!='a' else ['c.f[0]','c.f[1]','c.f[2]','c.f[3]']
      dv=' '.join(f'{q} /= 255.0f;' for q in ns)
    for m,cl in enumerate(['fn_00524730(a, &b->x, &b->x, &c, 0, 4, 0, n * S, n * S); fn_00524730(a, &b->y, &b->y, &c, 0, 4, 0, n * S, n * S);','float t = n * S; fn_00524730(a, &b->x, &b->x, &c, 0, 4, 0, t, t); fn_00524730(a, &b->y, &b->y, &c, 0, 4, 0, t, t);']):
     for o in (0,1):
      B=f'{g} {d} {dv} {cl}' if not o else f'{g} {dv} {d} {cl}'
      T[f'{ck}{i}{j}{k}{m}{o}']=W+E+'struct Val { int t, v; };\nstruct A; struct X { char c[384]; }; struct B { char p[4372]; X x; X y; };\n'+cs+'\nfloat fn_0003fa18(Val*);\nint fn_0003f9e4(Val*);\nvoid fn_00524730(A*, X*, X*, Col*, int, int, int, float, float);\nstatic __attribute__((noinline)) A* stub_004e113c() { A* r; __asm__ volatile ("" : "=r"(r)); return r; }\nstatic __attribute__((noinline)) B* stub_004e11c4() { B* r; __asm__ volatile ("" : "=r"(r)); return r; }\nint fn_004f11a4(Val* v) { Col c; '+ci+' '+B.replace('S','0.0333333f')+' return 1; }\n}\n'
sv(0x4f11a4,T,8)
