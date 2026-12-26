#include "wkc2.h"
struct K { u32 a, b, c; K(int); K() {} };
extern "C" { void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32); int fn_0003f9e4(const void*); void* fn_0002ba04(u32, K); }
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
#define AL(t, n) Al(K(t), n)
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }
struct E { char p[56]; }; struct S { char p[28]; E* v; int x; u16 n; u16 m; char q[512]; int z; }; extern S g_014dbe98; struct A { char a[8]; char b[8]; };
extern "C" int fn_001bd8e8(A* a) { g_014dbe98.m = fn_0003f9e4(a->a); g_014dbe98.n = fn_0003f9e4(a->b) + g_014dbe98.m; if (g_014dbe98.n > 0) { g_014dbe98.v = (E*)fn_0002ba04(g_014dbe98.n * sizeof(E), K(11)); if (g_014dbe98.v) fn_00bc2f30(g_014dbe98.v, 0, g_014dbe98.n * sizeof(E)); } g_014dbe98.z = 0; return 1; }
