#include "wkc2.h"
struct R_00b3fa38 { u32 b, x4, e, w, x16; u32* rp; u32 x24, rc, busy, sz; };
static inline u32 ta(R_00b3fa38* r, u32 b, u32 e, u32 w, u32 rd, u32 n) { if (e - w > n) { if (w >= rd || rd - w > n) return w; } else if (w < rd) { if (rd - w > n) return w; } else if (rd - b > n) { r->w = b; return b; } return 0; }
static inline void* al(R_00b3fa38* r, u32 n) { if (r->busy) __asm__ volatile ("tw 31,1,1"); u32 w = r->w, e = r->e; u32* q = r->rp; u32 b = r->b, rd = r->rc; u32 p; for (int i = 0; i < 2; i++) { p = ta(r, b, e, w, rd, n); if (p) { r->busy = 1; r->sz = n; return (void*)p; } rd = *q; r->rc = rd; } return 0; }
static inline int us(int t) { register int r3 __asm__("3") = t; register int r11 __asm__("11") = 141; __asm__ volatile ("sc" : "+r"(r3), "+r"(r11) : : "r0", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r12", "ctr", "xer", "cr0", "cr1", "cr5", "cr6", "cr7", "memory"); return r3; }
static inline void* as(R_00b3fa38* r, u32 n, int t) { if (n * 2 >= r->e - r->b) __asm__ volatile ("tw 31,1,1"); void* p; while (!(p = al(r, n))) us(t); return p; }
struct Jq_00b3fa38 { R_00b3fa38* r; u32 n; u32 c[2]; };
extern "C" int fn_00bcdf90(void*, void*, u32, u32);
void f_00b3fa38(Jq_00b3fa38* q) { void* p = as(q->r, q->n, 50); fn_00bcdf90((void*)&q->c, p, q->n, 0); }
// as ._Z10f_00b3fa38P11Jq_00b3fa38 00b3fa38
