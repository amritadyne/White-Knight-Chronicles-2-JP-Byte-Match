extern "C" void stub_any();
#include "wkc2.h"
template <class T_00e418e8> struct Ar_00e418e8 { T_00e418e8* d; int n; int cap; T_00e418e8& operator[](int i) { return d[i]; } };
struct O_00e418e8 { int z[3]; int id; };
struct Q_00e418e8 { int z[8]; u16 a, s; u32 f0 : 12, f1 : 2, f2 : 18; };
struct R_00e418e8 { char z[520]; O_00e418e8** d; u16 n; };
struct Mm_00e418e8 { u32 f_0; };
extern __thread Mm_00e418e8 tls_00bdd1b0_0;
extern "C" { void* fn_00c8f588(u32, int, int); void fn_00c8f930(u32, void*, int, int); }
extern "C" void fn_00c86620(void*, int);
template <class T_00e418e8> struct Hk_00e418e8 { T_00e418e8* d; int n; int cap; T_00e418e8& operator[](int i) { return d[i]; } void push(T_00e418e8 x) { if (n == (cap & 0x3fffffff)) fn_00c86620(this, sizeof(T_00e418e8)); int k = n; d[k] = x; n = k + 1; } };
extern "C" { void fn_00c91ca4(void*); void fn_00e70550(void*, void*); }
struct T_00e418e8 { char z[32]; Q_00e418e8* q; char y[28]; Hk_00e418e8<Q_00e418e8*> l; };
extern "C" void fn_00e418e8(T_00e418e8* t, R_00e418e8* r, Hk_00e418e8<O_00e418e8*>* o) { for (int i = 0; i < r->n; i++) { O_00e418e8* e = r->d[i]; if (e->id == (int)t->q) { o->push(e); fn_00c91ca4(e); fn_00e70550(t->q, e); t->q->f1 = 1; Q_00e418e8* q = t->q; if (q->s == 0xffff) { Hk_00e418e8<Q_00e418e8*>& l = t->l; q->s = l.n; l.push(q); } } } }
// as .fn_00e418e8 00e418e8
