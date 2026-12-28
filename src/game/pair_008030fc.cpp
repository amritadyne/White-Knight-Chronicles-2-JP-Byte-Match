#include "wkc2.h"
struct S1b { char p[256]; void* m; }; struct S0b { u32 z[2]; S1b* s; }; struct Gb { char p[108]; S0b* o; char q[20]; void* t; }; struct S { char p[4328]; int on; char q[44]; u32 k; char r[2]; char n[1]; }; extern "C" { extern Gb* g_008030fc_0; extern const char* g_008030fc_1; extern const char* g_008030fc_2; u32 fn_00036144(const char*, u32); bool fn_0041dc58(void*); void fn_00128df8(void*, const char**); void fn_00bc31f0(char*, const char*); } inline void* gm() { S0b* a = g_008030fc_0->o; if (!a) return 0; S1b* b = a->s; if (!b) return 0; return b->m; } inline u32 mk(const char* s, int n = -1) { return fn_00036144(s, n); }
extern "C" {
extern "C" int fn_008030fc(S* s) { if (!s->on) { const char* t = g_008030fc_1; void* m = gm(); if (m && fn_0041dc58(m)) t = g_008030fc_2; s->k = mk(t); s->on = 1; } const char* v = 0; fn_00128df8(g_008030fc_0->t, &v); if (v) fn_00bc31f0(s->n, v); return 0; }
}
