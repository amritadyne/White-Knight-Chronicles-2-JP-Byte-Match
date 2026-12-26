#include "wkc2.h"
struct K { u32 a, b, c; K(int); };
extern "C" { void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32);  }
template<class T> inline T* Nw(int t) { T* p = (T*)fn_0002baf8(sizeof(T), K(t)); if (p) p->init(); return p; }
#define NW(T, t) Nw<T>(t)
inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); }
inline void Fr(const K& k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }
inline void Fv(K k, void* p, u32 n) { fn_0002b8ec(k, p, n); }
#define FR(t, p, n) Fv(K(t), p, n)
#define AL(t, n) Al(K(t), n)
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }
L(void, stub_000736a0, void*) L(void, stub_00074a04, void*, void*)
struct N { char p[184]; N() { stub_000736a0(this); } void init() { stub_000736a0(this); } }; extern N* g_014a54b8;
extern "C" void fn_00074cd4(void* a) { N* n = NW(N, 2); g_014a54b8 = n; stub_00074a04(n, a); }
