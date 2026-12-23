extern "C" void stub_any();
#include "wkc2.h"
template <class T_00d34bb8> struct Ar_00d34bb8 { T_00d34bb8* d; int n; int cap; T_00d34bb8& operator[](int i) { return d[i]; } };
struct Mm_00d34bb8 { u32 f_0; };
extern __thread Mm_00d34bb8 tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
typedef __vector float vf;
extern "C" void fn_00c86700(void*, int, int);
struct V4_00d34bb8 { vf q; } ;
template <class T_00d34bb8> struct Hk_00d34bb8 { T_00d34bb8* d; int n; int cap; T_00d34bb8* ex(int k) { int o = n; int m = o + k; int c = cap & 0x3fffffff; if (m > c) { int c2 = c * 2; fn_00c86700(this, m < c2 ? c2 : m, sizeof(T_00d34bb8)); } n = m; return d + o; } };
static inline vf mk(float x, float y, float z) { union { float f[4]; vf v; } u; u.f[0] = x; u.f[1] = y; u.f[2] = z; u.f[3] = 0; return u.v; }
struct Nd_00d34bb8 { Nd_00d34bb8* nx; int y[3]; vf v; int a, b, c; };
struct Lt_00d34bb8 { Nd_00d34bb8* h; int n; };
struct M_00d34bb8 { char z[208]; vf t; char y[16]; vf s; };
struct T_00d34bb8 { int z[2]; M_00d34bb8* m; };
extern "C" void fn_00d34bb8(T_00d34bb8* t, int w, Hk_00d34bb8<V4_00d34bb8>* o) { if (w == 0) { Lt_00d34bb8& l = *(Lt_00d34bb8*)((char*)t->m + 20); V4_00d34bb8* p = o->ex(l.n); for (Nd_00d34bb8* n = l.h; n; n = n->nx) { p->q = n->v; p++; } } else { M_00d34bb8* m = t->m; Lt_00d34bb8& l = *(Lt_00d34bb8*)((char*)m + 20); V4_00d34bb8* p = o->ex(l.n); for (Nd_00d34bb8* n = l.h; n; n = n->nx) { vf q = mk((float)n->a, (float)n->b, (float)n->c); vf r = vec_add(vec_madd(q, m->s, (vf){0,0,0,0}), m->t); p->q = r; p++; } } }
// as .fn_00d34bb8 00d34bb8
