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
static inline void* asv(volatile R* r, u32 n, int t) { return as((R*)r, n, t); }
struct Cb { u32 b, e, c, x; Cb() {} Cb(u32 p, u32 n) { fn_00bcdf90(this, p, n, 0); } u32 len() const { return c - b; } };
struct Jq { R* r; u32 n; Cb c; u32 q; }; static inline void cq(R* r, u32 n) { if (r->busy && r->sz >= n) ; else TR r->w += n; if (r->e == r->w) r->w = r->b; r->busy = 0; r->sz = 0; }
void f(Jq* q, u32 n) { if (n) fn_00bcdf70(&q->c, q->r->id, q->c.c); u32 old = q->c.c; fn_00bcdf50(&q->c, 1); u32 cur = q->c.c; if (q->c.e < cur) TR if (n) ; cq(q->r, cur - q->c.b); u32 p = (u32)as(q->r, q->n, 50); fn_00bcdf90(&q->c, p, q->n, 0); if (q->c.c != cur) { Cb t; fn_00bcdf90(&t, old, 20, 0); fn_00ae3564(&t, q->c.c - q->r->b + q->r->x4); } }
// as ._Z1fP2Jqj 00b402b8
