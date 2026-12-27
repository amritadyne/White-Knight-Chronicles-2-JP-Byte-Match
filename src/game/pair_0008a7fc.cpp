#include "wkc2.h"
struct E { u32 a, b, c; u64 key() const { return ((u64)a << 32) | b; } }; struct S { char p[40]; E* e; int z; int hi; };
extern "C" E* fn_0008a7fc(S* s, u32 a, u32 b) { u64 k = ((u64)a << 32) | b; if (!s->e) return 0; int lo = 0, hi = s->hi; while (hi >= lo) { int m = (lo + hi) >> 1; E* e = &s->e[m]; u64 v = ((u64)e->a << 32) | e->b; if (k < v) hi = m - 1; else if (k > v) lo = m + 1; else return e; } return 0; }
