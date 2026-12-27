extern "C" void stub_any();
#include "wkc2.h"
extern "C" void stub_any();
extern "C" { int fn_00bce050(void*, void*, u32*); void* fn_00bcdfc0(void*, u32); void* fn_00bcdfd0(void*, void*); int fn_00bcdfe0(void*, void*); int fn_00bce000(void*, void*); const char* fn_00bcdff0(void*, void*); u32 fn_00bce060(void*, void*); }
static inline u32 al(u32 x) { return (x + 15) & ~15; }
u32 f_00b5d4d8(void* o) { u32 a, n; fn_00bce050(o, &a, &n); u32 w = n; u32 k = 0; for (void* p = fn_00bcdfc0(o, 4109); p; p = fn_00bcdfd0(o, p)) { if (fn_00bcdfe0(o, p) == 0) continue; if (fn_00bce000(o, p) != 4102) continue; const char* s = fn_00bcdff0(o, p); if (!s) continue; if (*s != 67) continue; u32 r = fn_00bce060(o, p); u32 q = r / 3; int m = r - q * 3; k += q + (m != 0); } return al(al(w) + al(k * 8 + 28)); }
// as ._Z10f_00b5d4d8Pv 00b5d4d8
