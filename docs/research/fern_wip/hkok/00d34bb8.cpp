extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct Mm { u32 f_0; };
extern __thread Mm tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
typedef __vector float vf;
extern "C" void fn_00c86700(void*, int, int);
struct V4 { vf q; } ;
template <class T> struct Hk { T* d; int n; int cap; T* ex(int k) { int o = n; int m = o + k; int c = cap & 0x3fffffff; if (m > c) { int c2 = c * 2; fn_00c86700(this, m < c2 ? c2 : m, sizeof(T)); } n = m; return d + o; } };
static inline vf mk(float x, float y, float z) { union { float f[4]; vf v; } u; u.f[0] = x; u.f[1] = y; u.f[2] = z; u.f[3] = 0; return u.v; }
struct Nd { Nd* nx; int y[3]; vf v; int a, b, c; };
struct Lt { Nd* h; int n; };
struct M { char z[208]; vf t; char y[16]; vf s; };
struct T { int z[2]; M* m; };
extern "C" void fn_00d34bb8(T* t, int w, Hk<V4>* o) { if (w == 0) { Lt& l = *(Lt*)((char*)t->m + 20); V4* p = o->ex(l.n); for (Nd* n = l.h; n; n = n->nx) { p->q = n->v; p++; } } else { M* m = t->m; Lt& l = *(Lt*)((char*)m + 20); V4* p = o->ex(l.n); for (Nd* n = l.h; n; n = n->nx) { vf q = mk((float)n->a, (float)n->b, (float)n->c); vf r = vec_add(vec_madd(q, m->s, (vf){0,0,0,0}), m->t); p->q = r; p++; } } }
// as .fn_00d34bb8 00d34bb8
