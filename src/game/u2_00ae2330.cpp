extern "C" void stub_any();
#include "wkc2.h"
#define likely(x) __builtin_expect(!!(x), 1)
#define unlikely(x) __builtin_expect(!!(x), 0)
extern char VT[] __asm__("lbl_01366078");
struct Q_00ae2330 { u32 m, v, c, t, e, n, b, f; }; struct H_00ae2330 { u32 m, v, c, t, e, n, b, f; u64 x, y; };
struct T_00ae2330 { u32 vt; u32 z; H_00ae2330 h; u8 k; bool g; };
void f_00ae2330(T_00ae2330* t, const H_00ae2330* p) { t->vt = (u32)VT; t->h.m = p->m; t->h.v = p->v; t->h.c = p->c; t->h.t = p->t; t->h.e = p->e; t->h.n = p->n; t->h.b = p->b; t->h.f = p->f; if ((t->h.v >> 16) > 2) { t->h.x = p->x; t->h.y = p->y; } else { if (t->h.t > 32) t->h.t -= 32; else t->h.t = 0; t->h.x = 32; t->h.y = t->h.t; } if (unlikely(t->h.b <= 256)) t->k = 1; else if (likely(t->h.b <= 65536)) t->k = 2; else if (likely(t->h.b <= 0x1000000)) t->k = 3; else t->k = 4; t->g = (t->h.f & 4) != 0; }
// as ._Z10f_00ae2330P10T_00ae2330PK10H_00ae2330 00ae2330
