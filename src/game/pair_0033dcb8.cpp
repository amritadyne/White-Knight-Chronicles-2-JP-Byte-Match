#include "wkc2.h"
struct S1 { char p[36]; void* a36; char q[36]; void* a76; char r[180]; void* a260; }; struct S0 { u32 z[2]; S1* s; }; struct G { char p[60]; char* a60; char r[44]; S0* o; S1* get() { return o ? o->s : 0; } }; extern "C" extern G* g_0033dcb8_0; struct V { u32 a, b; }; extern "C" { u32 fn_0003faac(V*); u32 fn_0003f9e4(V*); void fn_0040f334(void*, u32, u32, u32, bool, bool, bool); }
extern "C" {
extern "C" int fn_0033dcb8(V* s, int n) { void* m = g_0033dcb8_0->o->s->a260; u32 a = fn_0003faac(s++); u32 b = fn_0003faac(s++); u32 c = 0; if (n > 2) c = fn_0003f9e4(s++); bool x = true, y = true, z = false; if (n > 3) { u32 f = fn_0003f9e4(s); y = f & 1; x = f & 2; z = f & 4; } fn_0040f334(m, a, b, c, x, y, z); return 1; }
}
