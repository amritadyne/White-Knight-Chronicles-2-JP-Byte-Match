#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
extern "C" { void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32); void fn_000368d4(void*, int); void fn_00c1db2c(void*, K, void*); }
inline void* operator new(__SIZE_TYPE__ n, void* p) throw() { return p; }
#define NW(T, t) new (fn_0002baf8(sizeof(T), K(t))) T
template<class T> inline T* Ar(int t, u32 n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
template<class T> inline T* As(const K& k, u32 n) { return (T*)fn_0002b9a0(k, n * sizeof(T), 0); }
template<class T> inline T* At(const int& t, const u32& n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); }
inline void Fr(const K& k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }
inline void Fv(K k, void* p, u32 n) { fn_0002b8ec(k, p, n); }
#define FR(t, p, n) Fv(K(t), p, n)
#define AL(t, n) Al(K(t), n)
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }
struct N; inline void Dm(N*& p, const K& k) { fn_00c1db2c(p, k, p); }
struct I { char p[272]; int t; }; struct V { char p[24]; char a[28]; char b[28]; char q[8624]; void off() { fn_000368d4(a, 1); fn_000368d4(b, 1); fn_000368d4(q, 1); } }; struct A { int x; I* i; char p[40]; V* v; N* n; };
extern "C" void fn_0031f95c(A* a) { K k(a->i->t); ((V*)a->v)->off(); if (a->v) fn_0002b8ec(k, a->v, 8704); a->v = 0; if (a->n) { fn_00c1db2c(a->n, K(a->i->t), a->n); } a->n = 0; }
