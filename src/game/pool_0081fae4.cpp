#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
extern "C" { void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32); void* fn_001b64dc(void*); void fn_00be8834(void*, K, void*); void* fn_0020ba30(void*); void fn_00be86e4(void*, K, void*); }
inline void* operator new(__SIZE_TYPE__ n, void* p) throw() { return p; }
template<class T> inline T* Nw(int t) { T* p = (T*)fn_0002baf8(sizeof(T), K(t)); if (p) new (p) T; return p; }
#define NW(T, t) Nw<T>(t)
inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); }
inline void Fr(const K& k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }
inline void Fv(K k, void* p, u32 n) { fn_0002b8ec(k, p, n); }
#define FR(t, p, n) fn_0002b8ec(K(t), p, n)
#define AL(t, n) fn_0002b9a0(K(t), n, 0)
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }
struct N; inline void Dl(N*& p, const K& k) { fn_00be8834(p, k, p); } inline void Dm(N*& p, const K& k) { fn_00be86e4(p, k, p); }
#define D1(p, t) fn_00be8834(p, K(t), p)
#define D2(p, t) fn_00be86e4(p, K(t), p)
struct A { char pp[136]; int t; char pq[8]; N* a; N* b; int z; };
extern "C" int fn_0081fae4(A* a) { if (a->a) { fn_001b64dc(a->a); D1(a->a, a->t); a->a = 0; } if (a->b) { fn_0020ba30(a->b); D2(a->b, a->t); a->b = 0; } a->z = 0; return 0; }
