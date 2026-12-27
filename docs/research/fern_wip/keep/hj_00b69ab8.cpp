#include "wkc2.h"
#include <altivec.h>
typedef vector float V4;
struct M44 { V4 a, b, c, d; M44& operator=(const M44& o) { V4 x = o.a, y = o.b, z = o.c, w = o.d; a = x; b = y; c = z; d = w; return *this; } };
struct Nn { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void upd(); }; struct Tt { char z[96]; M44 a, b; u32 c, n; Nn** d; };
void f(Tt* t) { t->b = t->a; for (Nn** e = t->d, **n = t->d + t->n; e != n; e++) (*e)->upd(); }
// as ._Z1fP2Tt 00b69ab8
