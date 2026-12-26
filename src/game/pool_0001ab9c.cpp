#include "wkc2.h"
struct K { u32 a, b, c; };
extern "C" { K fn_0002b48c(int); void fn_0002b8ec(K, void*, u32); void* fn_0002b9a0(K, u32, int); void* fn_0002baf8(u32, K); int fn_00041b4c(int); void* fn_00bc2f30(void*, int, u32);  }
inline void* operator new(__SIZE_TYPE__ n, K k) throw() { return fn_0002baf8(n, k); }
inline void* Al(const K& k, u32 n) { return fn_0002b9a0(k, n, 0); }
inline void Fr(const K& k, void*& p, u32 n) { fn_0002b8ec(k, p, n); }
#define FR(t, p, n) fn_0002b8ec(fn_0002b48c(t), p, n)
#define AL(t, n) fn_0002b9a0(fn_0002b48c(t), n, 0)
#define NW(t) new (fn_0002b48c(t))
#define L(r, n, ...) extern "C" r n(__VA_ARGS__) __attribute__((noinline)); extern "C" r n(__VA_ARGS__) { asm(""); }
struct S { int x; void* v; int n; }; extern S g_01436c98; struct E { char p[240]; };
extern "C" void fn_0001ab9c() { K k = fn_0002b48c(6); fn_0002b8ec(k, g_01436c98.v, g_01436c98.n * sizeof(E)); g_01436c98.v = 0; g_01436c98.n = 0; }
