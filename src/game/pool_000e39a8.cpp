#include "wkc2.h"
struct K { u32 a, b, c; K(int); };
extern "C" { void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32); int fn_000e96b0(int); }
inline void* operator new(__SIZE_TYPE__ n, void* p) throw() { return p; }
template<class T> inline T* Nw(int t) { void* p = fn_0002baf8(sizeof(T), K(t)); return new (p) T; }
#define NW(T, t) Nw<T>(t)
inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); }
inline void Fr(const K& k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }
inline void Fv(K k, void* p, u32 n) { fn_0002b8ec(k, p, n); }
#define FR(t, p, n) fn_0002b8ec(K(t), p, n)
#define AL(t, n) fn_0002b9a0(K(t), n, 0)
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }
L(void, stub_000e3850, void*) L(void, stub_000e3428, void*)
struct N { char p[1824]; N() { stub_000e3850(this); } void init() { stub_000e3850(this); } }; struct A { N* n; };
extern "C" void fn_000e39a8(A* a) { N* n = NW(N, fn_000e96b0(0)); a->n = n; stub_000e3428(n); }
