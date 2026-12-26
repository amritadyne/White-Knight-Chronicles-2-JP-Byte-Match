#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
extern "C" { void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32); void* fn_00096b70(); void fn_00bc3a20(void*); void fn_00bc3a10(void*); void fn_00bc3a40(void*); void fn_00bdca68(void*, K, void*); void fn_00bdc9a8(void*, K, void*); }
inline void* operator new(__SIZE_TYPE__ n, void* p) throw() { return p; }
template<class T> inline T* Nw(int t) { T* p = (T*)fn_0002baf8(sizeof(T), K(t)); if (p) new (p) T; return p; }
#define NW(T, t) Nw<T>(t)
template<class T> inline T* Ar(int t, u32 n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
template<class T> inline T* As(const K& k, u32 n) { return (T*)fn_0002b9a0(k, n * sizeof(T), 0); }
template<class T> inline T* At(const int& t, const u32& n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); }
inline void Fr(const K& k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }
inline void Fv(K k, void* p, u32 n) { fn_0002b8ec(k, p, n); }
#define FR(t, p, n) Fr(K(t), p, n)
#define AL(t, n) fn_0002b9a0(K(t), n, 0)
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }
struct N; inline void Dl(N*& p, const K& k) { fn_00bdca68(p, k, p); }
struct A { virtual void v0(); virtual void v1(); virtual void v2(); virtual void v3(); virtual void v4(); virtual void v5(); virtual void v6(); virtual void v7(); virtual void v8(); virtual void v9(); void* a; void* b; void* c; N* n; };
extern "C" void fn_0009997c(A* a) { fn_00bc3a20(fn_00096b70()); a->v9(); if (a->b) { fn_00bc3a10(a->b); a->b = 0; } if (a->a) { fn_00bc3a10(a->a); a->a = 0; } if (a->c) { fn_00bc3a10(a->c); a->c = 0; } fn_00bdca68(a->n, K(10), a->n); fn_00bdc9a8(a, K(10), a); fn_00bc3a40(fn_00096b70()); }
