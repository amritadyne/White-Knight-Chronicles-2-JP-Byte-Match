#include "wkc2.h"
struct R_00b3f180 { u32 b, x4, e, w, x16; u32* rp; u32 x24, rc, busy, sz; };
static inline u32 ta(R_00b3f180* r, u32 b, u32 e, u32 w, u32 rd, u32 n) { if (e - w > n) { if (w >= rd || rd - w > n) return w; } else if (w < rd) { if (rd - w > n) return w; } else if (rd - b > n) { r->w = b; return b; } return 0; }
void* f_00b3f180(R_00b3f180* r, u32 n) { if (r->busy) __asm__ volatile ("tw 31,1,1"); u32 w = r->w, e = r->e; u32* q = r->rp; u32 b = r->b, rd = r->rc; u32 p; for (int i = 0; i < 2; i++) { p = ta(r, b, e, w, rd, n); if (p) { r->busy = 1; r->sz = n; return (void*)p; } rd = *q; r->rc = rd; } return 0; }
// as ._Z10f_00b3f180P10R_00b3f180j 00b3f180
