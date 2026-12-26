#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
extern "C" { void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32); void fn_00bd73d8(void*, K, void*); void fn_00bd7360(void*, K, void*); void fn_00bd72e8(void*, K, void*); }
inline void* operator new(__SIZE_TYPE__ n, void* p) throw() { return p; }
template<class T> inline T* Nw(const K& k) { T* p = (T*)fn_0002baf8(sizeof(T), k); if (p) new (p) T; return p; }
#define NW(T, t) Nw<T>(K(t))
template<class T> inline T* Ar(int t, u32 n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
template<class T> inline T* As(const K& k, u32 n) { return (T*)fn_0002b9a0(k, n * sizeof(T), 0); }
template<class T> inline T* At(const int& t, const u32& n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); }
inline void Fr(const K& k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }
inline void Fv(K k, void* p, u32 n) { fn_0002b8ec(k, p, n); }
#define FR(t, p, n) fn_0002b8ec(K(t), p, n)
#define AL(t, n) fn_0002b9a0(K(t), n, 0)
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }
struct N; inline void D0(N*& p, const K& k) { fn_00bd73d8(p, k, p); } inline void D1(N*& p, const K& k) { fn_00bd7360(p, k, p); } inline void D2(N*& p, const K& k) { fn_00bd72e8(p, k, p); }
inline void F1(K& k, void* p, u32 n) { fn_0002b8ec(k, p, n); } inline void F3(K& k, void* p, u32 n) { K j = k; fn_0002b8ec(j, p, n); } inline void F2(const K& k, void*& p, u32 n) { F1((K&)k, p, n); }
struct A { void* v; u32 n; N* a; N* b; N* c; K k; };
extern "C" int fn_00064660(A* a) { if (a->v) { fn_0002b8ec(a->k, a->v, a->n); a->v = 0; } if (a->a) { fn_00bd73d8(a->a, K(a->k.a), a->a); a->a = 0; } if (a->b) { fn_00bd7360(a->b, K(a->k.a), a->b); a->b = 0; } if (a->c) { fn_00bd72e8(a->c, K(a->k.a), a->c); a->c = 0; } a->v = 0; a->n = 0; a->a = 0; a->b = 0; a->c = 0; return 0; }
