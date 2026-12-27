#include "wkc2.h"
extern "C" { bool fn_0037a360(void*); struct E { u64 key; u64 v; }; struct Id { u32 a, b; };
struct S { char p[344]; void* x; int w[3]; E* e; int v; union { int y; int n; }; };
extern "C" E* fn_0047e2dc(S* a, u32 k1, u32 k2) { if (!a->x) return 0; if (!a->y) return 0; if (!a->e) return 0; if (!fn_0037a360(a->x)) return 0; int cnt = a->n; Id id = { k1, k2 }; u64 key = *(u64*)&id; int m = 0; int lo = 0; int hi = a->n - 1; while (lo <= hi) { int d = (hi - lo + 1) >> 1; m = lo + d; E& e = a->e[(u32)m]; if (e.key == key) return &e; else if (key < e.key) hi = --m; else lo = ++m; } return 0; } }
