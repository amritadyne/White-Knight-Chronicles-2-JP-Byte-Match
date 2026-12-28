#include "wkc2.h"
enum ZE1_ { ZE1__a = 0, ZE1__b = 0xffffffffu };

enum ZE0_ { ZE0__a = 0, ZE0__b = 0xffffffffu };

extern "C" struct A { u32 a, b, c, d, e, f; }; struct S { char p[32]; u32 a, b; ZE0_ c; u32 d; }; struct G { char p[4]; ZE1_ k; }; static inline void set(A* d, u32 a, u32 b, u32 c, u32 e, u32 f) { d->a = a; d->b = b; d->c = (ZE0_)(c); d->e = e; d->f = f; } extern "C" { extern G* g_014fae3c; void fn_001df750(S* s, A* d) { set(d, g_014fae3c->k, s->b, s->c, s->d, s->a); } }