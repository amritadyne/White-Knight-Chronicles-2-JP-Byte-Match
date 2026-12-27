#include "wkc2.h"
#include "wkc2.h"
typedef u8 (*F)(void*); struct T9 { u8 k; F f; }; extern T9 g_01430a74[]; struct D { char z[8]; u8 k; }; struct E { E() {} D* d; };
extern "C" int fn_009aaedc(void*, E* e) { if (e != 0) { __typeof__(e->d) x_1 = e->d; __typeof__(x_1) x_0 = e->d; D* d = x_0; if (d) { for (T9* t = g_01430a74; t->k; t++) if (t->k == d->k) return t->f(e); }} return 0; }
