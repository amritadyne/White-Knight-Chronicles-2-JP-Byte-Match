#include "wkc2.h"
extern "C" { bool fn_0037a360(void*); struct E { int a, b; u32 c; }; struct S { char p[48]; void* d; int z; int n; E* e; };
extern "C" E* fn_004813dc(S* s, u32 k, u32 m) { if (!s->e) return 0; if (!s->n) return 0; if (!s->d) return 0; if (!fn_0037a360(s->d)) return 0; E* e = s->e; u32 v = k & m; if (v == 0) return 0; for (u32 i = 0; i < s->n; i++) { if ((m & e->c) == v) return e; e++; } return 0; } }
