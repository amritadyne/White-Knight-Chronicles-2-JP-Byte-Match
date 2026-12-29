#include "wkc2.h"
struct P { char p[172]; u32 k172, k176, k180; }; struct E { u32 k0; };
extern "C" int fn_0097217c(void*, P* p, E* e, u8 k) { if (!p || !e) return 0; u32 f = e->k0; u32 v = ((f >> 1) & 1) << 4; if (f & 512) v |= 32; else v &= ~32; if (f & 1024) v |= 64; else v &= ~64; if (f & 128) v |= 8; else v &= ~8; if (f & 256) v |= 4; else v &= ~4; u32 w; if (f & 0x20) { if (k == 0) w = 2; else if (k == 1) w = 512; else w = 0; } else w = 0; int y = f & 0x800 ? 2 : 0; if (f & 0x1000) y |= 4; p->k180 |= y; p->k176 |= w; p->k172 |= v; return 1; }
