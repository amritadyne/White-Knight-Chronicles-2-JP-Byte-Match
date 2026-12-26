#include "wkc2.h"
struct K { u32 a, b, c; K(int); };
extern "C" { int fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32);  }
template<class T> inline T* Nw(int t) { T* p = (T*)fn_0002baf8(sizeof(T), K(t)); if (p) p->init(); return p; }
#define NW(T, t) Nw<T>(t)
inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); }
inline void Fr(const K& k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }
inline void Fv(K k, void* p, u32 n) { fn_0002b8ec(k, p, n); }
#define FR(t, p, n) fn_0002b8ec(K(t), p, n)
#define AL(t, n) fn_0002b9a0(K(t), n, 0)
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }
L(void, stub_004b7bbc, void*) L(void, stub_004b98f8, void*)
struct N { char p[252]; N() { stub_004b7bbc(this); } void init() { stub_004b7bbc(this); } };
struct G { char p[44]; N* n; }; extern G g_014fae10;
extern "C" void fn_004bc39c() { g_014fae10.n = NW(N, 2); stub_004b98f8(g_014fae10.n); }
