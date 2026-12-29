#include "wkc2.h"
static inline bool bw_(bool x) { return x; }

enum ZE1_ { ZE1__a = 0, ZE1__b = 255 } __attribute__((packed));

enum ZE0_ { ZE0__a = 0, ZE0__b = 0xffffffffu };

struct C2 { u32 a, b; }; struct E { int a, b; ZE0_ h; ZE1_ on; }; struct G { char p[384]; u32 a; u32 z[3]; E* e; u32 n, c; }; extern "C" { extern G* g_004855cc_0; int fn_00041b4c(C2*); const char* fn_00041bd0(C2*); u32 fn_0003f3ec(const char*, const char*); }
extern "C" {
int fn_004855cc(C2* s) { if (bw_(!g_004855cc_0->a || !g_004855cc_0->e || !g_004855cc_0->n || g_004855cc_0->c >= g_004855cc_0->n)) return 0; int a = fn_00041b4c(s++); int b = fn_00041b4c(s++); const char* c = fn_00041bd0(s++); E* e = &g_004855cc_0->e[g_004855cc_0->c]; e->a = a; e->b = b; e->h = (ZE0_)(fn_0003f3ec(c, c)); e->on = (ZE1_)(0); g_004855cc_0->c++; return 1; }
}
