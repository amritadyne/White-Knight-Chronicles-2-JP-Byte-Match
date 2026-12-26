extern "C" void stub_any();
#include "wkc2.h"
struct T_00ae4488 { s8 z; char* b; u32 n; };
extern "C" void fn_00ae5244(void*, const void*, u32);
u32 f_00ae4488(T_00ae4488* t, void* d, s8 o, u32 n) { u32 q97 = t->n; const char* p = o + t->b; if (t->n <= o) return 0; if (o + n > q97) n = t->n - o; fn_00ae5244(d, p, n); return n; }
// as ._Z10f_00ae4488P10T_00ae4488Pvaj 00ae4488
