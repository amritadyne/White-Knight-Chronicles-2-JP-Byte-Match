#include "wkc2.h"
struct S1 { char p[36]; void* a36; char q[36]; void* a76; char r[180]; void* a260; }; struct S0 { u32 z[2]; S1* s; }; struct G { char p[60]; char* a60; char r[44]; S0* o; S1* get() { return o ? o->s : 0; } }; extern "C" extern G* g_003b4204_0; struct E { char p[51]; u8 n; }; extern "C" E* fn_004675b0(void*, u32);
extern "C" {
extern "C" u32 fn_003b4204(void* s, u32* t, int n) { if (!t || !n) return 0; S1* b = g_003b4204_0->get(); if (!b) return 0; void* m = b->a76; if (!m) return 0; u32 c = 0; for (int i = 0; n != i; i++) { if (!t[i]) continue; E* e = fn_004675b0(m, t[i]); if (e) c += e->n; } return c; }
}
