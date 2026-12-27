#include "wkc2.h"
#include "wkc2_vmath.h"
struct Bf { u32 c[4]; }; struct P { char p[60]; int b; void* a; }; struct Q { char p[140]; int v; }; extern "C" { int fn_00bc6180(Bf*, void*); int fn_00bc60e0(Bf*); P* fn_00282d60(Bf*); Q* fn_00280248(void*, int); int fn_00bc62a0(Bf*, int); }
extern "C" { void fn_00bc3740(void*); void* fn_00bc2f30(void*, int, u32); void fn_00bc8af0(void*, const void*, int) __attribute__((nothrow)); }
extern "C" int fn_002a4fdc(void* a) { Bf b; fn_00bc6180(&b, a); P* p = fn_00282d60(&b); if (p == 0 || fn_00bc60e0(&b) <= 0) return fn_00bc62a0(&b, 0); Q* q = fn_00280248(p->a, p->b); if (!q) return fn_00bc62a0(&b, 0); return fn_00bc62a0(&b, q->v); }
