#include "wkc2_ref.h"

typedef volatile int __attribute__((may_alias)) vai;
struct RefI2_00be1b28 { int k; char** a; };
struct Rk_00be1b28 : Ref<1> { Rk_00be1b28(RefBlock<1>* q) { p = q; if (p) { vai* n = (vai*)&p->n; ++*n; *n; } } };
static inline char* dat(Rk_00be1b28& r) { RefI2_00be1b28* i = (RefI2_00be1b28*)r.p->e; return *i->a + i->k; }
extern int S_f[];
extern "C" { RefBlock<1>* fn_00be1ad8(void*, u32); void fn_00bc4b40(void*, void*, u32); void fn_010566f4(void*, u32, int, void*, int); }
extern "C" Rk_00be1b28 fn_00be1b28(void* a, void* b, u32 n) { Rk_00be1b28 r(fn_00be1ad8(a, n)); char* d = dat(r); fn_00bc4b40(d, b, (n + 15) & ~15); fn_010566f4(d, n, 16, S_f, 176); return r; }
// as .fn_00be1b28 00be1b28
