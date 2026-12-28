// Copies a table into a new shared block and sorts it.
#include "wkc2.h"
#include "wkc2_ref.h"
typedef volatile int __attribute__((may_alias)) vai;
struct RefI2_00be2538 { int k; char** a; };
struct Rk_00be2538 { RefBlock<1>* p; void set(RefBlock<1>* q) { p = q; if (p) { vai* n = (vai*)&p->n; ++*n; *n; } } Rk_00be2538(RefBlock<1>* q) { set(q); } void fr() { if (p) { if (p->release() == 0) delete p; p = 0; } } ~Rk_00be2538() { fr(); } };
static inline char* dab(RefBlock<1>* b) { RefI2_00be2538* i = (RefI2_00be2538*)b->e; return *i->a + i->k; }
static inline char* dak(const Rk_00be2538& r) { return dab(r.p); }
extern "C" { RefBlock<1>* fn_00be24e8(void*, u32); void fn_00bc4b40(void*, const void*, u32); void fn_010566f4(void*, u32, int, const void*, int); extern const char g_011c44c8[]; }
extern "C" Rk_00be2538 fn_00be2538(void* h, const void* s, u32 n) { RefBlock<1>* b; Rk_00be2538 r(b = fn_00be24e8(h, n)); char* q = dab(b); fn_00bc4b40(q, s, (n + 15) & ~15); fn_010566f4(q, n, 16, g_011c44c8, 96); return r; }
