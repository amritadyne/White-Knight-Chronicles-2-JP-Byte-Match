#include "wkc2.h"
struct K { u32 a, b, c; };
extern "C" { K fn_0002b48c(int); int fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32); void fn_008042ec(void*); void fn_00803dc4(void*); void fn_0080e37c(void*); void fn_0080d9c0(void*); }
inline void* operator new(__SIZE_TYPE__ n, void* p) throw() { return p; }
#define NW(T, t) new (fn_0002baf8(sizeof(T), fn_0002b48c(t))) T
inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); }
inline void Fr(const K& k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }
inline void Fv(K k, void* p, u32 n) { fn_0002b8ec(k, p, n); }
#define FR(t, p, n) Fr(fn_0002b48c(t), p, n)
#define AL(t, n) fn_0002b9a0(fn_0002b48c(t), n, 0)
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }

struct N { char p[4416]; N() { fn_008042ec(this); } void init() { fn_008042ec(this); } }; struct M { char p[4464]; M() { fn_0080e37c(this); } void init() { fn_0080e37c(this); } }; struct A { int v; N* n; M* m; int z; };
extern "C" int fn_008047c8(A* a) { N* n = NW(N, 16); a->n = n; fn_00803dc4(n); a->m = NW(M, 16); fn_0080d9c0(a->m); a->z = 0; return 1; }
