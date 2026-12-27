#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
extern "C" { void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32); void fn_00c2de18(void*, K, void*, u32); void fn_00c2dda0(void*, K, void*, u32); }
inline void* operator new(__SIZE_TYPE__ n, void* p) throw() { return p; }
template<class T> inline T* Nw(const K& k) { T* p = (T*)fn_0002baf8(sizeof(T), k); if (p) new (p) T; return p; }
#define NW(T, t) Nw<T>(K(t))
template<class T> inline T* Ar(int t, u32 n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
template<class T> inline T* As(const K& k, u32 n) { return (T*)fn_0002b9a0(k, n * sizeof(T), 0); }
template<class T> inline T* At(const int& t, const u32& n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); }
inline void Fr(const K& k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }
inline void Fv(K k, void* p, u32 n) { fn_0002b8ec(k, p, n); }
#define FR(t, p, n) Fr(K(t), p, n)
#define AL(t, n) fn_0002b9a0(K(t), n, 0)
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }
L(void, stub_005424f8, void*)
inline void Dl(void*& p, const K& k, u32 n) { fn_00c2de18(p, k, p, n); } inline void Dm(void*& p, const K& k, u32 n) { fn_00c2dda0(p, k, p, n); }
#define D1(p, t, n) fn_00c2de18(p, K(t), p, n)
#define D2(p, t, n) fn_00c2dda0(p, K(t), p, n)
struct A { void* a; u32 n; u32 m; void* b; };
extern "C" void fn_0054256c(A* a) { if (a->a) { D1(a->a, 9, a->n); a->a = 0; } if (a->b) { D2(a->b, 9, a->m * 4); a->b = 0; } stub_005424f8(a); }
