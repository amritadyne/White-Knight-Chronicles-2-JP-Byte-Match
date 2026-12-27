#include "wkc2.h"
static inline u32 wrap(u32 k) { return k > 0x2fffffe ? 0x2000000 : k < 0x2000000 ? 0x2000000 : k; } struct E { int z[3]; u32 k; int y; }; struct S { int z; u32 k; int y[3]; E* e; };
extern "C" u32 fn_0099469c(S* s) { u32 k = s->k; again: k = wrap(k + 16); E* e = s->e; for (int i = 0; i < 128; i++, e++) if (e->k == k) goto again; s->k = k; return k; }
