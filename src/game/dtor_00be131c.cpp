#include "wkc2_ref.h"

typedef volatile int __attribute__((may_alias)) vai;
struct RefI2_00be131c { int k; char** a; };
struct Rk_00be131c : Ref<1> { Rk_00be131c(RefBlock<1>* q) { p = q; if (p) { vai* n = (vai*)&p->n; ++*n; *n; } } };
static inline char* dat(Rk_00be131c& r) { RefI2_00be131c* i = (RefI2_00be131c*)r.p->e; return *i->a + i->k; }
extern "C" { RefBlock<1>* fn_00be12cc(void*, u32); void fn_00bc4b40(void*, void*, u32); void fn_010566d4(void*, u32, int); }
extern "C" Rk_00be131c fn_00be131c(void* a, void* b, u32 n) { Rk_00be131c r(fn_00be12cc(a, n)); char* d = dat(r); fn_00bc4b40(d, b, (n + 15) & ~15); fn_010566d4(d, n, 0); return r; }
// as .fn_00be131c 00be131c
