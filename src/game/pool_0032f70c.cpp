#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
extern "C" { void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32); void* fn_0032df3c(void*); void fn_00c1de3c(void*, K, void*); void* fn_0032ec00(void*); void fn_00c1ddc4(void*, K, void*); void fn_000e3750(); void* fn_000e1ec8(); void fn_000e2c40(void*); void fn_000e3324(void*); }
inline void* operator new(__SIZE_TYPE__ n, const K& k) throw() { return fn_0002baf8(n, k); }
#define NW(T, t) new (K(t)) T
template<class T> inline T* Ar(int t, u32 n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
template<class T> inline T* As(const K& k, u32 n) { return (T*)fn_0002b9a0(k, n * sizeof(T), 0); }
template<class T> inline T* At(const int& t, const u32& n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); }
inline void Fr(const K& k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }
inline void Fv(K k, void* p, u32 n) { fn_0002b8ec(k, p, n); }
#define FR(t, p, n) Fr(K(t), p, n)
#define AL(t, n) fn_0002b9a0(K(t), n, 0)
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }
struct N; inline void Dl(N*& p, const K& k) { fn_00c1de3c(p, k, p); } inline void Dm(N*& p, const K& k) { fn_00c1ddc4(p, k, p); }
#define D1(p, t) fn_00c1de3c(p, K(t), p)
#define D2(p, t) fn_00c1ddc4(p, K(t), p)
struct I { char p[272]; int t; }; struct A { int x; I* i; char p[88]; bool a; u8 b; char q[10]; N* m; N* n; };
extern "C" void fn_0032f70c(A* a) { if (a->a) { fn_000e2c40(fn_000e1ec8()); fn_000e3324(fn_000e1ec8()); a->a = 0; a->b = 0; } if (a->m) { fn_0032df3c(a->m); D1(a->m, a->i->t); } if (a->n) { fn_0032ec00(a->n); D2(a->n, a->i->t); } fn_000e3750(); }
