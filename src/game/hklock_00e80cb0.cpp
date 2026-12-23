extern "C" void stub_any();
#include "wkc2.h"
template <class T_00e80cb0> struct Ar_00e80cb0 { T_00e80cb0* d; int n; int cap; T_00e80cb0& operator[](int i) { return d[i]; } };
struct S_00e80cb0;
typedef void (*F)(S_00e80cb0*, void*, float, float, struct Cx_00e80cb0*);
struct R_00e80cb0 { int x; F f; int z[14]; };
struct Tb_00e80cb0 { char z[5840]; R_00e80cb0 r[256]; };
struct Cx_00e80cb0 { Tb_00e80cb0* t; };
struct S_00e80cb0 { u32 k : 8; u32 b : 8; int z[5]; float v; int y; char a[16]; char c[16]; };
extern "C" void fn_00e80cb0(S_00e80cb0* s, float a, float b, Cx_00e80cb0* c) { char* q = (char*)s; switch ((int)s->k) { case 2: case 6: case 10: case 14: { F f = c->t->r[s->b].f; if (f) f(s, q + 32, a, b, c); break; } case 4: case 12: { if (s->v == a) *(float*)(q + 24) = b; else s->v = 3.40282e+38f; F f = c->t->r[s->b].f; if (f) f(s, q + 48, a, b, c); break; } } }
// as .fn_00e80cb0 00e80cb0
