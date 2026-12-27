#include "wkc2_ref.h"

struct RefI2_00be1e84 { int k; char** a; };
struct Rk_00be1e84 : Ref<1> { Rk_00be1e84(RefBlock<1>* q) { p = q; if (p) p->addref(); } };
static inline char* dat(RefBlock<1>* p) { RefI2_00be1e84* i = (RefI2_00be1e84*)p->e; return *i->a + i->k; }
extern int S_f[];
extern "C" { RefBlock<1>* fn_00be1e34(void*, u32); void fn_00bc4b40(void*, void*, u32); void fn_010566f4(void*, u32, int, void*, int); }
extern "C" Rk_00be1e84 fn_00be1e84(void* a, void* b, u32 n) { Rk_00be1e84 r(fn_00be1e34(a, n)); char* d = dat(r.p); fn_00bc4b40(d, b, (n + 15) & ~15); fn_010566f4(d, n, 16, S_f, 160); return r; }
// as .fn_00be1e84 00be1e84
