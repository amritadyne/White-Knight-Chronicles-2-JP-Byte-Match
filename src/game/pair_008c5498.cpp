#include "wkc2.h"

struct K { u32 a, b, c; K(int); K() {} };
extern "C" { void fn_0002b8ec(K, void*, u32); void* fn_00bc9490(K, u32, int); void* fn_0002baf8(u32, K); int fn_00bc9020(int); void* fn_00bc80a0(void*, int, u32);  }
inline void* operator new(__SIZE_TYPE__ n, const K& k) throw() { return fn_0002baf8(n, k); }
#define NW(T, t) new (K(t)) T
template<class T> inline T* Ar(int t, u32 n) { return (T*)fn_00bc9490(K(t), n * sizeof(T), 0); }
template<class T> inline T* As(const K& k, u32 n) { return (T*)fn_00bc9490(k, n * sizeof(T), 0); }
template<class T> inline T* At(const int& t, const u32& n) { return (T*)fn_00bc9490(K(t), n * sizeof(T), 0); }
inline void* Al(const K& k, u32 n) { return fn_00bc9490(k, n, 0); }
inline void Fr(const K& k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }
inline void Fv(K k, void* p, u32 n) { fn_0002b8ec(k, p, n); }
#define FR(t, p, n) Fv(K(t), p, n)
#define AL(t, n) fn_00bc9490(K(t), n, 0)
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }
extern "C" struct L { void* v; u16 n; u16 m; }; struct S { int a; L l; }; struct S2 { int a; L* l; }; extern S2 g_008c5498_0; extern "C" void fn_008c5498(int a) { int n = fn_00bc9020(a); u32 z = n * 440; K k(16); g_008c5498_0.l->v = fn_00bc9490(k, z, 0); fn_00bc80a0(g_008c5498_0.l->v, 0, z); g_008c5498_0.l->n = n; g_008c5498_0.l->m = 0;  }
