#include "wkc2.h"
struct R_00b3f87c { u32 b, x4, e, w; int x16; u32* rp; u32 x24, rc, busy, sz; };
static inline u32 ta(R_00b3f87c* r, u32 b, u32 e, u32 w, u32 rd, u32 n) { if (e - w > n) { if (w >= rd || rd - w > n) return w; } else if (w < rd) { if (rd - w > n) return w; } else if (rd - b > n) { r->w = b; return b; } return 0; }
static inline void* al(R_00b3f87c* r, u32 n) { if (r->busy) __asm__ volatile ("tw 31,1,1"); u32 w = r->w, e = r->e; u32* q = r->rp; u32 b = r->b, rd = r->rc; u32 p; for (int i = 0; i < 2; i++) { p = ta(r, b, e, w, rd, n); if (p) { r->busy = 1; r->sz = n; return (void*)p; } rd = *q; r->rc = rd; } return 0; }
static inline void us(int t) { register u64 r3 __asm__("3") = (u32)t; register u32 r11 __asm__("11") = 141; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); }
static inline void* as(R_00b3f87c* r, u32 n, int t) { if (n * 2 >= r->e - r->b) __asm__ volatile ("tw 31,1,1"); void* p; while (!(p = al(r, n))) us(t); return p; }
extern "C" void fn_00bc8580(void*, const void*, u32);
static inline void cm(R_00b3f87c* r, u32 n) { if (!(r->busy && r->sz >= n)) __asm__ volatile ("tw 31,1,1"); r->w += n; if (r->e == r->w) r->w = r->b;  }
struct Jq_00b3f87c { R_00b3f87c* r; u32 p; void* get(u32 n) { void* q = as(r, n, 50); R_00b3f87c* r = this->r; cm(r, n); p = (u32)q; r->busy = 0; r->sz = 0; return q; } };
void* f_00b3f87c(Jq_00b3f87c* q, u32 n) { return q->get((n + 127) & ~127u); }
// as ._Z10f_00b3f87cP11Jq_00b3f87cj 00b3f87c
