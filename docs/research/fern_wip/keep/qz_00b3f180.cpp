#include "wkc2.h"
struct R { u32 b, x4, e, w, x16; u32* rp; u32 x24, rc, busy, sz; };
static inline u32 ta(R* r, u32 b, u32 e, u32 w, u32 rd, u32 n) { if (e - w <= n) { if (w >= rd) { if (rd - b <= n) return 0; r->w = b; return b; } if (rd - w <= n) return 0; return w; } if (w < rd && rd - w <= n) return 0; return w; }
void* f(R* r, u32 n) { if (r->busy) __asm__ volatile ("tw 31,1,1"); u32 e = r->e, w = r->w, b = r->b, rd = r->rc; u32* q = r->rp; u32 p; for (int i = 0; i < 2; i++) { p = ta(r, b, e, w, rd, n); if (p) { r->busy = 1; r->sz = n; return (void*)p; } rd = *q; r->rc = rd; } return 0; }
// as ._Z1fP1Rj 00b3f180
