#include "wkc2_ref.h"

typedef volatile int __attribute__((may_alias)) vai;
struct RefI2_00be1670 { int k; char** a; };
struct Rk_00be1670 : Ref<1> { Rk_00be1670(RefBlock<1>* q) { p = q; if (p) { vai* n = (vai*)&p->n; ++*n; *n; } } };
static inline char* dat(Rk_00be1670& r) { RefI2_00be1670* i = (RefI2_00be1670*)r.p->e; return *i->a + i->k; }
extern "C" { RefBlock<1>* fn_00be1620(void*, u32); void fn_00bc4b40(void*, void*, u32); void fn_010566e4(void*, u32); }
extern "C" Rk_00be1670 fn_00be1670(void* a, void* b, u32 n) { Rk_00be1670 r(fn_00be1620(a, n)); char* d = dat(r); fn_00bc4b40(d, b, (n + 15) & ~15); fn_010566e4(d, n); return r; }
// as .fn_00be1670 00be1670
