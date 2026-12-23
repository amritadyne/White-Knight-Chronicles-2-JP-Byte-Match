#include "wkc2_ref.h"

struct RefI2 { int k; char** a; };
struct Rk : Ref<2> { Rk(RefBlock<2>* q) { p = q; if (p) p->addref(); } };
static inline char* dat(RefBlock<2>* p) { RefI2* i = (RefI2*)p->e; return *i->a + i->k; }
extern "C" { RefBlock<2>* fn_00be0b54(void*, u32); void fn_00bc4b40(void*, void*, u32); void fn_010566b4(void*, u32); }
extern "C" Rk fn_00be0ba4(void* a, void* b, u32 n) { Rk r(fn_00be0b54(a, n)); char* d = dat(r.p); fn_00bc4b40(d, b, (n + 15) & ~15); fn_010566b4(d, n); return r; }
// as .fn_00be0ba4 00be0ba4
