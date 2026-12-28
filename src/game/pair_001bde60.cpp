#include "wkc2.h"
static char pad_001bde60[568]; extern "C" void* stub_pad_001bde60() { return pad_001bde60; } extern "C" { u32 fn_000769b4(const char*, const char*, int, int, int, int); u32 fn_00bc86f0(const char*, const char*, int, int, int, int); extern char g_001bde60_9[]; } struct E { u32 a, k; char p[40]; u32 b; float f; }; struct O { u32 a; union { u32 b; float f; }; }; struct S2 { char p[48]; E* e; u16 z, n; u32 h; };
extern "C" {
extern "C" u32 fn_001bde60(S2* s, O* o, u32 max) {  E* e = s->e; u32 n = s->n; if (n > max) n = max; for (u32 i = 0; i < n; i++) { __typeof__(e->k) he4_ = e->k; o->a = e->a; switch (he4_) { case 0: case 1: case 2: case 3: case 13: o->f = e->f; break; default: o->b = e->b; } e++; o++; } if (max > n && s->h) { static u32 k = fn_000769b4(g_001bde60_9, "\225\134\217\356", 0, -1, 0, 0); o->a = k; o->b = s->h; n++; } return n;  }
}
