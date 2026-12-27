extern "C" void stub_any();
#include "wkc2.h"
template <class T_00e03b48> struct Ar_00e03b48 { T_00e03b48* d; int n; int cap; T_00e03b48& operator[](int i) { return d[i]; } };
struct P_00e03b48 { int z[3]; int y; };
struct D_00e03b48 { P_00e03b48* p; };
struct En_00e03b48 { int a, b; void (*f)(void*, D_00e03b48*, void*, void*); int c, d; };
struct K_00e03b48 { char z[416]; u8 t[64][32]; En_00e03b48 e[1]; };
struct KK_00e03b48 { K_00e03b48* k; };
struct WW_00e03b48 { int z[29]; KK_00e03b48* k; };
struct T_00e03b48 { int z[2]; WW_00e03b48* w; int y; P_00e03b48* p; int x[79]; Ar_00e03b48<D_00e03b48*> a; };
extern "C" void fn_00e03b48(T_00e03b48* t, void* q, KK_00e03b48* k) { if (!k) k = t->w->k; K_00e03b48* m = k->k; Ar_00e03b48<D_00e03b48*>& A = t->a; for (int i = A.n - 1; i >= 0; i--) { D_00e03b48* d = A[i]; m->e[m->t[t->p->y][d->p->y]].f(&t->p, d, k, q); } }
// as .fn_00e03b48 00e03b48
