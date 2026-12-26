#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
extern "C" { int fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32);  }
inline void* operator new(__SIZE_TYPE__ n, const K& k) throw() { return fn_0002baf8(n, k); }
#define NW(T, t) new (K(t)) T
inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); }
inline void Fr(const K& k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }
inline void Fv(K k, void* p, u32 n) { fn_0002b8ec(k, p, n); }
#define FR(t, p, n) fn_0002b8ec(K(t), p, n)
#define AL(t, n) fn_0002b9a0(K(t), n, 0)
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }
struct A { char p[1248]; void* a; void* b; };
extern "C" void fn_0066657c(A* a) { if (a->a) { FR(28, a->a, 0); a->a = 0; } if (a->b) { FR(28, a->b, 0); a->b = 0; } }
