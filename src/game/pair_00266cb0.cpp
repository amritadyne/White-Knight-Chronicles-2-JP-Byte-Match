#include "wkc2.h"
struct E { u16 k; char p[134]; };
extern "C" E* fn_00266cb0(E* e, u32* n, u32 max, u16 k, u8* f) { u32 c = *n; *f = 0; E* p = e; for (u32 i = 0; i < c; i++, p++) if (p->k == k) { *f = 1; return p; } if (c >= max) return 0; *n = c + 1; return p; }
