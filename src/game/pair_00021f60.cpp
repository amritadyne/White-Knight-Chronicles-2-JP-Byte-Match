#include "wkc2.h"
#include "wkc2.h"
struct E { E() {} int z[2]; int k; char z1[60]; u32 h; }; struct S { char z[276]; struct { int on; int z1[2]; int id; int kk; char z2[48]; u32 h; } e[64]; long n; };
extern char g_011aff30[]; extern "C" { u32 fn_000769b4(void*, const char*, int, int, int, int); void fn_00035ad4(u32); }
extern "C" void fn_00021f60(S* s, const char* n) { __typeof__(fn_000769b4(g_011aff30, n, 0, -1, 0, 0)) x_0 = fn_000769b4(g_011aff30, n, 0, -1, 0, 0); u32 h = x_0; for (int i = 0; i != 64; i++) { __typeof__(s->e[i].on) x_1 = s->e[i].on; if (x_1 && s->e[i].h == h) { int k = s->e[i].kk; fn_00035ad4(s->e[i].id); s->e[i].on = 0; s->e[i].id = -1; s->e[i].kk = -1; if (-1 != k) s->n--; break;}}}
