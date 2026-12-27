#include "wkc2.h"
#include "wkc2.h"
struct SV { int t, v; }; struct U { char z[156]; float f; }; struct T { U* u; }; struct G { int z; void* a; }; extern "C" { extern G* g_014fae3c; u32 fn_00bcd280(SV*); T* fn_00bc9320(void*, u32); void fn_00bcd2c0(SV*, float); }
extern "C" int fn_00995980(SV* v) { u32 k = fn_00bcd280(v); T* t = fn_00bc9320(g_014fae3c->a, k); float f = 0.0f; if (t && t->u) f = t->u->f; fn_00bcd2c0(v + 1, f); return 1; }
