#include "wkc2.h"
struct AG { u32 a, b; }; struct QQ { u32 b; u32* p; void* at() { return (void*)(*p + b); } }; struct AA { u32 a; QQ q; };
extern "C" { int fn_00041b4c(AG*); float fn_00041b94(AG*); const char* fn_00041bd0(AG*); u32 fn_00bc37b0(const char*); u32 fn_00bc4e30(void*, u32); u32 fn_00bc4e40(void*); }
struct RH { int k0; bool ok() const { return k0 != 0; } void* bs() { return k0 ? ((AA*)k0)->q.at() : 0; } };
struct W { char p[46]; u16 k46; u16 k48; char q[9162]; RH k9212; }; struct GG { char p[60]; W* k60; }; struct TG { GG* g; }; extern TG g_014dc254;
extern "C" int fn_001e529c(AG* a, int n) { if (n <= 0) return 1; W* w = g_014dc254.g->k60; RH* r = &w->k9212; if (!r->ok()) return 1; u32 h = fn_00bc37b0(fn_00041bd0(a)); void* b = r->bs(); u16 k = fn_00bc4e30(b, h); w->k48 = k; if (k >= fn_00bc4e40(b)) w->k48 = 0; if (n == 1) return 0; if (fn_00041b4c(a + 1)) w->k46 |= 16; else w->k46 &= ~16; return 0; }
