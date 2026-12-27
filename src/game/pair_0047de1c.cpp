#include "wkc2.h"
struct R { u32 k; u32 a, b; }; struct S { char p[424]; void* d; R* l; int z; u32 n; }; extern "C" bool fn_0037a360(void*);
extern "C" R* fn_0047de1c(S* s, u32 k) { if (!s->d) return 0; if (!s->n) return 0; if (!s->l) return 0; if (!fn_0037a360(s->d)) return 0; for (u32 i = 0; i < s->n; i++) if (s->l[i].k == k) return &s->l[i]; return 0; }
