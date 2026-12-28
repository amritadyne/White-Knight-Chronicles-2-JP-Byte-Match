// Copies a buffer into a new shared block.
#include "wkc2.h"
#include "wkc2_ref.h"
typedef volatile int __attribute__((may_alias)) vai;
struct RefI2_00be0fa0 { int k; char** a; };
struct Rn_00be0fa0 { RefBlock<2>* p; };
struct Rk_00be0fa0 { RefBlock<2>* p; ~Rk_00be0fa0() { if (p) { if (p->release() == 0) delete p; p = 0; } } Rk_00be0fa0(RefBlock<2>* q) { p = q; if (p) { vai* n = (vai*)&p->n; ++*n; *n; } } };
static inline char* dat(Rk_00be0fa0& r) { RefI2_00be0fa0* i = (RefI2_00be0fa0*)r.p->e; return *i->a + i->k; }
extern "C" { RefBlock<2>* fn_00be0f50(void*, u32); void fn_00bc4b40(void*, const void*, u32); void fn_010566c4(void*, u32); }
extern "C" Rk_00be0fa0 fn_00be0fa0(void* h, const void* s, u32 n) { Rk_00be0fa0 r(fn_00be0f50(h, n)); char* q = dat(r); fn_00bc4b40(q, s, (n + 15) & ~15); fn_010566c4(q, n); return r; }
