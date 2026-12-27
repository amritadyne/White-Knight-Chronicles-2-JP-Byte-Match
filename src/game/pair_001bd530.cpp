#include "wkc2.h"
#include "wkc2_vmath.h"
extern "C" int fn_0003f9e4(void*);
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
struct C { u8 r, g, b, a; }; struct I { char p[48]; C c; char q[4]; }; struct F4 { u32 f[4]; }; struct T { char p[12]; F4 c[7]; }; struct G { char p[24]; T* t; I* e; }; extern "C" G g_014dbe98;
struct V { union { vf4 v; float f[4]; F4 w; }; V() {} V(float r, float g, float b, float a) { v = (vf4){0.0f, 0.0f, 0.0f, 0.0f}; f[0] = r; f[1] = g; f[2] = b; f[3] = a; } };
inline void put(F4* d, const F4& s) { *(F4*)(u32)d = s; }
inline void cv(F4* d, const C* c) { float r = c->r, g = c->g, b = c->b; V v(r / 255.0f, g / 255.0f, b / 255.0f, 1.0f); put(d, v.w); }
extern "C" int fn_001bd530(void* a) { int r = 0; if (g_014dbe98.e) { int i = fn_0003f9e4(a); cv((F4*)((char*)g_014dbe98.t + 60), &g_014dbe98.e[i].c); r = 1; } return r; }
