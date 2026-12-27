#include "wkc2_ref.h"

typedef volatile int __attribute__((may_alias)) vai;
struct RefI2_000f1bb8 { int k; char** a; };
struct Rk_000f1bb8 : Ref<1> { Rk_000f1bb8(RefBlock<1>* q) { p = q; if (p) { vai* n = (vai*)&p->n; ++*n; *n; } } };
static inline char* dat(Rk_000f1bb8& r) { RefI2_000f1bb8* i = (RefI2_000f1bb8*)r.p->e; return *i->a + i->k; }
extern "C" { u32 fn_00bc5020(void*, u32); RefBlock<1>* fn_00be2e80(void*, u32); void fn_00bc5030(void*, u32, void*, u32); }
extern "C" Rk_000f1bb8 fn_000f1bb8(void* s, u32 n, void* h) { u32 l = fn_00bc5020(s, n); Rk_000f1bb8 r(fn_00be2e80(h, l)); fn_00bc5030(dat(r), l, s, n); return r; }
// as .fn_000f1bb8 000f1bb8
