#include "wkc2.h"
#include "wkc2.h"
extern "C" void stub_any();
struct X_0058d900 { char p[12]; X_0058d900(void* a, u16 b) __asm__("fn_00563dcc"); X_0058d900(const X_0058d900&); ~X_0058d900() __asm__("fn_00556554"); }; struct I { char z[8]; u16 k; }; struct H { void* p; }; struct TT { char z[8]; H* h; int z1; I* i; char z2[5446]; u16 n; }; struct T { TT* t; }; struct S { char z[8]; u32 k; }; struct K { u32 k; };
extern "C" { u8 fn_0055b318(X_0058d900*); int fn_00558688(X_0058d900*); int fn_00433028(K*, int); }
extern "C" void fn_0058d900(S* s, T* t) { X_0058d900 x(t->t->h->p, t->t->i->k); if (!fn_0055b318(&x)) return; K k = { s->k }; int d = fn_00433028(&k, fn_00558688(&x)); t->t->n += d; }
