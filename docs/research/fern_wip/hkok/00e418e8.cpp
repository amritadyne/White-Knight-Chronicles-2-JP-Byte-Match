extern "C" void stub_any();
#include "wkc2.h"
template <class T> struct Ar { T* d; int n; int cap; T& operator[](int i) { return d[i]; } };
struct O { int z[3]; int id; };
struct Q { int z[8]; u16 a, s; u32 f0 : 12, f1 : 2, f2 : 18; };
struct R { char z[520]; O** d; u16 n; };
struct Mm { u32 f_0; };
extern __thread Mm tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
extern "C" void fn_00c86620(void*, int);
template <class T> struct Hk { T* d; int n; int cap; T& operator[](int i) { return d[i]; } void push(T x) { if (n == (cap & 0x3fffffff)) fn_00c86620(this, sizeof(T)); int k = n; d[k] = x; n = k + 1; } };
extern "C" { void fn_00c91ca4(void*); void fn_00e70550(void*, void*); }
struct T { char z[32]; Q* q; char y[28]; Hk<Q*> l; };
extern "C" void fn_00e418e8(T* t, R* r, Hk<O*>* o) { for (int i = 0; i < r->n; i++) { O* e = r->d[i]; if (e->id == (int)t->q) { o->push(e); fn_00c91ca4(e); fn_00e70550(t->q, e); t->q->f1 = 1; Q* q = t->q; if (q->s == 0xffff) { Hk<Q*>& l = t->l; q->s = l.n; l.push(q); } } } }
// as .fn_00e418e8 00e418e8
