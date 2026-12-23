extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct P { int z[3]; int y; };
struct D { P* p; };
struct En { int a, b; void (*f)(void*, D*, void*, void*); int c, d; };
struct K { char z[416]; u8 t[64][32]; En e[1]; };
struct KK { K* k; };
struct WW { int z[29]; KK* k; };
struct T { int z[2]; WW* w; int y; P* p; int x[79]; Ar<D*> a; };
extern "C" void fn_00e03b48(T* t, void* q, KK* k) { if (!k) k = t->w->k; K* m = k->k; Ar<D*>& A = t->a; for (int i = A.n - 1; i >= 0; i--) { D* d = A[i]; m->e[m->t[t->p->y][d->p->y]].f(&t->p, d, k, q); } }
// as .fn_00e03b48 00e03b48
