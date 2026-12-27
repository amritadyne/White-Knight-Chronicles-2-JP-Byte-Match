#include "wkc2.h"
struct R { u32 b, x4, e, w; int x16; u32* rp; u8 x24[3], id; u32 rc, busy, sz; };
static inline u32 ta(R* r, u32 b, u32 e, u32 w, u32 rd, u32 n) { if (e - w > n) { if (w >= rd || rd - w > n) return w; } else if (w < rd) { if (rd - w > n) return w; } else if (rd - b > n) { r->w = b; return b; } return 0; }
static inline void* al(R* r, u32 n) { if (r->busy) __asm__ volatile ("tw 31,1,1"); u32 w = r->w, e = r->e; u32* q = r->rp; u32 b = r->b, rd = r->rc; u32 p; for (int i = 0; i < 2; i++) { p = ta(r, b, e, w, rd, n); if (p) { r->busy = 1; r->sz = n; return (void*)p; } rd = *q; r->rc = rd; } return 0; }
static inline int us(int t) { register int r3 __asm__("3") = t; register int r11 __asm__("11") = 141; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return r3; }
static inline void* as(R* r, u32 n, int t) { if (n * 2 >= r->e - r->b) __asm__ volatile ("tw 31,1,1"); void* p; while (!(p = al(r, n))) us(t); return p; }
extern "C" void fn_00bc8580(void*, const void*, u32);
static inline void cm(R* r, u32 n) { if (!(r->busy && r->sz >= n)) __asm__ volatile ("tw 31,1,1"); r->w += n; if (r->e == r->w) r->w = r->b; r->busy = 0; r->sz = 0; }
extern "C" { int fn_00bcdf90(void*, u32, u32, u32); void fn_00ae3564(void*, u32); void fn_00bcdf50(void*, u32); void fn_00bcdf70(void*, u32, u32); }
#define TR __asm__ volatile ("tw 31,1,1");
struct Cb { u32 b, e, c, x; Cb() {} Cb(u32 p, u32 n) { fn_00bcdf90(this, p, n, 0); } u32 len() const { return c - b; } };
static inline u32 m0() { u32 buf[32]; Cb c; fn_00bcdf90(&c, (u32)buf, 128, 0); fn_00ae3564(&c, 0); return c.c - c.b; }
static inline u32 m1() { u32 buf[32]; Cb c; fn_00bcdf90(&c, (u32)buf, 128, 0); fn_00bcdf50(&c, 1); return c.c - c.b; }
static inline void msz() { u32 a = m0(); u32 b = m1(); if (a != 4) TR if (b != 4) TR if (a != b) TR  }
struct Jq { R* r; u32 n; Cb c; u32 q; Jq() {} Jq(R* a, u32 b) : r(a), n(b), c(0, 0) { st(); en(); } void st() { u32 p = (u32)as(r, n, 50); fn_00bcdf90(&c, p, n, 0); } void en() { fn_00bcdf70(&c, r->id, q = c.c); } };
struct Jx : Jq { void in(R* r, u32 n) { Jq* q = this; volatile Jq* t = (volatile Jq*)q; msz(); Cb* c = &((Jq*)t)->c; q->r = r; q->n = n; fn_00bcdf90(c, 0, 0, 0); u32 p = (u32)as(q->r, q->n, 50); fn_00bcdf90(c, p, q->n, 0); u32 k = q->c.c; q->q = k; fn_00bcdf70(c, q->r->id, k); } };
void f(Jx* q, R* r, u32 n) { q->in(r, n); }
// as ._Z1fP2JxP1Rj 00b40030
