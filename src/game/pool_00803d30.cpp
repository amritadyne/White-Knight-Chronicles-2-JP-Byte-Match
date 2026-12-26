#include "wkc2.h"
struct K { u32 a, b, c; };
extern "C" { K fn_0002b48c(int); void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32);  }
inline void* operator new(__SIZE_TYPE__ n, K k) throw() { return fn_0002baf8(n, k); }
inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); }
inline void Fr(const K& k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }
#define FR(t, p, n) fn_0002b8ec(fn_0002b48c(t), p, n)
#define AL(t, n) fn_0002b9a0(fn_0002b48c(t), n, 0)
#define NW(t) new (fn_0002b48c(t))
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }
struct S { char p[272]; void* v; char q[4124]; int n; char r[8]; u16 m; }; struct O { int x; S* s; }; extern O g_0150b14c; struct I { char p[24]; int t; }; extern I g_011af778;
extern "C" int fn_00803d30(int a) { g_0150b14c.s->n = fn_00041b4c(a); g_0150b14c.s->v = AL(g_011af778.t, g_0150b14c.s->n * 4); g_0150b14c.s->m = g_0150b14c.s->n; return 0; }
