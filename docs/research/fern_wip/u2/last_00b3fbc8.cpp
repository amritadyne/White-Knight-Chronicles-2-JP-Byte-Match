#include "wkc2.h"
struct R { u32 b, x4, e, w; int x16; u32* rp; u32 x24, rc, busy, sz; void* off(void* p) const { return (void*)((u32)p - b + x4); } };
static inline u32 ta(R* r, u32 b, u32 e, u32 w, u32 rd, u32 n) { if (e - w > n) { if (w >= rd || rd - w > n) return w; } else if (w < rd) { if (rd - w > n) return w; } else if (rd - b > n) { r->w = b; return b; } return 0; }
static inline void* al(R* r, u32 n) { if (r->busy) __asm__ volatile ("tw 31,1,1"); u32 w = r->w, e = r->e; u32* q = r->rp; u32 b = r->b, rd = r->rc; u32 p; for (int i = 0; i < 2; i++) { p = ta(r, b, e, w, rd, n); if (p) { r->busy = 1; r->sz = n; return (void*)p; } rd = *q; r->rc = rd; } return 0; }
static inline int us(int t) { register int r3 __asm__("3") = t; register int r11 __asm__("11") = 141; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return r3; }
static inline void* as(R* r, u32 n, int t) { if (n * 2 >= r->e - r->b) __asm__ volatile ("tw 31,1,1"); void* p; while (!(p = al(r, n))) us(t); return p; }
extern "C" void fn_00bc8580(void*, const void*, u32);
static inline void cm(R* r, u32 n) { if (!(r->busy && r->sz >= n)) __asm__ volatile ("tw 31,1,1"); r->w += n; if (r->e == r->w) r->w = r->b; }
static inline void cm(R* r, u32 n, void* q, u32* p) { if (!(r->busy && r->sz >= n)) __asm__ volatile ("tw 31,1,1"); r->w += n; if (r->e == r->w) r->w = r->b; *p = (u32)q; r->busy = 0; r->sz = 0; }
static inline void* cm2(R* r, u32 n, void* q) { if (!(r->busy && r->sz >= n)) __asm__ volatile ("tw 31,1,1"); r->w += n; if (r->e == r->w) r->w = r->b; r->busy = 0; r->sz = 0; return q; }
struct Jq { R* r; u32 p; void* get(u32 n) { void* q = as(r, n, 50); cm(r, n, q, &p); return q; } void* off(void* p) const { return r->off(p); } };
struct Ow { u32 z[3]; Jq* q; };
void* f(Ow* o, void* s, u32 n) { void* p = o->q->get((n + 639) & ~127u); fn_00bc8580(p, s, n); R* r = o->q->r; return (void*)((u32)p - r->b + r->x4); }
// as ._Z1fP2OwPvj 00b3fbc8
