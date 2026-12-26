#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
extern "C" { void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32);  }
inline void* operator new(__SIZE_TYPE__ n, void* p) throw() { return p; }
#define NW(T, t) new (fn_0002baf8(sizeof(T), K(t))) T
template<class T> inline T* Ar(int t, u32 n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
template<class T> inline T* As(const K& k, u32 n) { return (T*)fn_0002b9a0(k, n * sizeof(T), 0); }
template<class T> inline T* At(const int& t, const u32& n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); }
inline void Fr(const K& k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }
inline void Fv(K k, void* p, u32 n) { fn_0002b8ec(k, p, n); }
#define FR(t, p, n) fn_0002b8ec(K(t), p, n)
#define AL(t, n) fn_0002b9a0(K(t), n, 0)
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }
struct E { char p[20]; }; struct F { char p[64]; }; struct A { int t; void* v; int n; int a, b, c, d; void* w; int m; int e, f; };
extern "C" void fn_000bf924(A* a, int t) { a->t = t; K k(t); a->n = 2048; void* p = fn_0002b9a0(k, 2048 * sizeof(E), 0); a->v = p; if (p) fn_00bc2f30(p, 0, 2048 * sizeof(E)); a->a = 0; a->b = 0; a->c = 0; a->d = 0; a->m = 256; void* q = Al(k, 256 * sizeof(F)); a->w = q; if (q) fn_00bc2f30(q, 0, 256 * sizeof(F)); a->e = 0; a->f = 0; }
