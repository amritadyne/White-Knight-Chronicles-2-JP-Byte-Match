#include "wkc2.h"
extern "C" void stub_any();
struct R { u8 z[104]; u32 f0, sz; u32 f2; u16 n; u16 z2[5]; volatile u64 d[256]; };
struct DL { u64 list[6]; u16 cnt, tot, num; u16 z3; R* t; u32 e; u16 c, g; };
struct L { u64 ea; u16 h8; u16 z1[7]; u32 w24; u16 h28, h30; u32 z2[4]; DL d; u8 z4[256-120]; };
extern "C" void* fn_00bc80a0(void*, int, unsigned long);
static inline void mk(DL* d, R* t, u32 x, u32 y, u32 e, u16 h, u16 g, u32 n) { int cnt = x > y ? x - y : n + x - y; u32 i = y; u32 ea = (u32)&t->d[y]; u32 c = cnt; u32 tot = 0; u64* p = d->list; u32 num = 0; while (c) { u32 k = c <= 1 ? 1 : c & ~1; if (ea & 15) k = 1; if (i + k > n) { u32 m = n - i; k = m > 1 ? (m >> 1) * 2 : 1; } u32 sz = k * 8; u32 al = (sz + 15) & ~15; tot += al; c -= k; p[num] = ((u64)sz << 32) | ea; num++; u32 j = i + k; ea = j >= n ? (u32)t->d : ea + sz; i = j % n;  } d->t = (R*)t; d->num = cnt; d->e = e; d->cnt = num; d->tot = tot; d->c = g; d->g = h;  }
void f(R* t, L* l, u32 x, u32 y, u32 e, u16 h, u16 g) { fn_00bc80a0(l, 0, 256); l->ea = t->f0; l->h8 = (t->sz + 15) >> 4; mk(&l->d, t, x, y, e, h, g, t->n); l->h30 = l->d.tot; l->w24 = 4096; }
// as ._Z1fP1RP1Ljjjtt 00b759a4
