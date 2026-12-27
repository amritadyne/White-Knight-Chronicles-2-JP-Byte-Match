#include "wkc2.h"
struct S { char p[272]; u16 n; u32 e[64]; };
extern "C" int fn_0044993c(S* s, u32 k) { if (!k) return s->n; u16 n = s->n; if (n > 63) return n; u32* p = s->e; for (u32 i = 0; i < n; i++, p++) if (*p == k) return n; *p = k; return ++s->n; }
