#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
extern "C" { void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32); void fn_00be7b04(void*, K, void*); void fn_01057f48(); }
inline void* operator new(__SIZE_TYPE__ n, void* p) throw() { return p; }
template<class T> inline T* Nw(int t) { T* p = (T*)fn_0002baf8(sizeof(T), K(t)); if (p) new (p) T; return p; }
#define NW(T, t) Nw<T>(t)
template<class T> inline T* Ar(int t, u32 n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
template<class T> inline T* As(const K& k, u32 n) { return (T*)fn_0002b9a0(k, n * sizeof(T), 0); }
template<class T> inline T* At(const int& t, const u32& n) { return (T*)fn_0002b9a0(K(t), n * sizeof(T), 0); }
inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); }
inline void Fr(const K& k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }
inline void Fv(K k, void* p, u32 n) { fn_0002b8ec(k, p, n); }
#define FR(t, p, n) fn_0002b8ec(K(t), p, n)
#define AL(t, n) fn_0002b9a0(K(t), n, 0)
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }
struct N; inline void Dl(N*& p, const K& k) { fn_00be7b04(p, k, p); } inline void Dm(N*& p, const K& k) { fn_00be7b04(p, k, p); }
#define D1(p, t) Dl(p, K(t))
#define D2(p, t) Dm(p, K(t))
L(void, stub_001480cc, void*)
struct A { int x, y; N* a; N* b; void* c; };
extern "C" void fn_00148ed8(A* a) { if (a->c) stub_001480cc(a); if (a->a) { N* n = a->a; fn_00be7b04(n, K(5), n); a->a = 0; } if (a->b) { N* n = a->b; fn_00be7b04(n, K(5), n); a->b = 0; } fn_01057f48(); }
