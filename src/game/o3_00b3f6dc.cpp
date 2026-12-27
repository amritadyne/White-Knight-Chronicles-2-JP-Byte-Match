#include "wkc2.h"
struct R_00b3f6dc { u32 b, x4, e, w, x16; u32* rp; u32 x24, rc, busy, sz; };
static inline u32 ta(R_00b3f6dc* r, u32 b, u32 e, u32 w, u32 rd, u32 n) { if (e - w > n) { if (w >= rd || rd - w > n) return w; } else if (w < rd) { if (rd - w > n) return w; } else if (rd - b > n) { r->w = b; return b; } return 0; }
static inline void* al(R_00b3f6dc* r, u32 n) { if (r->busy) __asm__ volatile ("tw 31,1,1"); u32 w = r->w, e = r->e; u32* q = r->rp; u32 b = r->b, rd = r->rc; u32 p; for (int i = 0; i < 2; i++) { p = ta(r, b, e, w, rd, n); if (p) { r->busy = 1; r->sz = n; return (void*)p; } rd = *q; r->rc = rd; } return 0; }
static inline void us(int t) { register u64 r3 __asm__("3") = (u32)t; register u32 r11 __asm__("11") = 141; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "lr", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); }
void* f_00b3f6dc(R_00b3f6dc* r, u32 n, u32 t) { if (n * 2 >= r->e - r->b) __asm__ volatile ("tw 31,1,1"); void* p; while (!(p = al(r, n))) us(t); return p; }
// as ._Z10f_00b3f6dcP10R_00b3f6dcjj 00b3f6dc
