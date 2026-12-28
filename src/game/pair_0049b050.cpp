#include "wkc2.h"
enum ZE0_ { ZE0__a = 0, ZE0__b = 0xffffffffu };

extern "C" struct C2 { u32 a, b; }; struct E { int a, b; ZE0_ h; }; struct G { void* a; char p[40]; E* e; u32 on; int n; }; extern "C" { extern G* g_0049b050_0; int fn_00041b4c(C2*); const char* fn_00041bd0(C2*); u32 fn_0003f3ec(const char*, const char*); } extern "C" { int fn_0049b050(C2* s) { if (!g_0049b050_0->a || !g_0049b050_0->e || !g_0049b050_0->on) return 0; E* e = (E*)(g_0049b050_0->n * sizeof(E) + (u32)g_0049b050_0->e); int a = fn_00041b4c(s++); int b = fn_00041b4c(s++); const char* c = fn_00041bd0(s); e->a = a; e->b = b; e->h = (ZE0_)(fn_0003f3ec(c, c)); g_0049b050_0->n++; return 1; } } 
