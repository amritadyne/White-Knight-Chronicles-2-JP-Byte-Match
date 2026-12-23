#include "wkc2_ref.h"

typedef volatile int __attribute__((may_alias)) vai;
struct RefI2_000f18f4 { int k; char** a; };
struct Rk_000f18f4 : Ref<1> { Rk_000f18f4(RefBlock<1>* q) { p = q; if (p) { vai* n = (vai*)&p->n; ++*n; *n; } } };
static inline char* dat(Rk_000f18f4& r) { RefI2_000f18f4* i = (RefI2_000f18f4*)r.p->e; return *i->a + i->k; }
extern "C" { u32 fn_00bc5000(void*, u32); RefBlock<1>* fn_00be2c84(void*, u32); void fn_00bc5010(void*, u32, void*, u32); }
extern "C" Rk_000f18f4 fn_000f18f4(void* s, u32 n, void* h) { u32 l = fn_00bc5000(s, n); Rk_000f18f4 r(fn_00be2c84(h, l)); fn_00bc5010(dat(r), l, s, n); return r; }
// as .fn_000f18f4 000f18f4
